# EtaQuotes — Stage 2 Design Sample (2026-12-27)

**Version marker in app:** "Stage 2 design sample v0.1"
**Name:** EtaQuotes (confirmed by Denis 2026-12-27) · Store title: "EtaQuotes: Daily Quotes" · Package suggestion: com.eta.etaquotes
**Status:** Design sample for Denis's approval. No login, no AdMob, no Play/App Store work.

## Palette (not green, not maroon)
| Role | Hex |
|---|---|
| Warm ivory background | `#FFF8EE` |
| Card surface | `#FFFDF8` |
| Deep plum header/text | `#3B1F4E` |
| Sunset coral | `#FF6B4A` |
| Amber | `#FFB347` |
| Soft teal (small accent only) | `#2A9D8F` |
| Muted plum-grey text | `#7A6A86` |
| Dark-mode background | `#1D1229` |

Coral→amber gradient is used for the logo sun, buttons/active states and quote cards.
Each category has its own colour pair + icon so Categories looks rich, not one flat colour.
Quote text: big Georgia serif. UI: clean system sans.

## Logo
Inline SVG (crisp at any size, no image dependency): deep-plum rounded square,
amber quotation mark, coral→amber sunrise circle rising over an open book.
Meaning: "words that lift you" — a new quote every morning.
App-icon version is shown in the app under More → App icon, and as the favicon.

## Screens in this sample (all tappable)
1. **Home** — greeting by time of day, "What do you need today?" situation chips
   (Motivate me, Make her smile, Birthday, Apology, Heartbreak, Money mindset,
   Good morning, Marriage words, Make me laugh, African wisdom), Quote of the Day
   card, 6 category highlights.
2. **Quote feed** — one quote per card, swipe / ‹ › / double-tap to save,
   category colour themes, Copy (real clipboard), WhatsApp / Facebook / Share
   (text share in sample), Save (persists in localStorage).
3. **Categories** — 82 planned categories in 4 groups (Life & Mindset 30,
   Love & Family 17, Fun & Social 15, Occasions 20), each with colour + icon +
   planned launch count labelled as target/sample. Categories with sample
   quotes open the feed; others say they load in Stage 3.
4. **Quote Maker** — write your quote, name/signature, 7 templates, 4 fonts,
   9:16 WhatsApp Status / square Facebook preview. Image download + own photo: Stage 3.
5. **Saved** — favourites from localStorage, removable, no account.
6. **More** — app icon, dark-mode toggle (works, persists), Stage 3 features listed
   (daily reminder, listen aloud, widget).
Bottom nav: Home · Categories · Maker · Saved · More.

## Sample content (verified counts)
42 original sample quotes, 7 categories × 6: Motivation, Love, Marriage,
Money & Wealth, African Proverbs, Pidgin Humour (clean), Good Morning.
All written for the app / well-known proverbs labelled by origin. Nothing scraped,
no famous-quote misattribution. Full library target 8,000–12,000 in Stage 3.

## Sample vs Stage 3
- Sample now: design, navigation, copy, text share, save, dark mode, maker preview.
- Stage 3: full content load (all 82 categories), 9:16/square share **images**,
  maker image export + own photo, search, collections/occasion packs, quote of
  the day + reminders + streak + widget + listen aloud, Android build.
- After Stage 5 testing + Denis's confirmation only: AdMob + Play publishing.

## Open decisions for Denis
1. Approve / adjust this look (colours, logo, layout)?
2. **Online-required vs offline — still undecided.** Plan recommendation was
   online-first with cached favourites; Denis has not decided. Not decided here.
3. Any categories to add/remove before Stage 3 content build?
