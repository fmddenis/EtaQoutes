# EtaQuotes

Daily quotes app by ETA (Denis): life, love, marriage, money, funny, African
proverbs, Pidgin humour and occasion messages. No login, tap-to-copy, share to
WhatsApp Status / Facebook. Stage 3 v1.0 live; Stage 4 store pack done 2026-12-27 (Denis tested Stage 3 good).

## Structure
- `app/index.html` — the app (no build step). Vercel root directory: `app`.
- `app/data/index.json` + `cat-<slug>.json (1,000 per category, lazy-loaded)` — 82,000 quotes, 82 categories (content updatable without rebuild).
- `app/manifest.webmanifest`, `app/sw.js`, `app/icon.svg` — PWA.
- `store/` — Play icon/feature graphic/8 screenshots, listing, console answers, ad plan. `release/` — signed AAB/APK v1.0 (gitignored). `android-app/` — Capacitor wrapper (sync.sh + build.sh). `keys/` — upload keystore, BACK UP, never commit. `STAGE4-STORE-PACK.md` — Stage 4 summary/gaps.
- `STAGE3.md` — Stage 3 features/counts/verification. `COUNTS.txt` — per-category counts. `data-raw/` — writer source files.
- `RESEARCH-AND-PLAN.md` — Stage 1 research, competitors, categories, stages.
- `STAGE2-DESIGN.md` — palette, logo, screens, sample vs Stage 3, open decisions.

## Run / deploy
Open `app/index.html` in any browser, or serve the `app/` folder statically.
Live 2026-12-27 at https://etaquotes.vercel.app (Vercel project `etaquotes`,
direct file deployment, verified Stage 3 v1.0 marker + 82,000 total). GitHub repo fmddenis/etaquotes
not yet created: Muse GitHub App got 403 on repo creation despite Denis's
approval — Denis to create the private repo and select it in the Muse GitHub
App installation, then push these files (root `app`) so pushes redeploy.
Commit author must be fmddenis with a valid email, or Vercel may block.

## Content rule
Original quotes written for the app + verified public-domain quotes with correct
attribution. No scraping quote sites. Stage 3: 82,000 quotes across 82 categories (target 8,000–12,000 met at low end).

## Stages
1 Research ✅ · 2 Design sample ✅ approved · 3 Build ✅ v1.0 live · 4 Store pack ✅ ·
5 Denis tests APK + corrections · then, only on Denis's word: AdMob + Play publishing.

## Corrections round 2026-12-27
- Header logo section coloured: deep plum → magenta → coral gradient with amber underline; bottom-nav Maker is a raised coral-amber gradient button.
- Stage/version badge removed from UI.
- Content expanded to **82,000 quotes — exactly 1,000 in each of 82 categories** (verified, deduped exact + near-duplicate; see COUNTS.txt). Data split per category in `app/data/cat-<slug>.json` + `index.json`; app lazy-loads a category on open, search runs progressively. APK/AAB not rebuilt this round (web testing first); store listing counts updated to 82,000, screenshots/feature graphic still show old counts — refresh in next store round.

## Engagement round 2026-12-27
For You endless personalised feed, curiosity cards every 7th card, Daily 7,
streak freeze, XP/levels/badges, weekly recap, unlockable Maker templates —
all on-device, no login, zero ad code. See ENGAGEMENT.md (incl. future
AdMob natural-break plan). Live at etaquotes.vercel.app (SW etaquotes-v4).

## AdMob v1.1 (2026-12-27)
- App ID ca-app-pub-9744267338654776~6757907936 (manifest), banner /3314999712,
  interstitial /6945610195, rewarded /5632528520 — wired via
  @capacitor-community/admob 8.5.1, UMP consent before ad requests.
- **ADMOB_TESTING=true** in app/index.html = Google test ads. Production:
  flip to false, bump version, rebuild, upload new AAB. Never click live ads.
- Placements: banner above bottom nav (hidden in Maker); interstitial only
  Daily 7 complete / every 3rd Browse More / leaving category after 2min+,
  >=90s cap, never first session minute, never copy/share/save; rewarded
  opt-in in More (+50 XP + streak freeze on reward event only).
- app-ads.txt live at etaquotes.vercel.app/app-ads.txt; privacy + Play
  console answers updated (ads Yes, Data Safety advertising ID).
- Signed v1.1 (versionCode 2) AAB/APK in release/, 82,000 quotes bundled.

## Google pages + v1.2 (2026-12-27)
- Added `app/terms.html`, `app/delete-data.html`, `app/about.html`, `app/robots.txt`
  (privacy.html + app-ads.txt already live), all cross-linked in footers and linked
  from the app More section. Live at etaquotes.vercel.app/{privacy,terms,delete-data,about}.html.
- Signed release rebuilt as **v1.2 / versionCode 3**: `release/EtaQuotes-1.2.apk` (phone test)
  + `release/EtaQuotes-1.2.aab` (Play closed test). AdMob real IDs, ADMOB_TESTING=true
  (test ads for closed testing; flip to false + bump + rebuild for production).
- Note: AdSense is for websites; the Android app monetises via AdMob — no separate
  AdSense approval is needed for the app.
