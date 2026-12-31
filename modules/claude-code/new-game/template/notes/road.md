# The road to the App Store

`[ ]` to do, `[x]` done (the date, and what came of it), `[-]` not for this game (why). **Owner**: only they can do it. The rest is Claude's, with the owner's yes
before anything is published, bought, sent or changed at Apple. How each is done: the global skill `new-game`, whose files are named here in brackets.
Not strictly in order: work the next one that's open. Asked "what's left?", answer from this list, never from memory.

## 1. On the device, before anything else
- [ ] An app that opens, on everything it's for: `scripts/install`
- [ ] **Owner** has opened it and tapped
- [ ] On GitHub, private

## 2. What it is [prototype, decisions, technology]
- [ ] The prototype, its files and the owner's messages saved in `reference/`
- [ ] Decisions written down; `game.md` agreed with the owner
- [ ] `technology.md`: each job, checked against Apple's pages today; `scripts/apple-skills` run
- [ ] What people search for, on Google and in the App Store, *before* the name and the first mechanics are settled (skill `marketing`): `marketing/search-terms.md`
- [ ] The name: free in the App Store, the web, trademarks and domains. **Owner** picks
- [ ] The app's record in App Store Connect, which holds the name [store]
- [ ] **Owner** buys the domain [website]

## 3. A fast loop
- [ ] The rules play without a screen, and a test plays them at random
- [ ] Any moment of the game opens directly (Debug only)
- [ ] What changes most often (words, numbers, levels) changes without a rebuild, if that's worth having here

## 4. The game
- [ ] The first playable moment, on the device, liked by the owner
- [ ] The mechanics, one by one (`ideas-and-queue.md`)
- [ ] Saving: nothing is lost by closing it, by a crash, or by the next version (a format number in every save)
- [ ] The same save on their other devices (iCloud), if wanted
- [ ] The first minute, for someone who has never seen it, without a grown-up explaining
- [ ] Sound, a mute that's remembered, and the source and license of every sound, font and picture
- [ ] An icon
- [ ] Everyone can play: text sizes, color blindness, less motion, VoiceOver where it can work
- [ ] Every screen it can meet: the smallest and largest phone, iPhone Duo, an iPad window of any size
- [ ] Smooth, cool and within memory on the slowest device, measured in an optimized build

## 5. The website [website]
- [ ] Home (it sells the game), support, privacy; hello@ forwarding to the owner
- [ ] Counting visits, asked first where it must be; `app_store_click` in Google Analytics
- [ ] Search Console: the site proven, its sitemap sent, its pages read
- [ ] Titles, descriptions and headings from `marketing/search-terms.md`; the sharing picture
- [ ] Looked at on a phone, in the newest iPhone Safari

## 6. The store page [store]
- [ ] Price, and how it's paid for (skill `marketing`)
- [ ] Name, subtitle, keywords, description, promotional text: `AppStore/listing.md`, counted
- [ ] Screenshots with the game's own buttons showing, and a video, at the sizes Apple asks for that day
- [ ] Privacy answers, the same as the app's manifest and the privacy page
- [ ] Age rating; the Kids category or not (for good, once chosen)
- [ ] Countries, notes for the reviewer
- [ ] Apple asked to feature it, weeks ahead (skill `marketing`)

## 7. TestFlight [store]
- [ ] The release skill and upload script, copied from a sibling and adapted
- [ ] A new iCloud field is in the production database before the build that writes it
- [ ] The oldest iOS it runs on, a Release build, opened eight times: all eight live
- [ ] The first build, to the owner, then the family

## 8. On sale [store]
- [ ] **Owner** says go: 1.0.0 sent to Apple; the date, a pre-order or not
- [ ] The App Store's number in the website: its buttons with a campaign label, Safari's banner
- [ ] The store page seen live, the button tapped once, and the click seen in Analytics
- [ ] The launch plan (skill `marketing`), and a check-in each week
- [ ] The version, build, commit and date in `notes/release.md`, and a git tag
