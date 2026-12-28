# Paid ads: whether to, how, and when to stop

Researched 2026-12-27. Ad platforms change monthly: re-open the linked page before quoting a limit or a price.
Labels: **[P]** the platform's own page. **[P-extract]** its own page, seen only in a search extract. **[V]** a vendor selling
ad tools (useful, not neutral). **[1]** single source. **[M]** arithmetic. **[J]** judgment, not a sourced fact.

## Contents
1. The verdict · 2. Break-even · 3. Is it allowed to run yet? · 4. Apple Ads · 5. Zero impressions · 6. Google Ads ·
7. Other networks, sponsorships · 8. Did the ad cause the sale? · 9. Kill and scale tables · 10. Traps

## 1. The verdict
For an app that earns a few dollars once per buyer, ads are **off by default** [J]. They are a small paid experiment to learn which
words people search for, not a way to grow. Published costs per install are mostly at or above what one sale earns, and nobody
publishes how many ad taps become a *purchase* of a paid app (searched for, not found). Say this plainly when the owner asks for
ads; then, if they still want them, run the test below with a loss agreed in advance.
**A Mac-only app probably can't use Apple Ads**: Apple's set-up page asks for an iPhone or iPad app [P], and nothing was found saying Mac-only ones are accepted. Assume not: skip sections 3 to 5 and Apple's new-account credit unless Apple's support says otherwise.

What changes the verdict: a higher price (strongest), several apps whose buyers demonstrably buy the others, or a measured
page-to-purchase rate high enough to pay for a tap.

## 2. Break-even
`proceeds = price × 0.85` (Small Business Program; before refunds, which take another 3 to 5%). With no repeat revenue, that is the most one sale may cost.
`most a tap may cost = proceeds × (sales ÷ taps)`

| Price | Proceeds | Most per tap if 30 in 100 buy | if 10 in 100 | if 5 in 100 |
|---|---|---|---|---|
| $2.99 | $2.54 | $0.76 | $0.25 | $0.13 |
| $4.99 | $4.24 | $1.27 | $0.42 | $0.21 |
| $9.99 | $8.49 | $2.55 | $0.85 | $0.42 |

Published US costs (none separates paid apps from free, so they flatter a paid one):

