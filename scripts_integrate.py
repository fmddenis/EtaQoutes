#!/usr/bin/env python3
"""Integrate existing quotes + data-raw2/*.jsonl -> app/data/cat-<slug>.json + index.json.
Dedupe exact + near-duplicate (normalized, punctuation/stopword-insensitive token set Jaccard>=0.85 within category, and exact-normalized globally). Cap 1000/category."""
import json, glob, re, pathlib, unicodedata, collections, sys
ROOT=pathlib.Path.home()/"workspace/quotes-app"
def slug(n): return re.sub(r'[^a-z0-9]+','-',n.lower()).strip('-')
def norm(t):
    t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9 ]',' ',t).split()
STOP=set("the a an and or of to in is are you your yours for with on that this it its be as at by from will can do not no so if when what who how all more most very just than then them they we our i me my he she his her".split())
def sig(t): return frozenset(w for w in norm(t) if w not in STOP)

# existing
cats={}; order=[]
qfiles=sorted(glob.glob(str(ROOT/"app/data/quotes-*.json")),key=lambda x:int(x.split('-')[-1].split('.')[0]))
if qfiles:
    for f in qfiles:
        d=json.load(open(f))
        for name,meta in d['categories'].items():
            cats[name]={'icon':meta['icon'],'group':meta['group'],'colors':meta['colors'],'quotes':list(meta['quotes'])}
            order.append(name)
else:
    idx=json.load(open(ROOT/"app/data/index.json"))
    for c in idx['categories']:
        qs=[]
        for fn in c.get('files',[c.get('file')]):
            qs+=json.load(open(ROOT/"app"/fn))['quotes']
        cats[c['name']]={'icon':c['icon'],'group':c['group'],'colors':c['colors'],'quotes':qs}
        order.append(c['name'])
print("existing cats",len(order),"quotes",sum(len(c['quotes']) for c in cats.values()))

raw=collections.Counter(); bad=0
for f in sorted(glob.glob(str(ROOT/"data-raw2/*.jsonl"))):
    for line in open(f,encoding='utf-8'):
        line=line.strip()
        if not line: continue
        try: o=json.loads(line)
        except Exception: bad+=1; continue
        c=o.get('c'); c={'Savage':'Savage (clean)'}.get(c,c); t,a=(o.get('t') or '').strip(),(o.get('a') or 'EtaQuotes original').strip()
        if c not in cats or len(t)<12 or len(t)>320: bad+=1; continue
        cats[c]['quotes'].append([t,a]); raw[c]+=1
print("raw new",sum(raw.values()),"bad lines",bad)

global_exact=set(); total=0; dropped=0; lines=[]
outdir=ROOT/"app/data"; 
for old in glob.glob(str(outdir/"quotes-*.json"))+glob.glob(str(outdir/"cat-*.json")): pathlib.Path(old).unlink()
index=[]
for name in order:
    kept=[]; seen_exact=set(); sigs=[]
    for t,a in cats[name]['quotes']:
        key=' '.join(norm(t))
        if key in seen_exact or key in global_exact: dropped+=1; continue
        s=sig(t)
        near=False
        if len(s)>=4:
            for s2 in sigs:
                inter=len(s&s2); union=len(s|s2)
                if union and inter/union>=0.85: near=True; break
        if near: dropped+=1; continue
        seen_exact.add(key); global_exact.add(key); sigs.append(s); kept.append([t,a])
        if len(kept)>=1000: break
    fns=[]
    for ci in range(0,len(kept),250):
        fn=f"data/cat-{slug(name)}-{ci//250+1}.json"; fns.append(fn)
        (ROOT/"app"/fn).write_text(json.dumps({"name":name,"quotes":kept[ci:ci+250]},ensure_ascii=False,separators=(',',':')),encoding='utf-8')
    index.append({"name":name,"slug":slug(name),"icon":cats[name]['icon'],"group":cats[name]['group'],
                  "colors":cats[name]['colors'],"count":len(kept),"files":fns})
    total+=len(kept); lines.append(f"{name}: {len(kept)}")
(outdir/"index.json").write_text(json.dumps({"total":total,"categories":index},ensure_ascii=False,separators=(',',':')),encoding='utf-8')
# COUNTS grouped
groups=collections.OrderedDict()
for c in index: groups.setdefault(c['group'],[]).append(c)
out=[]
for g,cs in groups.items():
    out += [f"{c['name']}: {c['count']}" for c in cs]
    out.append(f"== {g}: {sum(c['count'] for c in cs)}")
out.append(f"TOTAL {total}  dropped_dupes_or_invalid {dropped+bad}  categories {len(index)}")
(ROOT/"COUNTS.txt").write_text("\n".join(out)+"\n")
counts=[c['count'] for c in index]
print("\n".join(out))
print("min",min(counts),"max",max(counts),"below1000",sum(1 for x in counts if x<1000))
print("data bytes",sum(p.stat().st_size for p in outdir.glob('*.json')))
