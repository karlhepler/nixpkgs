# Strategy: making it, running it, learning from it, changing it

The strategy is a bet about who will pay, why, and how they will hear of the app. It will be partly wrong. What makes it earn more over
time is writing down what was expected *before* each move, comparing afterwards, and changing the plan when the evidence says so.

## Contents
1. The money question · 2. Writing the strategy · 3. Bets and the loop · 4. Judging small numbers · 5. When to change course ·
6. Lessons that travel · 7. Launch playbook · 8. What to expect · 9. The year

## 1. The money question
Profit from an app = people who see it × share who buy × what is kept per buyer over time − money and hours spent. Find the
**weakest link first**, because fixing a strong one changes nothing:

| What the numbers show | The weak link | Read |
|---|---|---|
| Few people see the store page | Reach | `free-channels.md`, keywords in `store-page.md` |
| Many see it, few open or buy | The page, the offer or the price | `store-page.md`, `pricing.md` |
| People buy but it earns too little each | Price or business model | `pricing.md` |
| Bad ratings, refunds, people stop using it | **The app.** Marketing a leaky app wastes the audience: say so and stop | reviews in `research.md` |
| Nobody can say who it is for | Positioning | `research.md` |
| Nothing is measured | Measurement | `numbers.md` |

Count the owner's hours as a cost. Ten hours for eight sales is worth saying out loud. So is this, when it is true: a small paid app may
never pay for its hours by marketing alone, and the best next move may be a second app for the same people, a different price, or a
different model.

