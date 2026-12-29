# EtaQuotes engagement round — 2026-12-27

Goal (Denis): AdMob comes later, so the app must hold attention like TikTok —
come for 4 minutes, stay 30, keep coming back. All mechanics on-device
(localStorage), no login, no ad code, no fake social proof, nothing core locked.

## Built & live (etaquotes.vercel.app)
1. **For You endless feed** (home centrepiece CTA): full-screen vertical
   snap-swipe cards mixing all 82 categories. Personalised on-device:
   interest weights from saves (+3), likes (+2), shares (+2), copies (+1),
   category opens (+1), views (+0.15); mood check-in boosts 3 categories.
   Session no-repeat set; loads only 250-quote chunks on demand and prefetches
   6 more cards near the end — never downloads 82,000 upfront.
   Like/save/share rail, Copy + WhatsApp Status image buttons, double-tap
   heart burst.
2. **Curiosity cards every 7th card**, rotating: tap-to-reveal daily sign,
   finish-the-quote (3 endings, XP for correct), This-or-That, mood
   check-in (reshapes feed), Quote Battle, surprise box (~18% golden quote).
   Vote percentages are the user's own votes only, labelled as such.
3. **Daily loop:** Daily 7 challenge (7 date-seeded categories, tap-to-reveal
   list, progress ring, confetti + XP + streak freeze on completion),
   streak flame with freeze (miss one day, freeze auto-saves it; earn freezes
   from Daily 7, max 3), XP/levels, 10 badges (first save, collector,
   sharer, explorer 10/40 categories, night owl, 7-day flame, Daily 7,
   golden finder, 500 seen), tomorrow teaser card, NEW TODAY badge.
4. **Come-back hooks:** 6 curiosity reminder-hook copy options (More →
   Reminder hook; used in notification body), streak-at-risk banner after
   18:00 if Daily 7 unfinished, continue-where-you-left-off button,
   weekly recap card (seen/saved/shared/top category) shareable as image.
5. **Session glue:** "You've seen N today" counter in For You, milestone
   confetti at 10/25/50/100/200 seen, per-category collection progress
   (seen x/1,000 in More), 4 unlockable Maker templates by XP
   (100/250/500/900 XP, cosmetic only — core templates always free).

## Future AdMob natural breaks (plan only, zero ad code)
- Native/banner card inside For You feed every ~12–15 cards (labelled ad
  slot), never interrupting a swipe mid-card.
- Interstitial only at natural exits: after Daily 7 completion, after
  leaving Maker export, on returning to Home after a long feed session
  (frequency-capped, e.g. max 1 per 3 minutes).
- Rewarded (optional, user-chosen): "Watch to unlock Golden template early"
  or "+1 streak freeze" — cosmetic/convenience only.
- NEVER on copy, share, save, image export, or first open; nothing locked
  behind ads. Update privacy policy + Data Safety before any ad build.

## Verification
JS syntax checked (both script blocks), live fetch: For You + curiosity
strings present, data index total still 82,000, zero "Stage" text, SW cache
etaquotes-v3. Shortfalls: no headless browser in sandbox, so swipe/observer
behaviour needs Denis's phone test; reminder still web-Notification limits;
vote % is personal only by design.

## Update 2026-12-27 — home rearrangement (Denis)
For You section REMOVED from Home per Denis: people must pick the quote they
want immediately, not be bugged with remembrance/activity. Home order now:
greeting → "What do you need today?" → Level/XP unlock → bold standalone
"Continue where you left off" button → Quote of the Day → Explore categories
→ (very bottom) streak/seen, Daily 7, tomorrow teaser, Your week in words,
badges. Feed code dormant/unreachable. Future AdMob natural breaks move to
category browsing points (e.g. within the 50-quote list / Browse More taps,
Daily 7 completion, Maker export exit) — never on copy/share/save.
