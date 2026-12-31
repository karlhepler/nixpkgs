# App Store Connect, TestFlight, and the first release

The words, pictures, price and launch belong to the skill `marketing` (`store-page.md`, `pricing.md`). The steps of a release belong to the game's own `.claude/skills/app-release`: **copy the newest sibling's and adapt it** when TestFlight is near, not before.
Here: what is once for good, what is every game, and in what order.

## Once per developer account: done already, look only if something complains
Developer membership · Paid Apps agreement, tax and bank · Small Business Program (15%) · the marketing key that reads sales, which covers every app.

**An API key for each game? No.** A key belongs to the account, never to one game. And uploading needs none: `xcodebuild` uploads signed in as Xcode is, and a sibling has done it that way. If Apple says the sign-in has run out, the owner signs in again in Xcode, Settings, Accounts.

## Every game, in order

| When | What | Who |
|---|---|---|
| Day one | The app's id is made by itself when Xcode signs it. A general one serves until the game needs something of its own, like iCloud | Claude |
| Name chosen | **The app's record**: Apps, **+**, New App: platforms, name (30 letters), language, bundle id, SKU (the folder's name). The only real test of whether a name is free, and how it's held. Apple may take back a name with no build for a long time; developers disagree on how long, so upload one when there's something to show | **Owner**, or Claude in their browser with a yes |
| Saving built | iCloud container, if the game uses iCloud | Claude in the project |
| Before the first TestFlight | **CloudKit's schema deployed to production.** Test builds make new fields by themselves in the development database; production refuses them silently. Again for every new field, *before* the upload | **Owner**, in CloudKit Console |
| | Categories, privacy answers, age rating | Claude writes the answers down first, the owner looks |
| First TestFlight | Internal testers (people on the owner's team) get it with no review; a group from outside needs a short one | Claude uploads with a yes |
| 3 weeks to 3 months before | Ask Apple to feature it | skill `marketing` |
| Before review | Screenshots, description, keywords, price, countries, support and privacy addresses, notes for the reviewer | Claude prepares; the owner enters or says yes |
| The last click | Submit. For 1.0.0 choose release by hand, so the launch is the owner's to time | **Owner** |

## What has gone wrong before: check each one
- **It crashed at every start on the oldest iOS**, when every device here had the newest. A Release build in a simulator of the oldest system, opened eight times: all eight live (a sibling's `old-ios.sh`).
- **Screenshots without the game's buttons were turned down** (guideline 2.3.3). Every one shows the game in play.
- **A missing launch screen** stops the upload (ITMS-90870). The starter has one: leave it.
- **A field missing from the production database** loses players' work and shows no error.
- A privacy answer, the app's `PrivacyInfo.xcprivacy` and the website's policy that disagree. A check script should compare them.
- Test tools left in the store's build: `#if DEBUG`, and look inside the archive.
- A build made from work that wasn't committed: upload only from a clean, pushed `main`, then tag it.
- Name, subtitle and keywords each hold different words: Apple joins them, so a repeated one is wasted. Counted by a script (`listing.py`).

## Apple's rules change
Before the first submission read today's pages, not this one: [review guidelines](https://developer.apple.com/app-store/review/guidelines/), [upcoming requirements](https://developer.apple.com/news/upcoming-requirements/),
[screenshot sizes](https://developer.apple.com/help/app-store-connect/reference/screenshot-specifications/), [age ratings](https://developer.apple.com/help/app-store-connect/reference/age-ratings/).