## 2. Writing the strategy
`marketing/strategy.md`, one page, in plain words. Every part marked **known** (with its source) or **guess**:
- **Goal**: money or sales by a date, set by the owner, with today's number beside it.
- **Buyer**: who pays (for a kids' app, the parent), and the moment they want this.
- **Instead of**: what they'd do without the app.
- **Why this one**: what only it has, as something the buyer gains.
- **One line**: the sentence every page and post is built from.
- **Price and model**, why, and when it will be looked at again.
- **Channels**: at most **three** at a time, why each, and what would make us drop it. One person cannot run eight well.
- **Not doing**, and why. This saves re-arguing it.
- **Biggest unknown**: the guess that hurts most if wrong. The next bet should test it.

Order of work when nothing exists yet: positioning → price and model → store page → measurement → featuring nomination → one or two
free channels → more channels → ads last, if ever.

## 3. Bets and the loop
Every move worth more than an hour or any money is a bet, written **before** it starts: the reasons and lesson in `marketing/bets.md`, the bare figures in `marketing/bets.csv`, which is what gets scored (`scorecard.md`).

```
### B7 · 2027-02-03 · Subtitle says what it is · OPEN
Why: 40 of 60 impressions a day never open the page; two of five strangers couldn't say what the app does.
Doing: subtitle "…" becomes "…". Nothing else changes until judged.
Expect: page views per impression from 6% to 8% or more. Sure: 50%. Money: 10 dollars extra by the judging date.
Costs: 1 hour, nothing spent.
Judge on: 2027-03-03, from App Store Connect, 4 weeks against the 4 before.
Stop early if: page views per impression fall under 4% for a week.
```
On the judging date add, whatever the answer:
```
Result: 6% to 6.4% (1,680 → 1,710 impressions). Can't tell: too close for this many people.
Lesson: small wording changes are invisible at our size. Bigger changes next.
Now: keep it (reads better). CLOSED
```
Outcomes are **worked**, **didn't**, **can't tell**. "Can't tell" is common and honest: never dress it up as a win. Keep the losers:
a wrong prediction is the most useful line in the file.

**Each round** (weekly while something is running, otherwise monthly):
1. Get the numbers (`numbers.md`) and add a dated row.
2. Close every bet whose date has come, then run the scorecard.
3. Look for a surprise either way, and ask why before moving on.
4. Say whether the weakest link has moved.
5. Choose the next one to three moves. Rank by (likely gain × how sure) ÷ (hours + money); prefer free, reversible, and whatever
   tests the biggest unknown. Read past lessons first, so a mistake isn't bought twice.
6. Do what needs no permission now; bring the rest to the owner ready to approve.

One change at a time on any one number. Two at once and neither can be judged.

## 4. Judging small numbers
Small apps live in noise. Before calling a difference real:
- Sales counts wobble by about the square root: 16 sales is "about 12 to 20" with nothing changed at all. A change needs to beat roughly
  **2 × √(before + after)** for equal periods. 16 → 24: √40 × 2 ≈ 13, a gap of 8, so can't tell.
- Under about 100 a period, compare months, not weeks.
- Spikes from featuring, holidays, updates, price changes and press spoil comparisons. Mark them in the numbers file.
- A blank in App Store Connect often means "fewer than 5", not zero.
- Several weak signs pointing one way (sales, page views, what people wrote) beat one number.
- When numbers can't decide, use judgment and *say it is judgment*.

## 5. When to change course
| Sign | Do |
|---|---|
| One bet failed | Nothing drastic. Write the lesson; try a different kind of move |
| Three bets on one channel failed or can't be told | Drop the channel; move its hours |
| A channel beat its prediction twice | Put more hours there; look for its limit |
| A **known** in the strategy turned out wrong | Rewrite that part now, and check what stood on it |
| Six months, goal under a quarter met | Whole strategy up for question: buyer, model, or whether to keep marketing this app |
| The market moved (a rival went free, Apple changed a rule) | Re-run the market part of `research.md` |

When the strategy changes: edit `strategy.md`, and add a dated line at its foot with what changed, why, and which bet or number caused it.
The owner agrees to changes of buyer, price, model, goal or budget. Don't lurch: a strategy rewritten every week was never tested.

## 6. Lessons that travel
A lesson that would help the *next* app goes in `~/.config/marketing/lessons.md` too, in one line with its strength:
`2027-03-03 · Subtitle wording changes were invisible under 100 impressions a day · 1 app, weak`.
Raise it to **strong** only when it holds in another app or repeats. When something contradicts a lesson, correct the lesson: that is the
file working. If a reference in this skill proves wrong or out of date, tell the owner what to fix (its source is in the nixpkgs repo,
`modules/claude-code/marketing/`; the deployed copy is read-only).

## 7. Launch playbook
The full version, for an owner with a day or more a week. **With a few hours a week, take only**: price, store page, nomination, a handful of testers, one web page, and the two best-matched channels.
**12 to 2 weeks before**: ten interviews, positioning, price; store page; featuring nomination (up to 3 months ahead); pre-order if the
app has never been released in a country (2 to 180 days, must already be approved; people pay the *lower* of the two prices, so a launch sale reaches them too); website with press page and tagged links; TestFlight with 20 to
50 real people, quotes kept with permission; a Reddit account that already takes part; 15 press names, 50 creators, 10 to 15 short clips.
**Launch week**: release early in the week and *see the page live* before announcing (it can take up to 24 hours). Then the email list, the
communities whose rules allow it, creators, press reminders. Answer every review and email.
**After**: week 2, sales by source, keep the best one or two. Every 6 to 10 weeks a real update with a new nomination. First sale after
about 90 days, then two or three a year. Month 6: another platform, languages, a new price, or the next app.
The long tail is not steady: it is small spikes you cause with updates, seasons and nominations.

## 8. What to expect
Published results of paid mobile games. People publish when results are good or awful, so the middle is unseen:

| App | Price | Result |
|---|---|---|
| Zyl, 2026 | $1.99 | about $1,385 in the year, featured by Apple ([source](https://fleonlabs.substack.com/p/i-crossed-2000-in-revenue-from-games)) |
| WordGrid, 2014 | $0.99 | $181, no marketing ([source](https://www.gamedeveloper.com/business/my-ios-indie-game-numbers)) |
| Ellipsis, 2016 | $2.99+ | about 5,000 sales in month one, featured ([source](https://www.gamedeveloper.com/business/ellipsis-sales-numbers-for-a-premium-game-on-ios-in-2016)) |
| Prune, 2015 | $3.99 | 100,000 in month one, Editors' Choice: an extreme outlier |

These are games because few others publish. Tools: one developer's eight apps kept $1,464 in all of 2025 ([source](https://medium.com/@romankoch/my-2025-recap-as-an-indie-developer-6846593eaad6), seen in an extract); half of subscription apps
earn under about $72 a month after a year. Not found: published sales of a paid kids' app by one person. Never promise a figure. Give a range, its basis, and how sure.

## 9. The year
Work back 8 to 12 weeks from each date for a featuring nomination. January: new devices, gift cards spent, resolutions. Spring: Earth Day (22
April), Arbor Day, Easter. Early June: Apple's WWDC, a bad week for press. Summer: travel, children at home. August and September:
school, new iOS, new iPhones. October: Apple ran an Indie Games Week in 2026. Late November to December: the biggest buying season; App
Review slows, so submit early. Only use a date with an honest tie to the app.
