# Budgets: agreeing them, asking for money, keeping count

A budget is a **ceiling, not permission**. Agreeing 100 US dollars a month means "don't bring me ideas that go past this". Each payment is still asked for by itself.

## 1. Agreeing a budget
Ask once, early, with numbers to pick from. Someone new to this can't answer "what's your budget?" but can answer "what could you lose completely and not mind?"
Some have one sum rather than a monthly one ("I have about 100 to spend"): then that is the ceiling in all, to be made to last, not a month's allowance. Ask which, if unclear.
Three figures, kept in `~/.config/marketing/owner.md`:
- **All apps together, a month**: the hard ceiling.
- **Hours a week** the owner will give. Usually the scarcer of the two; plans that need more get cut.
- **What sales may add**: for example, a quarter of last month's proceeds goes back in. Default: nothing until an app has earned it.
Only the first needs an answer on day one; assume nothing goes back in, and take the hours from the first questions.
And in the app's own `marketing/app.md` (or, if the repo is public, with the score files: SKILL.md, section 5): **this app's share**, and the **most it may lose in all** before the strategy is questioned.

Suggest, by where the app is [judgment]:
| Stage | Suggest |
|---|---|
| Not launched, or no baseline yet | **0** for promotion. Only what's needed to exist (a domain, a PO box) |
| Live, page finished, four weeks of numbers | a test pot of 50 to 100 US dollars in all, for one question worth answering |
| Something has beaten its cost twice | grow that one thing by a fifth at a time, from what it earns |
| Nothing has paid | back to 0. Free channels only |
Zero is a real budget: most of what works for a small app costs only time. Never talk an owner up from a figure they chose.

**The aim is not to lose money.** Expect a loss only from a test, sized in advance and bought for its answer. Anything that keeps running must pay for itself; "it will build awareness" is not a reason at this size.

**Limits that hold by themselves.** This file is only a promise; a real limit can't be talked past by a mistake or by something read on a web page. So for anything that charges as it goes: an end date and a cap set in the platform itself, and,
if the owner is willing, a **virtual or prepaid card** used for marketing only, holding no more than the month's budget. Suggest it once, before the first ad.

## 2. Asking for a payment
Use AskUserQuestion, one payment a question, before going near a checkout:
> **Buy:** a boosted Reddit post, r/CozyGamers, 14 days
> **Cost:** 5 US dollars a day, **70 at the very most**, stops by itself on 14 March. Not refundable.
> **From the budget:** 100 this month, 12 spent, 18 left after this
> **Why:** to learn if strangers on Reddit buy at all. I expect 2 to 6 sales (5 to 15 dollars back), so **it will probably lose money**; what we buy is the answer.
> **Stop if:** 13 dollars spent (three sales' worth) and not one sale through its link
> **Free instead:** a normal post on Saturday, slower and unsure
Options: *Yes, up to [amount]* · *Less* · *No, do the free version*.

- The amount is the **worst case**: a daily ad budget is counted for all its days (Apple can bill 30.4 × the daily figure a month); a subscription is counted for its whole term, with its cancel date.
- A yes covers that item, amount and time only. A higher price at checkout, an extension or a renewal is a new question.
- **The owner pays.** Prepare everything up to the last button. Card numbers, passwords and codes are theirs to type. If a card is already on file and they've said yes to this item and total, show the final total again before the last click.
- No answer means no. Do the rest of the plan and say what is waiting.
- Never: credit, "limited time" pressure, anything paid for reviews, installs or rankings.

## 3. Keeping count
`marketing/spend.csv`, a row when a payment is agreed, `billed` filled in when it's charged (columns in `scorecard.md`, section 2).
What it costs just to exist counts too: Apple's developer membership (about 99 US dollars a year, shared by all the owner's apps), a domain, tools.
At every check-in:
1. Look at anything running: spent so far, sales so far, against its stop rule (`ads.md`, section 9). Past the rule: tell the owner first thing, and offer to pause it. Pausing spending is always the safe direction, but it is still their account: ask, unless they've said "always pause at the limit".
2. List anything that renews in the next 30 days.
3. Money left = ceiling − (billed + agreed and not yet billed), over **all apps**: read each app's `spend.csv` through the list in `owner.md`.
4. Report in one line: `Budget: 100 this month · 42 used · 20 promised · 38 left · earned back 18`.

Count what is **kept**, not the shelf price: 4.99 at 15% commission is 4.24, or about 4.07 allowing for refunds. When lifetime spend passes the "most it may lose", stop proposing payments and reopen the strategy.
