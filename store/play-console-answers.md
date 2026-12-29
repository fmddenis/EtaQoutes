# EtaQuotes — Play Console answers (Stage 4 preparation)

Updated 2026-12-27 for EtaQuotes v1.2 (versionCode 3), live web https://etaquotes.vercel.app.
**Current build: AdMob integrated (TEST ADS ON via ADMOB_TESTING — flip to false + rebuild for production), NO login.**
App ID ca-app-pub-9744267338654776~6757907936; banner /3314999712; interstitial /6945610195; rewarded /5632528520.
app-ads.txt live at https://etaquotes.vercel.app/app-ads.txt. Do not submit until Denis says so.
All text below is plain and copyable into Play Console.

## App details
- App name: EtaQuotes: Daily Quotes (23/30 characters)
- Package: com.eta.etaquotes
- Default language: English (en-US or en-GB — pick one and keep listing copy consistent)
- App or game: App
- Free or paid: Free
- Category: Lifestyle
- Tags: Quotes, Daily quotes, Motivation, Inspiration, Lifestyle (closest console equivalents if a tag is not offered)
- Developer name: ETA
- Developer website: https://etaquotes.vercel.app
- Privacy policy URL: https://etaquotes.vercel.app/privacy.html
- Terms & Conditions URL: https://etaquotes.vercel.app/terms.html
- Delete data URL: https://etaquotes.vercel.app/delete-data.html (no account; on-device data cleared via storage/uninstall; ad ID reset/delete in Android Settings)
- About & Contact URL: https://etaquotes.vercel.app/about.html
- Contact email: fmddenis@gmail.com
- In-app purchases: No

## Ads declaration
- Does your app contain ads? **Yes** — Google AdMob banner, interstitial (natural breaks,
  frequency-capped) and opt-in rewarded. Test ads ON in the v1.2 closed-test build
  (ADMOB_TESTING=true); flip to false and rebuild for production. Never click live ads.

## App access
- All functionality is available without special access. **No login, no registration,
  no account of any kind** — reviewers open the app and use everything immediately.
- No reviewer test account is needed (unlike EtaPrep). Do not create one; there are no
  credentials to supply because the app has no sign-in.
- Note for reviewers (paste into "App access" instructions if a free-text box is offered):
  "EtaQuotes requires no login. All 82,000 quotes in 82 categories, the quote maker,
  favourites and every feature are available immediately. The app is online-first, so
  please review with an internet connection; saved quotes and the last loaded library are
  cached on device. Notifications are optional and off until the user enables them.
  Quotes a user writes in My Quotes stay on their device and are never uploaded."
- Account creation methods (Data Safety question): **None** — the app does not allow
  users to create an account.

## Data Safety form (AdMob build v1.2)
- Does your app collect or share any of the required user data types? **Yes** — through
  Google AdMob only (we collect nothing ourselves; no accounts).
  - **Device or other IDs** (advertising ID): collected + shared with Google, for
    Advertising/marketing, Analytics (ad measurement) and Fraud prevention/security.
    Not optional for ad serving; user can reset/delete ad ID in Android settings.
  - **Approximate location** (IP-based, by Google): collected + shared, for Advertising.
  - **App activity** (ad impressions/interactions): collected + shared, for Advertising
    and Analytics.
  - Confirm exact toggles against Google's current AdMob Data Safety guidance at submission.
  - Favourites, My Quotes (incl. maker photo), streak, settings: on-device only, never
    transmitted — not "collection".
- Is data encrypted in transit? **Yes** (HTTPS / AdMob SDK transport).
- Can users request data deletion? No account/server data of ours; on-device data removed by
  clearing storage/uninstalling. Ad ID reset/delete in Android Settings → Privacy → Ads.
  Delete-data page: https://etaquotes.vercel.app/delete-data.html
- Data is NOT sold. Sharing is with Google (AdMob) as above; user-initiated share-sheet
  sharing of a chosen quote is not data collection/sharing by EtaQuotes.

## Content rating questionnaire (IARC)
- Category: Lifestyle / reference utility (choose the closest offered; it is not a game)
- Violence (realistic, cartoon, fantasy): **No**
- Sexual content / nudity: **No** (love, romantic and marriage quotes are clean,
  non-explicit text)
- Profanity / crude humour: **No** — Funny, Sarcastic, Savage (clean) and Pidgin Humour
  categories are written clean; no profanity in the library
- Controlled substances (alcohol, tobacco, drugs): **No** — nothing promotes them
- Gambling (real or simulated): **No**
- Horror / fear content: **No**
- User-generated content: answer carefully and accurately —
  - Users **can** write their own quotes in My Quotes / Quote Maker and add their own
    photo as a background. This content is stored **only on their device**; it is never
    uploaded, never shown to other users, and there is no feed, comment, chat or profile
    system. There is no way for one user to see another user's content inside the app.
  - So: "Does the app allow users to create content?" — **Yes, on-device only** if the
    questionnaire asks it that way; "Does the app share user-generated content with other
    users / allow user interaction or communication?" — **No.** If the form offers a single
    UGC yes/no, follow its exact wording at submission time and use any free-text box to
    add: "Users can write their own quotes, stored only on their device; nothing is
    uploaded or shared with other users in-app. Sharing out to WhatsApp/Facebook happens
    only via the system share sheet when the user taps Share."
  - No moderation system is needed or claimed, because no user content reaches us or
    other users. Do not claim moderation/reporting features the app does not have.
