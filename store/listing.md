# EtaQuotes — Google Play Store Listing

Prepared 2026-12-27 (Stage 4 store pack), updated for v1.2. Developer: Denis (ETA).
App live at https://etaquotes.vercel.app. **Current build v1.2 (versionCode 3): AdMob integrated,
TEST ADS ON for closed testing; flip ADMOB_TESTING=false + rebuild for production.**
Privacy https://etaquotes.vercel.app/privacy.html · Terms https://etaquotes.vercel.app/terms.html ·
Delete data https://etaquotes.vercel.app/delete-data.html · About https://etaquotes.vercel.app/about.html
Character limits: title 30, short description 80, full description 4,000.
Counts below were measured on the exact text in this file (see verification note at the end).

---

## App title (30 characters max)

**EtaQuotes: Daily Quotes** (23/30 characters)

Tagline (for graphics / feature text, not a Play field): **Words that lift you, every morning**

## Short description (80 characters max)

```
82,000 daily quotes in 82 categories — copy, share to WhatsApp, no login.
```

(72/80 characters)

## Full description (4,000 characters max)

<!-- FULL-DESCRIPTION-START -->
```
EtaQuotes — words that lift you, every morning.

Find the right words for any moment. EtaQuotes gives you 82,000 original quotes across 82 categories — life, love, marriage, money, motivation, funny lines, African proverbs, clean Pidgin humour and messages for every occasion. No login, no registration, nothing locked: open the app and start reading.

COPY AND SHARE IN ONE TAP
• Tap to copy any quote, ready to paste anywhere
• Share as text to WhatsApp and Facebook
• Share as a picture: tall 9:16 images made for WhatsApp Status, and square images made for Facebook posts
• Double-tap to save a quote to your favourites

82 CATEGORIES FOR EVERY MOOD AND MOMENT
• Life & Mindset: Life, Motivation, Success, Money & Wealth, Business & Hustle, Wisdom, Happiness, Self-Love, Confidence, Discipline, Faith & Prayer, Healing, Never Give Up and more
• Love & Family: Love, Romantic, Marriage, Husband & Wife, Relationship, Friendship, Family, Mother, Father, Missing You, Heartbreak & Breakup, Apology & Forgiveness, Wedding and Anniversary
• Fun & Social: Funny, Sarcastic, Savage (clean), Pidgin Humour, African Proverbs, Sad, Fake Friends, Travel, Food, Music and more
• Occasions: Birthday, Good Morning, Good Night, Weekend, Monday Motivation, New Month, Congratulations, Thank You, Christmas, New Year, Valentine's Day, Eid, Easter, Graduation, New Baby and Retirement

AFRICAN WISDOM, IN YOUR OWN VOICE
• Traditional African proverbs, labelled by origin
• Clean Pidgin humour you can share anywhere
• Quotes written for real life — hustle, family, faith, patience and starting again

MAKE YOUR OWN QUOTE PICTURES
• Quote Maker with 8 templates, 4 fonts and 5 text colours
• Add your name or signature, or your own photo as the background
• Export in WhatsApp Status (9:16) and Facebook square sizes
• Save your own lines in My Quotes — they stay on your phone

A SMALL DAILY HABIT
• Quote of the Day, new every morning
• Optional daily reminder at a time you choose
• Streak counter to keep you coming back
• Listen aloud: tap Listen and EtaQuotes reads the quote to you
• Search across all 82,000 quotes and category names
• Favourites grouped into collections by category
• Dark mode for night reading

MADE TO BE SIMPLE
• No login and no registration — every category is open from the first tap
• Your favourites, your own quotes and your settings stay on your device
• Online-first: fresh quotes load with an internet connection, and your saved quotes and the last loaded library are cached on your phone so the app never opens blank

Whether you need motivation before work, words for your wife or husband, a birthday message, an apology that sounds right, or a funny Pidgin line for your status, EtaQuotes has the words ready.

Download EtaQuotes and share your first quote today.
```
<!-- FULL-DESCRIPTION-END -->

(2,788/4,000 characters — verified by script against the text between the markers above; update this count if the text is edited.)

## Category and tags

