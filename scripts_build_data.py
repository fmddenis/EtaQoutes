#!/usr/bin/env python3
"""Merge raw writer files into app/data/quotes.json with dedupe + counts."""
import json, os, re, sys
BASE = os.path.expanduser("~/workspace/quotes-app/app")
GROUPS = {
 "Life & Mindset": [("Life","🌱"),("Motivation","🔥"),("Success","🏆"),("Money & Wealth","💰"),("Business & Hustle","💼"),("Wisdom","🦉"),("Happiness","😊"),("Positive Thinking","☀️"),("Self-Love","🪞"),("Confidence","🦁"),("Attitude","😎"),("Discipline","🎯"),("Patience","⏳"),("Gratitude","🙏"),("Hope","🕊️"),("Faith & Prayer","✨"),("Peace of Mind","🧘"),("Healing","💚"),("Never Give Up","💪"),("Leadership","👑"),("Education & Study","📚"),("Work & Career","🛠️"),("Health & Fitness","🏃"),("Time","🕰️"),("Change","🦋"),("Courage","⚔️"),("Kindness","🤲"),("Karma","🔄"),("Truth","💎"),("Deep Thoughts","🌌")],
 "Love & Family": [("Love","❤️"),("Romantic","🌹"),("Marriage","💍"),("Husband & Wife","👫"),("Relationship","💞"),("Friendship","🤝"),("Family","🏡"),("Mother","🤱"),("Father","👨"),("Children","🧒"),("Missing You","🥺"),("Heartbreak & Breakup","💔"),("Apology & Forgiveness","🕊️"),("Trust","🔐"),("Long Distance","✈️"),("Wedding","👰"),("Anniversary","🎉")],
 "Fun & Social": [("Funny","🤣"),("Sarcastic","🙄"),("Savage (clean)","🔥"),("Pidgin Humour","😂"),("African Proverbs","🌍"),("Alone & Lonely","🌙"),("Sad","😢"),("Fake Friends","🎭"),("Travel","🧳"),("Food","🍲"),("Music","🎵"),("Sports","⚽"),("Nature","🌿"),("Youth","🚀"),("Old Age","👴")],
 "Occasions": [("Birthday","🎂"),("Good Morning","🌅"),("Good Night","🌙"),("Weekend","🎈"),("Monday Motivation","📅"),("New Month","🗓️"),("Congratulations","🥳"),("Thank You","💐"),("Get Well Soon","🌻"),("Condolence & Sympathy","🕯️"),("Christmas","🎄"),("New Year","🎆"),("Valentine's Day","💘"),("Mother's Day","🌸"),("Father's Day","👔"),("Easter","🐣"),("Eid","🌙"),("Graduation","🎓"),("New Baby","👶"),("Retirement","🌴")],
}
PALETTE = [["#FF6B4A","#FFB347"],["#E5446D","#FF8FA3"],["#7B2D5B","#C86DD7"],["#B7791F","#FFB347"],
 ["#2A9D8F","#57CC99"],["#3B1F4E","#7B2D5B"],["#2563EB","#38BDF8"],["#DC2626","#F97316"],
 ["#9333EA","#EC4899"],["#0F766E","#2DD4BF"],["#B45309","#F59E0B"],["#BE185D","#FB7185"]]
def norm(t): return re.sub(r"[^a-z0-9 ]","",t.lower()).split()
def key(t): return " ".join(norm(t))
raw = {}
for i in range(1,9):
    p = os.path.join(BASE,"data","raw",f"raw-{i}.json")
    if not os.path.exists(p): print(f"MISSING raw-{i}"); continue
    d = json.load(open(p))
    for cat,qs in d.items(): raw.setdefault(cat,[]).extend(qs)
cats, seen, seen_shingle = {}, set(), set()
total=0; dropped=0; group_counts={}
idx=0
for group,items in GROUPS.items():
    gc=0
    for name,icon in items:
        out=[]; cat_wordsets=[]
        for q in raw.get(name,[]):
            if not (isinstance(q,list) and len(q)>=2): dropped+=1; continue
            text=str(q[0]).strip(); who=str(q[1]).strip() or "EtaQuotes original"
            if len(text)<12: dropped+=1; continue
            k=key(text)
            if k in seen: dropped+=1; continue
            ws=set(k.split())
            if any(len(ws&w)/max(1,len(ws|w))>=0.85 for w in cat_wordsets): dropped+=1; continue
            seen.add(k); cat_wordsets.append(ws)
            out.append([text,who])
        cats[name]={"icon":icon,"group":group,"colors":PALETTE[idx%len(PALETTE)],"quotes":out}
        idx+=1; total+=len(out); gc+=len(out)
        print(f"{name}: {len(out)}")
    group_counts[group]=gc
    print(f"== {group}: {gc}")
print(f"TOTAL {total}  dropped_dupes_or_invalid {dropped}  categories {len(cats)}")
extra=[c for c in raw if c not in cats]
if extra: print("UNEXPECTED CATEGORIES:",extra)
os.makedirs(os.path.join(BASE,"data"),exist_ok=True)
with open(os.path.join(BASE,"data","quotes.json"),"w") as f:
    json.dump({"version":"Stage 3 v1.0","total":total,"categories":cats},f,ensure_ascii=False,separators=(",",":"))
print("bytes",os.path.getsize(os.path.join(BASE,"data","quotes.json")))
