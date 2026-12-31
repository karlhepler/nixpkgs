# The decisions, and what each one leads to

Ask little, and never what the chat already answers. Two rounds at most, with AskUserQuestion, a suggested answer first, the "why" in plain words. Everything else: choose, and write it in `notes/decisions.md` under "Claude's choices, for the owner to overrule".

## Round one: before the repo exists (it takes a minute, and nothing can be installed without it)
Only what they haven't said already:
1. **Which device?** iPhone only · iPad only · iPad first, iPhone too · iPhone first, iPad too.
2. **Which way up?** Upright · Sideways · Both.
3. **A Mac version too?** No · Yes.
4. **A name**, if none was given: a working one will do. It can change until the first upload.

| Answer | What follows |
|---|---|
| iPhone only | Runs on an iPad only in a small window. One screen shape to design for, but still from the smallest iPhone to iPhone Duo, which unfolds. Screenshots for one device |
| iPad only | Bigger touch targets and more room; nobody can buy it on a phone, and most people look on a phone |
| Both | One layout can't serve both: decide which leads, and judge every screen on that one first. Twice the screenshots |
| Upright | One hand, short sessions; the store's pictures are tall, three to a phone screen |
| Sideways | Two hands, more world to see; on an iPhone the store shows about one picture at a time |
| Both ways | Every screen is laid out twice, and tested twice. Say what it costs |
| Mac too | A pointer, a keyboard, any window size, menus, a second set of screenshots, a second review each release. Sold with the iPhone and iPad version as one purchase. Cheap to add from the first day, dear later |

**An iPad window can be any size now**, and since the iOS 27 tools an app can't opt out (`UIRequiresFullScreen` is ignored: [TN3192](https://developer.apple.com/documentation/technotes/tn3192-migrating-your-app-from-the-deprecated-uirequiresfullscreen-key)). "Sideways only" is a wish the system mostly grants, not a promise:
give each window a smallest size, and lay out by the space there is, never by the device's name. Apple's own guide: `app-resizability` (`scripts/apple-skills`).

**Oldest system**: iOS 18 and macOS 15 unless the chosen technology needs newer. It reaches old hand-me-downs, and it costs: newer Apple features go behind `#available`, and every release is opened on the oldest one. If the game's heart needs something newer
(`technology.md`), raise it now, while there are no players to lose, and tell the owner whom it leaves out.

## Round two: once the prototype has been read
Ask only those that are open and change what's built:
1. **Who plays?** Most of all: **children under 13, or a game a small child would enjoy?** That one answer changes the most:
   - The Kids category means no links out, no purchases and no third-party analytics except behind a parental gate, and it holds for every later version. One age band: 5 and under, 6 to 8, or 9 to 11 ([Apple](https://developer.apple.com/app-store/kids-apps/)).
   - Children's privacy law (COPPA, GDPR-K) reaches the *website* too, where a cookie can count as personal information (skill `marketing`, its website file, section 8).
   - Non-readers: everything said aloud. Nothing a small child could copy and be hurt by.
2. **How is it paid for?** Once · free with one unlock · with ads · subscription. The skill `marketing` has the reasoning; what matters for building is that anything but "once" needs StoreKit, restoring purchases, and a design with a wall in it, from the start.
3. **Does it follow them to their other devices?** (iCloud.) Wanted later is a reason to shape saves for it now: one record a thing, a format number in each, nothing deleted on a signal that isn't a deletion.
4. **What must it never do?** Ads, tracking, accounts, AI inside the app, scares.

## What follows without asking
- **Nothing collected.** No analytics in the game: the privacy label is then "Data Not Collected", which sells, and there's no consent screen. Visits are counted on the website only.
- No accounts, no server, no third-party code. Each one adds a privacy answer, a cost and something to break.
- The repo is private. The bundle id is the owner's prefix and the module's name.
- Sold in the same countries as the sibling games: their `notes/` say which were left out, and why.
- Not on Apple Vision Pro, and not the iPad version on Macs, until someone has tried them.
