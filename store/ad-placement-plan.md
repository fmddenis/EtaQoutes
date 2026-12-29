# EtaQuotes — Ad Placement Plan (future AdMob stage only)

Prepared 2026-12-27. **Plan only — zero ad code exists in the current build, and none is
to be added until Denis has tested the app, confirmed it is ready, and given the word for
the AdMob/Play stage.** AdMob account entries and Play submission remain Denis's to bring
at that stage. Nothing in this file authorises adding ads now.

## Non-negotiable rules
1. **Never on copy, share or maker export.** The core promise of EtaQuotes is one-tap
   copy and share. No banner, interstitial, rewarded prompt or any ad surface may appear
   on, before, during or immediately after: tapping Copy, WhatsApp/Facebook text share,
   WhatsApp Status (9:16) or Facebook square image export, Quote Maker download/share
   image, or saving to favourites/My Quotes. If an ad is ever found in one of those
   paths, it is a bug — remove it before release.
2. **Never lock quotes or categories.** All 8,014 quotes, all 82 categories, search,
   favourites, Quote of the Day, listen aloud and the quote maker stay fully free. Ads
   must never gate core content — "nothing locked" is in the store listing.
3. **Never on the Quote of the Day card or the first screen of a session.** The morning
   quote is the habit; do not put an ad between the user and it.
4. **Test ads first.** Every ad unit ships with Google test ad unit IDs / test devices
   until the production switch; live ads only in the production build after verification.
5. **Declarations before release.** Ads declaration (Yes), Data Safety update, privacy
   policy update and app-ads.txt must all be live/submitted *before* the first ad build
   reaches users (see flip checklist below).
6. **Never click our own ads.** See invalid-traffic rules.

## Placements

### 1. Banner — browse surfaces only
- Where: bottom of the Categories list, search results, and the Saved/favourites list.
  One banner per screen, anchored, standard adaptive size.
- Where never: Home (Quote of the Day), the quote feed card screen (copy/share actions
  live there — accidental-click risk), Quote Maker and its export preview, My Quotes
  editing, reminder/settings screens, the privacy page, or any screen where a tap target
  sits close enough to cause accidental clicks (keep clear spacing from buttons, the
  bottom navigation and list items).
