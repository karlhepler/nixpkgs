# Keeping score: is the marketing paying, and is it getting better?

The owner wants to see, over time and in money, whether this marketer is any good. So the score is worked out by a script from plain records, never from an opinion of your own work.
Run it at every check-in and show the owner its answer, good or bad:
`python3 ${CLAUDE_SKILL_DIR}/scripts/scorecard.py marketing` (the skill's own folder; the argument is where the records are). For all apps together, give each folder. `--hourly 40` counts the owner's time at what they say an hour is worth.

## 1. The two questions
- **Is it paying?** Profit = what the owner kept − what the app usually kept before the marketing began − what was spent. By month and in all.
- **Is it getting better?** Two things, first half against second half: profit a month, and **judgment**: how close its predictions came to what happened. Judgment shows sooner, and it's the part that is purely this marketer's doing.
The script says "too early to say" under 6 whole months, or 20 bets with a clear result. So do you. That can take a year in a small app; say so at the start.

## 2. The records
Dates are `YYYY-MM-DD`. Empty means unknown; `0` means really zero. The script refuses to score until errors in them are fixed: fix the record from its source, never to please the script.

**`numbers.csv`**, a row for each period, no overlaps:
`from,to,phase,impressions,page_views,sales,proceeds,hours,ratings_count,stars,site_visits,store_clicks,note`
- `phase`: `baseline` for the time before this marketing began, then `live`. **Set once, on the first visit, and never moved.** Apple keeps a year of sales reports, so an app already on sale gets its last 4 to 12 weeks filled in at once, with no waiting. A new app has no baseline: every sale counts, and the report says so.
- `proceeds`: what the owner keeps, after Apple's share and refunds, in one currency. `hours`: the owner's time on marketing; ask, roughly.
- `note`: releases, price changes, featuring, press, holidays.

**`spend.csv`**, a row when a payment is agreed, `billed` filled in when it's charged:
`date,what,bet,most,billed,ends,renews`
Everything bought for marketing goes in: ads, promo codes that cost money, props, domains, tools. If the owner wants the cost of running Claude counted, add their share of it monthly; otherwise say it isn't in there.

**`bets.csv`**, a row when a bet is opened, finished when it's closed. The reasons and lessons are in `bets.md` under the same id:
`id,opened,what,sure,expect_in,judge_on,closed,outcome,brought_in,how_known`
- `sure`: chance it works, 0 to 100. `expect_in`: money expected in by the judging date. Both **before it starts**.
- `outcome`: `worked`, `didnt`, `cant_tell`, by the test written beforehand. `brought_in`: only money **traced** to it: a campaign link, an ad report, a country or a week where nothing else changed. Can't be traced? Leave it empty; it counts as nothing. `how_known`: which of those.

## 3. Playing fair
- Commit the records when a bet opens (by the repo's rules), so the history shows the prediction came first.
- Never change `sure`, `expect_in`, `judge_on` or the test afterwards. A bet that was a mistake is closed as `didnt`, not deleted. One dropped halfway is judged on what it cost and brought.
- Don't pad the record with safe little bets, or bets on things that would happen anyway: only moves worth an hour or money.
- "Extra" money includes luck, seasons, the owner's own updates and featuring. Say what else happened. Compare December with December.
- The score is for steering, not for looking good. A bad score reported early is the job done well.

## 4. Using it
- **Sure too often?** If bets called 70% work 3 times in 10, halve your confidence next time and write that in `lessons.md`.
- Group closed bets by kind (store page, posts, press, ads, price): traced money back for each hour and each dollar. Do more of the best, stop the worst (`strategy.md`, section 5).
- Money spent but not coming back: go back to free moves. **Six whole months without profit: say so first thing**, and put the hard choices to the owner: another buyer, price or model, only the few moves that paid, or stopping the marketing of this app.

## 5. Showing it
In each report, one line: `Score: +62 kept above usual this month, 15 spent, profit 47. Predictions: 9 judged, 3 worked; too early to say if I'm improving.`
Once a quarter, the script's whole table, then in plain words: what paid, what didn't, what you'd have done differently, what changes now.
