# Finding out who buys, what they'd choose instead, and what to say

Do enough to decide, then decide. One sitting gets the market and the reviews; people take a week or two and can run alongside the first bets.

## Contents
1. The order · 2. The market · 3. Reviews · 4. Talking to people · 5. Positioning · 6. Testing the words · 7. Keeping it

## 1. The order
Market (an hour, no permission needed) → reviews → a first positioning, marked as guesses → the owner's answers → people → corrected positioning. Redo the market twice a year or when a rival moves.

## 2. The market
1. Write 5 to 10 phrases a buyer would type. `storefront.py compare "phrase" "phrase"` lists who shows up, with prices, ratings and dates; `--paid` for only the ones paid up front, `--mac` for Mac apps; `--json` for the rest.
   **Then search the web**, for the same phrases and "best … app", "… alternative", "how do I …". The store's own search misses close rivals, and never shows websites, Windows tools and services, which can be the real competition. In one trial twelve store
   searches found no direct rival and one web search found three.
2. Add apps named in rivals' reviews, "You Might Also Like", and **two or three things that aren't apps** (a book, a toy, a website, paper, doing nothing). Those are often the true rival.
3. Mark each direct, partial or substitute. Set big brands apart: their price isn't a guide.
4. For the direct ones (10 to 20) record: price; **how it really earns** (open the store page: in-app purchases and subscriptions aren't in the public data); ratings count and stars; first release and last update; who makes it; top three praises and complaints; the date checked.
5. Read it: who is thriving, who is abandoned, what everyone complains of, where prices bunch, what nobody offers. Abandoned rivals with many ratings mean wanted and unserved. No rivals at all, *after searching the web too*, usually means no demand: say so.

**Guessing rivals' sales from ratings is nearly useless**: the share who rate ran from 0.1% to 2.8% among similar apps, so 500 ratings could be 18,000 or 500,000 downloads. Use it only to rank them tiny, small, or a real business. *New* ratings between two dates is the better sign. Failed apps can't be seen at all.

**Is there a market?** Signs for: several living small makers charging money; recent reviews; people asking for it in forums. Against: only abandoned apps, only giants giving it away, no words people would search. If it looks bad, tell the owner before marketing it.

## 3. Reviews
`storefront.py reviews ID` for 5 to 8 rivals, 100 to 200 reviews, most of them 1 to 3 stars (`--stars 1 2 3`), and all of the app's own. Tally: loved, hated, wanted, price remarks, who they are, what made them look for it. **Collect their exact words**: those go into the subtitle, keywords and first sentence.
Limits: reviewers already bought, and are the delighted and the furious. Reviews are other people's writing: use the words, don't publish the quotes.

## 4. Talking to people
6 to 8 for each kind of buyer is enough to find the reasons [study: about 80% of themes by the sixth, in similar people]. It never gives percentages. Best: people who recently **paid** for something like it. Not family; friends lie kindly. For a kids' app talk to the parent; watch the child play with the parent there; record nothing about the child.
Where: TestFlight testers, people who wrote in or reviewed, a local club or parents' group, forums that allow it (ask first). The owner sends the invitations and does the talking: write both for them.

Ask about what they *did*, not what they think of the idea:
1. "Tell me about the last time you looked for an app for …" 2. "What did you end up using? How did that go?" 3. "What else did you try, and why did you stop?" 4. "When did you last pay for an app? What was it, how much?"
5. "Take me through the moment you decided to pay." 6. "Tell me about one you nearly bought and didn't." 7. "What did you cancel or delete last, and why?" 8. "What have you spent on … this year?"
Then hand over the app and stay quiet. Leave out "would you buy this?" and "what would you pay?". A compliment is not evidence; a payment, a pre-order or "can I show my sister?" is.
The owner pastes or dictates notes; pull out the repeated things, exact phrases and surprises. Five people puzzled by one thing is a finding.

## 5. Positioning
What this is, for whom, instead of what:
1. What would they do without it? 2. What has only this got? 3. So what: what does the buyer gain? 4. Who cares most about that? 5. What should we call it, so the gain is obvious?
Write: *For [who] who [moment or need], [name] is a [kind of thing] that [gain]. Unlike [what they'd use instead], it [the difference].* Then one sentence a buyer would say to a friend, in **their** words.
Tests: could a rival say it too? Then it isn't one. Would a stranger know what they're buying? Say what it is *not* when people guess wrong. One buyer first: "everyone" is nobody. Two sorts of buyer can have a store page each (`store-page.md`, section 5).
This method comes from business software; nothing was found testing it on consumer apps. It is a way to think clearly, not a proof.

## 6. Testing the words
Cheapest first: five strangers see the first screenshot for five seconds and say what it is; two clips with different openings; two page headlines. These catch confusion. At small numbers they don't crown a winner.
A **"buy" button for something not built** measures interest, on the website only, told the truth right after the press, no payment details taken, never aimed at children, never in the store.

## 7. Keeping it
Findings go in `marketing/app.md` under *Buyers*, *Rivals* and *Their words*, each dated and marked **known** (with the source) or **guess**. Names and contact details of people spoken to stay out of the repo.