- Behaviour: collapses/hides cleanly when no ad fills (no empty grey box, no layout jump
  that shifts content under the user's finger). No refresh faster than AdMob policy
  allows (default refresh; never manual rapid refresh).

### 2. Interstitial — natural breaks only, capped
- Trigger candidates (natural breaks, user-initiated transitions only):
  - After a long browsing session in a category, when the user taps back to Categories
    (e.g. after viewing 15+ quotes in that category visit) — never mid-quote, never on
    swipe, never on app open, never on back-press from the first quote.
  - Returning to Home after finishing a Saved/collections browse session.
- Never a trigger: copy, any share (text or image), maker export, saving a favourite,
  opening Quote of the Day, toggling dark mode/reminder, listening aloud.
- Frequency caps (all must pass before showing):
  - Minimum **3 minutes** between interstitials, and maximum **4 per day** per user.
  - Maximum **1 interstitial per category-browsing session**.
  - No interstitial in the user's **first session** or first day — let them experience
    the app ad-light and form the daily habit first.
  - No interstitial if a rewarded ad was watched in the last 10 minutes.
  - Skip silently if the ad is not loaded — never make the user wait on a spinner, and
    never delay a share sheet or download for an ad.
- The content the user asked for is always shown first; an interstitial, if any, comes
  only after the user chooses to move on from a natural break.

### 3. Rewarded — optional extras only
- Always user-initiated from a clearly labelled button ("Watch a short ad to unlock…"),
  never auto-played, never required, never shown as a prompt after copy/share.
- Rewards are cosmetic/convenience extras only, for example:
  - Extra Quote Maker templates, fonts or text colours beyond the free 8/4/5
  - Extra app themes/accent colours, or a printable/shareable quote-card style
  - A temporary ad-light period (e.g. "watch to remove banners for 24 hours")
- Never rewarded-gated: any quote or category, copy, WhatsApp/Facebook share (text or
  image), maker export of the free templates, favourites, search, Quote of the Day,
  reminder, streak, listen aloud, dark mode. If the user never watches a rewarded ad,
  the full app still works exactly as listed.
- Grant the reward only on the SDK's reward-earned callback; handle dismissal without
  reward gracefully with no penalty messaging.

## Explicitly not planned
- App-open ads (hostile to a quick morning Quote of the Day check).
- Native ads disguised as quote cards in the feed (deceptive next to real quotes;
  accidental clicks, copy/share confusion and trust damage).
- Ads in notifications, or notifications promoting ads.
- Ads on share images themselves — exported WhatsApp Status/Facebook pictures stay clean.
- Any ad format targeting children — audience is 13+, not child-directed.

## Flip checklist — before ANY ad release (in order)
1. Denis gives the word for the AdMob stage and brings AdMob: create the EtaQuotes app in
   AdMob, create ad units (banner / interstitial / rewarded), supply the **publisher ID**
   (pub-…) and ad unit IDs. (IDs are pasted into config by Denis's route — never through
   chat/memory if he prefers; they are identifiers, not passwords, but follow his call.)
2. Integrate the AdMob SDK with **test ad unit IDs**; register Denis's phone as a test device.
3. Implement placements exactly as above, with the frequency caps in code (persist
   counters on device; reset the daily cap by local date).
4. Verify on device: no ad surface reachable from copy/share/maker export/favourite save;
   banner absent from excluded screens; interstitial caps hold; rewarded grants only on
   callback; no-fill collapses cleanly; share sheet and image download are never delayed.
5. Consent/privacy: implement Google's User Messaging Platform (UMP) consent flow where
   required (EEA/UK etc.) before requesting ads; honour consent choices.
6. Update declarations **before** release — all four, no exceptions:
   - Play Console ads declaration → **Yes** (currently No for the zero-ad build)
   - Data Safety → declare AdMob collection/sharing (advertising ID, approximate
     location, app activity as applicable to the integrated SDK version)
   - Privacy policy → publish the advertising update at
     https://etaquotes.vercel.app/privacy.html *before* the ad build rolls out
     (section 8 of the current policy already promises this order)
   - `app-ads.txt` → publish at https://etaquotes.vercel.app/app-ads.txt with the real
     publisher ID; confirm AdMob verification (can take up to 24h after the Play listing
     website points to etaquotes.vercel.app)
   - `AD_ID` permission if required by the SDK/target API level; re-check the merged
     manifest and `play-console-answers.md` permissions list
7. Switch test → live ad unit IDs only in the production build; bump versionCode;
   staged rollout; monitor AdMob policy centre and Play vitals after release.
8. Update store copy if needed so nothing claims "no ads" once ads ship (current listing
   deliberately avoids a permanent no-ads claim; the in-app More note must be updated too).

## Invalid-traffic rules (protect the AdMob account)
- **Never click ads in EtaQuotes ourselves** — not Denis, not testers, not family.
  During closed testing use test ads only, which are safe to tap; live ads are never to
  be tapped by anyone connected to the app.
- Never ask, incentivise or hint for users to click ads ("support us by clicking" is
  prohibited). Rewarded ads are the only sanctioned "watch to support" mechanic, and only
  for the stated in-app reward.
- No accidental-click design: keep ads clear of Copy/Share/Save buttons, navigation and
  maker controls; no layout shifts that move content under a tap. This is why the quote
  feed screen carries no banner at all.
- Do not generate artificial impressions (no auto-refresh loops, no ad reloading on
  timers, no showing ads to bots/emulators outside test mode).
- If invalid traffic is suspected (spikes, policy warnings), pause the ad units,
  investigate, and follow AdMob policy centre guidance — account suspension would affect
  ETA's other apps (EtaPrep etc.) under the same AdMob account, so treat this as
  portfolio-level risk.

## Engagement-feed placements (added 2026-12-27, plan only)
Native ad card in For You feed every ~12–15 cards; interstitial only at
natural exits (Daily 7 complete, Maker export exit, Home return after long
session, frequency-capped); optional rewarded for early Golden template /
streak freeze. Never on copy/share/save/export or first open.