- **Category:** Lifestyle
- **Tags (choose up to 5 in Play Console):** Quotes, Daily quotes, Motivation, Inspiration, Lifestyle
  - If any tag is unavailable in the console picker, use the closest offered equivalent (e.g. "Inspirational quotes", "Self-improvement"); do not force unrelated tags.
- **Content rating:** Everyone expected (see `play-console-answers.md`)
- **Contains ads:** No in this build (AdMob is a separate later stage; declaration must change before any ad build is released — see `ad-placement-plan.md`)
- **In-app purchases:** No
- **Target audience:** 13+; not directed at children (see `play-console-answers.md`)

## Contact and website

- **Developer name:** ETA
- **Contact email:** fmddenis@gmail.com
- **Website:** https://etaquotes.vercel.app
- **Privacy policy URL:** https://etaquotes.vercel.app/privacy.html
- **Package name:** com.eta.etaquotes

## ASO / keywords notes

- **Primary keywords (in title/short/full description, naturally placed):** daily quotes,
  quotes, motivation quotes, love quotes, marriage quotes, funny quotes, WhatsApp Status quotes.
- **Secondary / long-tail:** birthday wishes, good morning quotes, good night quotes,
  African proverbs, Pidgin funny quotes, money quotes, success quotes, apology messages,
  heartbreak quotes, quote maker, quote pictures, inspirational quotes, life quotes.
- **Why these:** title carries the head term "Daily Quotes"; the short description carries
  the honest counts (82,000 / 82), the WhatsApp share use-case and the no-login
  differentiator. Category names in the full description double as search terms users
  actually type ("good morning", "birthday", "marriage") — keep them if copy is trimmed.
- **Differentiators to protect in copy:** African proverbs + clean Pidgin humour (a lane
  the big global quote apps do not serve), WhatsApp Status 9:16 + Facebook square image
  share, quote maker, no login, nothing locked. Do not add claims the build does not
  support: no "offline", no "free forever", no celebrity/famous-quote claims (content is
  original lines plus traditional proverbs labelled by origin), no invented counts —
  82,000 quotes / 82 categories must match the shipped build.
- **Localisation later (not launch):** if Play data shows strong Nigerian/Ghanaian/Kenyan
  traffic, consider en-NG listing localisation first; do not machine-translate the quote
  library itself.
- **Review prompts:** never prompt for a rating in exchange for content; if a review
  prompt is added later, place it after a successful share/save, capped, dismissible.

## Graphic asset checklist

Play Console requirements; capture/produce at packaging time from the real app.
Palette: warm ivory `#FFF8EE`, deep plum `#3B1F4E`, sunset coral `#FF6B4A`, amber `#FFB347`
(coral→amber gradient). Not green.

- [ ] App icon — 512 × 512 PNG, 32-bit, max 1 MB (deep-plum rounded square, amber
      quotation mark, coral→amber sunrise over an open book; readable at small size)
- [ ] Feature graphic — 1024 × 500 PNG/JPG ("EtaQuotes — words that lift you, every
      morning" with a real quote card; no misleading badges, star claims or price claims)
- [ ] Phone screenshots — minimum 2, aim for 6–8, portrait 1080 × 1920 (or 9:16), real app screens:
  1. Home — greeting, "What do you need today?" chips, Quote of the Day
  2. Quote feed card with Copy / WhatsApp / Facebook / Save actions visible
  3. Categories — the 82 categories in their 4 groups with real counts
  4. Share image preview — WhatsApp Status 9:16 export
  5. Quote Maker — template, font and signature controls
  6. African Proverbs or Pidgin Humour category (the differentiator lane)
  7. Saved favourites grouped into collections
  8. More — streak, daily reminder, dark mode
- [ ] Optional: 7-inch and 10-inch tablet screenshots (only if tablet layouts are
      genuinely supported — do not stretch phone captures)
- [ ] Optional: promo video (YouTube URL) — only if produced; not required for launch
- [ ] Screenshot captions checked: no "offline", "free forever" or famous-quote claims;
      counts shown (82,000 quotes / 82 categories) must match the shipped build

## Verification note

Title, short description and full description character counts were measured by script
on the exact strings above on 2026-12-27. If any text is edited, re-count before
pasting into Play Console — the console rejects over-limit fields.