- Shares user location: **No**
- Digital purchases: **No**
- Expected rating: **Everyone** (PEGI 3 / ESRB Everyone equivalent). The rating is
  assigned by IARC from the answers — do not promise it in listing copy.

## Target audience
- Target age groups: **13+** (13–15, 16–17, 18+). Do NOT select under-13 age groups.
- Is the app directed at children? **No.** Not in the Designed for Families programme.
  Content (marriage, heartbreak, money, hustle), design and marketing are for a general
  audience; this also keeps future AdMob ads under standard (not child-directed) rules.

## Permissions (Android build — to verify against the final manifest at packaging)
The current build is a web/PWA app; the Android wrapper's manifest must be checked line by
line before submission. Expected, and only if actually used by the wrapper:
- `INTERNET` — required: online-first quote library loading.
- `POST_NOTIFICATIONS` — only if the Android build ships native daily reminders; request
  it when the user enables the reminder, not on first launch. If reminders stay on the
  web/PWA path, do not declare it.
- Photo picker for Quote Maker background — use the system photo picker, which needs **no**
  storage/media permission. Do not declare `READ_MEDIA_IMAGES` / storage permissions.
- Listen aloud uses device text-to-speech — no microphone permission (`RECORD_AUDIO` never).
- `AD_ID` (advertising ID) — arrives with the AdMob SDK; declare Device or other IDs in
  Data Safety (above). NOT requested: location, contacts, camera, microphone, phone state.
- Final check at packaging: dump the merged manifest of the actual AAB and reconcile this
  list line by line before submission; remove anything unused.

## Closed testing plan
- Track: Closed testing (required before production for new personal developer accounts:
  **12+ testers opted in for 14 continuous days**).
- Recruit 15–20 testers to allow for dropouts; the 14 days count only while 12+ remain
  opted in continuously — a tester opting out mid-run can reset progress, so over-recruit.
- Testers from Denis's other apps (EtaPrep, BibleEchoes, AfroSpoon) may be invited, but
  **EtaQuotes needs its own opt-ins**: each tester must accept the EtaQuotes closed-test
  invite (separate Play link/email list) and install EtaQuotes. Participation in another
  app's test does not count toward EtaQuotes' 12/14 requirement.
- Use a dedicated email list (or Google Group) for EtaQuotes testers in Play Console; send
  testers the opt-in link, ask them to install, open the app on several days across the
  14 days, try copy/share/maker, and report problems to fmddenis@gmail.com.
- Keep the same build (or update in place) during the 14 days; do not end the track early.
- After 14 continuous days with 12+ opted in: apply for production access, answering
  Google's production questionnaire honestly (what was tested, feedback received,
  changes made).

## Release notes draft — v1.2
Closed testing:
```
EtaQuotes closed test: 82,000 quotes in 82 categories — life, love, marriage,
money, funny, African proverbs and Pidgin humour. Please browse, copy, share a
quote picture to WhatsApp Status, try the quote maker, and report any problems.
Thank you for testing!
```
Production (when approved):
```
Welcome to EtaQuotes! 82,000 daily quotes in 82 categories, tap-to-copy,
WhatsApp Status and Facebook share pictures, a quote maker, favourites, a daily
reminder and listen aloud. No login needed — words that lift you, every morning.
```
(Play release notes limit: 500 characters per language — both drafts are within it;
verified by script 2026-12-27.)

## Store listing fields checklist
- [ ] App name: EtaQuotes: Daily Quotes (23/30)
- [ ] Short description pasted from `listing.md` (72/80)
- [ ] Full description pasted from `listing.md` (2,788/4,000)
- [ ] Category: Lifestyle; tags set (up to 5)
- [ ] Contact email fmddenis@gmail.com; website https://etaquotes.vercel.app
- [ ] Privacy policy URL https://etaquotes.vercel.app/privacy.html (live and public before submission)
- [ ] Terms https://etaquotes.vercel.app/terms.html · Delete data https://etaquotes.vercel.app/delete-data.html · About https://etaquotes.vercel.app/about.html (live)
- [ ] App icon 512×512; feature graphic 1024×500; 6–8 phone screenshots (see `listing.md` checklist)
- [ ] Ads declaration: Yes (AdMob; test ads in closed test)
- [ ] App access: all functionality without special access; reviewer note added
- [ ] Data Safety: AdMob advertising ID / approx. location / ad activity (above)
- [ ] Content rating questionnaire completed, UGC answered as above (expect Everyone)
- [ ] Target audience 13+, not directed at children
- [ ] Closed testing track created; 15–20 testers invited; opt-in link sent
- [ ] Release notes for v1.2 entered
- [ ] Countries/regions for distribution selected; pricing Free
- [ ] Before production: 12+ testers / 14 continuous days met; production application submitted