| Source | Per tap | Per install |
|---|---|---|
| AppTweak [V], US games, search results, medians, 2025, ~2,800 advertisers ([page](https://www.apptweak.com/en/aso-blog/apple-ads-benchmarks)) | $2.03 | $4.63 |
| the same: generic words / competitor words / discovery | $2.81 / $3.34 / $0.64 | $7.84 / $8.69 / $1.34 |
| Adapty [V], US, subscription apps, Jul 2026 ([page](https://adapty.io/blog/apple-ads-benchmarks-2026/)) | $1.58 | $2.51 |
| AppsFlyer [V], iOS US, Q3 2026: puzzle / simulation ([page](https://www.appsflyer.com/blog/measurement-analytics/gaming-app-market-benchmarks-q3/)) | | $9.48 / $4.23 |

For ads: discovery campaigns ($1.34) sit under break-even if a paid app converts as well as a free one. One indie bought Reddit
installs at $0.82 [1]. Against: an indie puzzle maker tried eight sources, about −90% return
([2019](https://www.gamedeveloper.com/business/an-indie-game-developer-discovering-the-world-of-user-acquisition-and-advertising-with-numbers-));
eBay's field experiments found ads on its own name bought sales it would have had anyway
([NBER](https://www.nber.org/papers/w20171)). Not found: any documented $3 to $5 paid iOS game with real spend and real sales.

## 3. Is it allowed to run yet?
All four, or no ads [J]:
1. The store page is finished (its screenshots, name and subtitle would not embarrass you next to the competitors').
2. 28 days of daily sales are recorded with no ads running.
3. The page-to-purchase rate is known (App Store Connect), and it can pay for a $0.50 tap by the formula above.
4. The owner has said the total they accept losing. Suggest Apple's $100 new-account credit first, then at most $100 an app.

## 4. Apple Ads (was Apple Search Ads until April 2025)
- **Advanced** charges per *tap*, whether or not the person buys. **Basic** charges per install, with no keywords or search data
  ([compare](https://ads.apple.com/app-store/help/apple-ads-basic/0001-compare-apple-ads-solutions)) [P].
- **Use Manage Bids, not Maximize Conversions** [J]: a bid is a true ceiling per tap; Maximize Conversions' target is only an
  average, its Search Match cannot be turned off, and Apple wants a budget for **5 installs a day** and two weeks' patience
  ([P](https://ads.apple.com/app-store/best-practices/maximize-conversions)). $10 a day at a $2.50 target buys 4: under-funded.
- **"Installs" are not sales**: they include redownloads, which earn nothing on a paid app
  ([glossary](https://ads.apple.com/app-store/help-glossary) [P]). Set customer type New Users; read tap-through *new downloads*.
- **Never set age or gender.** It drops everyone with Personalized Ads off, 78% of App Store search volume in FY24, and breaks
  attribution ([P](https://ads.apple.com/app-store/help/ad-groups/0021-modify-audience-settings)). Reach parents by *words*
  ("drawing for toddlers"), not demographics.
- **Kids apps**: the policies hold no ban and Apple publishes a success story for an app made for ages 0 to 5. No explicit written
  permission found: say so.
- App **bundles cannot be advertised** [P]; it needs an iPhone or iPad app [P].
- **Shape** ([Apple's](https://ads.apple.com/app-store/best-practices/campaign-structure) [P]): brand, category, competitor and
  discovery campaigns, each exact match except discovery (broad, plus a Search Match group), with the other campaigns' words as exact
  negatives in discovery. **Under $10 a day** [J]: only discovery plus 10 to 20 exact category words. Skip competitors. Buy your own
  name only if someone else's ad sits above you.
- Broad is the default match type for new keywords and match type cannot be changed after saving [P]. Starting negatives: `free`, and
  whatever the app is not.
- **The real prize is the search terms report.** Words that sold go into the name, subtitle and keyword field, where they are free.
- The Campaign Management API shuts down 2027-01-26; build only on the Apple Ads Platform API [P-extract].

## 5. Zero impressions: check in this order
Exactly zero (rather than a trickle) points at status before bids [J]. Causes from Apple's
[performance](https://ads.apple.com/app-store/help/reporting/0007-tips-for-solving-performance-issues) and
[setup](https://ads.apple.com/app-store/help/get-started/0052-solve-setup-and-access-issues) pages [P].
1. Status of account, campaign, ad group **and** ad: hover for the reason ("On Hold": end date passed, no payment method, card refused).
2. Payment and agreements accepted; the start date is not in the future.
3. The app is on sale in that country; the ad is not waiting for review.
4. The date range is right and 48 hours have passed (the dashboard leaves out today).
5. Audience is "Reach All Eligible Users" (under 5,000 people is put on hold).
6. Search popularity of each word: a 1 may simply have no traffic.
7. Impression share and suggested bid: a popular word with a low share means outbid.
8. The name, subtitle and keywords contain the idea being bid on.
9. Only then raise the bid, one step, and never past the break-even tap price.

## 6. Google Ads
- **App campaigns for iOS: no.** Measuring installs needs Firebase or a measurement partner's code in the app
  ([P](https://support.google.com/google-ads/answer/6100665)), and guidance is a budget of 50× the target per install a day.
- **Search ads to the website: rarely.** A click must survive two steps. At $1.63 a click ([V](https://localiq.com/blog/search-advertising-benchmarks/)),
  30% reaching the store and 10% buying, one sale costs $54 [M]. Google can only ever count the button tap, never the sale.
- **Zero impressions**: a cost target set too low forgoes clicks, and Target CPA ads stop if tracked conversions go missing
  ([P](https://support.google.com/google-ads/answer/6385155)); "low search volume" words stay inactive whatever the bid [P-extract];
  new accounts can wait up to 5 business days for review [P].
- "Tree growing" words were once refused as recreational drugs (2026): check each ad's policy status.
- If run anyway: Maximize Clicks with a maximum click price, Search Partners and Display off, location "Presence", an end date.
- Kids' apps: aim at adults, in adult words; on "made for kids" content no personalization, no trackers, nothing urging a child to
  buy or pester ([P](https://support.google.com/adspolicy/answer/9683742)).

## 7. Other networks and sponsorships
App-install campaigns on Meta, TikTok, Pinterest and Reddit want code in the app or a measurement partner. *Traffic* campaigns to a web
page do not, but find clickers, not buyers. If one is tested at all: Reddit (calm adult games) or Pinterest (calm, art, children's activities), $5 a day,
14 days, $70 the most to lose, to a campaign link. Expect a loss; buy knowledge [J].

Sponsorship prices (vendor guides, wide disagreement): podcasts about $25 to $40 per 1,000 downloads; parenting newsletters about $12
per 1,000 [1]; creators with 10,000 to 100,000 followers $150 to $5,000. Divide by proceeds before saying yes: $150 needs 36 sales at
$4.24. Free codes to small creators cost nothing (`free-channels.md`).

## 8. Did the ad cause the sale?
An ad network sees its click; App Store Connect sees a sale; nothing joins them for one person. What works with no code in the app:
one **campaign link** per effort (`website-and-tracking.md`), and Apple Ads' own report. Then an **on/off test**: 14 days on, 14 off,
no price change, feature or update in either. `extra sales = sales with ads − usual sales`.

How weak small samples are [M] (95% confidence, 80% power): at 1 sale a day, 14 days on and off only notices ads that **more than double**
sales; at 5 a day, +2.7 a day. $100 for 10 sales looks like $10 each; the honest range is $5.44 to $20.85.

## 9. Kill and scale tables
Zero sales after N taps means the true rate is under `3 ÷ N` (95%). In money: at break-even, seeing none after spending 3 × proceeds
happens 5% of the time. Look on fixed days, not daily, and allow 48 hours for late data.

| Sales so far | Stop if spend passes | Grow only if spend is under |
|---|---|---|
| 0 | 3.0 × proceeds | |
| 1 | 4.7 × | |
| 2 | 6.3 × | |
| 3 | 7.8 × | |
| 5 | 10.5 × | 1.97 × |
| 10 | 17.0 × | 5.4 × |
| 20 | | 13.2 × |

Between the lines: unknown; go on only inside the agreed budget. Change one thing at a time, by 20% or less, a week apart.

## 10. Traps
- "Recommendations" optimize spend, not profit. Keep Google's auto-apply off.
- A daily budget is an average: $10 a day can bill about $304 a month. **Always set an end date.** Assume a credit running out does not
  stop the ads.
- Paid reviews, install farms, "guaranteed ranking": never. Apple removes apps and expels developers for it (guideline 5.6.3 [P]), and
  buying fake reviews is illegal in the US ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)).
- An unsolicited message that promises a rank, won't say where ads run, or wants the App Store Connect login: no.
