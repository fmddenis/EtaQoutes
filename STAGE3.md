# EtaQuotes — Stage 3 Build (2026-12-27)

**Version marker:** "Stage 3 v1.0" · **Live:** https://etaquotes.vercel.app (verified live: marker, data/index.json total 8014, part files, sw.js, manifest all 200)
Design approved by Denis 2026-12-27. No login, zero ad code, no Play/AdMob (separate stage on Denis's word).

## Content (verified counts, see COUNTS.txt)
- **8,014 quotes across 82 categories** (plan target 8,000–12,000 — met at low end).
  Life & Mindset 2,998 · Love & Family 1,700 · Fun & Social 1,500 · Occasions 1,816.
- Most categories 100 quotes; occasion packs 84–100 (12 packs written at 85).
- All original lines written for the app ("EtaQuotes original"); African Proverbs
  are traditional proverbs labelled by origin. Nothing scraped; dedupe dropped 6
  exact/near duplicates (Jaccard ≥0.85 within category) from 8,020 raw.
- Data split into app/data/quotes-1..14.json + data/index.json (content updatable
  without rebuilding the app; counts in app are computed from data, not hard-coded).
  Raw writer files kept in data-raw/. Rebuild: scripts_build_data.py (then re-split).

## Part A
Swipe feed (touch/keys/shuffle/double-tap save), all 82 categories open with real
quotes, search across quote text + category names, copy, WhatsApp/Facebook text
share, **image export via canvas**: WhatsApp Status 1080×1920 + Facebook square
1080×1080, navigator.share with file where supported, download fallback.
Save/favourites persist (localStorage).

## Part B
Quote Maker: 8 templates, 4 fonts, 5 text colours, own-photo background upload,
name/signature, export both sizes. My Quotes (create/save/use/remove, persist).
Saved grouped into collections by category. Occasion banner by date (New Month,
Monday, Weekend, Christmas, New Year, Valentine's) + occasion categories.

## Part C
Quote of the Day (date-deterministic), daily reminder (Notification API + chosen
time; web limit stated in-app — fires while open/installed, Android build will
remind when closed), streak (days opened), listen aloud (speechSynthesis),
dark mode, PWA manifest + service worker (online-first, cached library/favourites
so never blank — connectivity undecided by Denis, reversible default, labelled
in-app), feedback button (mailto fmddenis@gmail.com).

## Verified
JS syntax (node --check), all $() ids resolve, data counts/dupes programmatic,
live URL fetch shows Stage 3 v1.0 + total 8014. Image export code paths reviewed;
actual share-sheet behaviour needs Denis's phone (browser-dependent).
Payload: index 37KB + data ~835KB raw (~173KB gzipped), split into 14 parts.

## Shortfalls / next
- 8,014 is the low end of the 8,000–12,000 target; occasion packs are 84–85 vs 100 elsewhere.
- GitHub repo fmddenis/etaquotes still does not exist (Muse GitHub App cannot
  create repos) — Denis creates private repo + selects it, then code is pushed;
  until then direct Vercel deploys.
- Stage 4 (store pack) / Stage 5 (Denis tests + corrections) next, on his word.
