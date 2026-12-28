# The App Store page: words, pictures, search, reviews, featuring

Checked against Apple's pages 2026-12-27; Apple changes these often, so re-open a linked page before relying on a limit.
**[P]** Apple says it. **[V]** a vendor selling store tools. **[J]** judgment. **[?]** not settled.

## Contents
1. Fields and limits · 2. Rewriting name, subtitle, keywords · 3. Description and other words · 4. Pictures and video · 5. Extra pages and tests ·
6. Ratings and reviews · 7. Featuring · 8. Events, codes, bundles · 9. Rules that get copy rejected · 10. Kids · 11. Set-up checks

## 1. Fields and limits
| Field | Limit | Counts for search? | Changes without a new version? |
|---|---|---|---|
| Name | 30 characters | Yes | No |
| Subtitle | 30 | Yes | No |
| Keywords | 100; count **bytes** (Apple's pages disagree) | Yes | No |
| Category | 1 + 1 (games: 2 subcategories) | Yes | No |
| Promotional text | 170 | No | **Yes, any time** |
| Description | 4,000 | Not for keywords | No |
| What's New | 4,000 | No | each version |
| Screenshots | 1 to 10 a device size | Apple lists none | version, or Asset Library |
| Previews | 3, up to 30 s | no | same |

Ranking = words (name, subtitle, keywords, main category) plus behaviour (downloads, ratings) [P,
[search](https://developer.apple.com/app-store/search/)]. Nobody outside knows the weights, and App Store Connect gives **no data by keyword** [P].
Whether caption text in screenshots counts is disputed [?]: write captions for people. Name and subtitle are shared by iPhone, iPad and Mac;
the description can differ by platform.

## 2. Rewriting name, subtitle, keywords
Read `research.md` first for the buyers' own words. Then:
1. List 20 to 40 phrases a buyer might type: what it is, what it's for, who it's for, the feeling, the occasion.
2. For each: who already shows up (`storefront.py compare`), how strong they are (ratings), and where this app comes (`rank`). A small app
   wins specific phrases ("calm nature painting"), not one big word ("drawing"). One vendor found 82% of game keyword readings showed no
   rank at all [V].
3. **Name**: brand plus the plainest strong phrase. **Subtitle**: what it does or who it's for, in words not in the name. A subtitle that
   is only a feeling wastes the second-best search field: say what that costs, then let the owner choose.
4. **Keywords**: single words, commas, no spaces after commas; nothing already in the name, subtitle or category; no plurals of a word
   already there; no "app", "game", "the"; never a competitor's name or a trademark [P]. A tool that works *with* a named thing
   (a file format, a style guide) says so truthfully in the description ("checks Word files"), and keeps the name out of the name, subtitle and keywords.
5. Offer **three real options**, each with counts, the searches it reaches, and what it gives up. Recommend one.
6. Check each: true of the shipped build, sayable aloud, spellable after hearing it once, no live trademark (search the USPTO; a lawyer decides).

Count exactly: `printf %s "text" | wc -m` for characters (UTF-8 locale), `wc -c` for bytes.
**Other languages**: the US store also searches Spanish (Mexico) and several other listings' keywords [P]. An honest Spanish page is
worth doing; stuffing English words there is a grey area. English (UK) serves many countries: fill it.
One vendor saw keyword changes take most of their effect within days [V]. Write down ranks before changing anything.

## 3. Description and other words
- Only the first lines show before "more". First sentence: what it is and what the buyer gets. Then the strongest proof.
- Plain words, short sentences, "you". Name things a person can picture ("a tree rises under your finger"), not "immersive" or "relax and
  unwind". For a tool: the job it does, and how fast.
- Say what is absent when buyers hate it (ads, accounts, subscriptions), only if true. Say how it is paid for.
- Cut anything a rival could say word for word. No "best", "#1", prices, or other apps' names.
- Promotional text needs no review and most apps leave it empty: use it for news, a season, "on sale this week" (never the figure).
- What's New: the most important change first, human voice, real changes only.
- Check every claim against the app's **privacy label, permissions and price** as well as its features: "nothing collected" beside a label that lists Location is a contradiction buyers and reviewers notice.
- The owner's voice wins over a formula. Read samples of what they've approved, and match it.

## 4. Pictures and video
- The first 1 to 3 screenshots appear in search: they do most of the selling. First: the core action, happening. One idea each.
- **More than half of each device's set must show the app in use**, controls and all [P, 2.3.3]; to be safest, all of them.
- Previews play muted: the first two seconds must work without sound. Only footage of the app [P].
- Video does not always win: Apple's own case study includes a page that did better without one.
- **Header and search-results art** (since 5 Oct 2026; iOS 27+) are reviewed separately from the app, so seasonal art can be ready early.
  No prices, unprovable claims, web addresses or awards from Apple ([specs](https://developer.apple.com/help/app-store-connect/reference/app-information/creative-assets-specifications)) [P].
- Cheap test: show the first screenshot to five strangers for five seconds. "What is this? Who is it for?"

## 5. Extra pages and tests
- **Custom product pages**: up to 70, each with its own pictures, promotional text and link; can replace the main page for chosen
  keywords already in the keyword field [P]. Good for one page a kind of buyer. iPhone and iPad only.
- **Page tests** (Product Page Optimization): pictures, icon, video; never name, subtitle or **price**; 90 days at most. To see 3% rise to
  4% takes about 4,200 people *per version*. Under about 100 unique impressions a day, don't: make one bold change and compare months.
  App Store Connect estimates the time first: read it.
- **Mac**: none of these exist there. The levers are the page itself, price and featuring.

## 6. Ratings and reviews
- Ask with Apple's own prompt only (`requestReview`), after a satisfying moment, never at first launch or from a button. It shows at most 3
  times a year. A "Rate" button should instead open the store page with `?action=write-review` [P].
- **Never**: paying, rewarding, asking only happy people, family and friends, fake ones. Apple expels for it; US law fines for it.
- People who got the app by **promo code can't rate it** [P].
- Reply to low stars first: thanks, the fix or the truth, no selling. Draft for the owner; replies are public.
- Quoting a review elsewhere needs its writer's permission [P]. Don't reset ratings.
- A repeated complaint is a product task. Put it in the repo's to-do before spending an hour on reach.

## 7. Featuring: free, and the biggest single lever
Every strong paid-game story found ties its peaks to being featured by Apple. Most nominations miss; a feature can still bring only about $1,200.
- App Store Connect ▸ app ▸ Featuring ▸ Nominations. Launch, new content or enhancements. Apple says 2 weeks, 3 weeks and up to 3 months in
  different places: aim for **8 to 12 weeks**, never under 3.
- Apple says it weighs experience, design, originality, accessibility, localization, and the page itself. Staff advise: be novel, have great
  art, tell the story of the maker, nominate updates too, try again after a miss.
- [Limits](https://developer.apple.com/help/app-store-connect/reference/nominations/nominations-template): name 60 characters, description 1,000, details 500, 5 links. The maker's true story is the part only the owner can give: ask for it.

## 8. Events, codes, bundles
- **In-app events** (iPhone and iPad): need real new content; mostly bring back owners, so worth less to a paid app with nothing more to sell. A price cut
  alone doesn't qualify. Games can get a "Now On Sale" badge only through an accepted nomination (US).
- **Promo codes**: 100 free copies per version per platform, gone 4 weeks after they're made. For press and creators. Offer codes are for
  in-app purchases and subscriptions only: a paid app can't discount for one person.
- **Bundles**: 2 to 10 of the owner's apps for less than their sum; a free extra listing. Weigh whether the same person wants both.
- **Schools**: tick the volume discount (20 or more copies). Bulk buying doesn't work with in-app purchases, an advantage for one-price apps.

## 9. Rules that get copy rejected ([guidelines](https://developer.apple.com/app-store/review/guidelines/))
2.3.1 no promise the app doesn't keep, **on the website and ads too**, and no false "was" price · 2.3.3 screenshots show use · 2.3.7 no prices, other
apps' names or unprovable claims in name, subtitle, pictures · 2.3.8 everything fit for age 4; "For Kids" only in the Kids category ·
2.3.10 no mention of other mobile platforms · 4.1 no one else's brand · 4.3 no near-copies of your own app, one per theme · 5.6.3 no gaming of reviews, charts or referrals.
Say "for iPhone and iPad", not "iPhone Drawing". Use Apple's badge unaltered, at least 40 px high.

## 10. Kids
- Age bands are 5 and under, 6 to 8, 9 to 11: pick one. **Once approved in the Kids category the rules hold for good.**
- No links out, purchases or "more apps by us" except behind a parental gate; no third-party analytics or ads [P, 1.3, 5.1.4]. Keep the rating
  request in the grown-ups' area. No such area? Then no request in the app: ask on the website, in What's New and when parents write in.
- Write to the parent: what the child does, what it doesn't do (ads, accounts), what it leaves behind. No learning claims without proof.
- An app **outside** the Kids category may not suggest anywhere on its page that children are its main audience.

## 11. Set-up checks, once per account
Small Business Program joined (15%, not automatic) · EU trader status settled (traders' address and phone are shown publicly: the owner's
decision) · Paid Apps agreement signed · App Store tags looked at (US only; wrong ones can be switched off) · age-rating questions current ·
accessibility labels filled in · a campaign link made (`website-and-tracking.md`).
