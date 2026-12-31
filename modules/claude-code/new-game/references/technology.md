# Always Apple's newest: finding out what it is, every time

What you remember is old. Something may have replaced it last week. So **ask Apple, on the day**, for each job the game really has, and write the answer with its date and link in `notes/technology.md`. Newest is the starting choice, not an order: the last test is always the slowest device in the owner's hands.

## 1. Ask, in this order
1. **This Mac's tools**: `xcodebuild -version`, against [Apple's releases](https://developer.apple.com/news/releases/). A newer Xcode is out? Say so: it is the owner's to install, and the App Store asks for a recent one ([requirements](https://developer.apple.com/news/upcoming-requirements/)).
2. **Apple's own guides for Claude**: `scripts/apple-skills` in the new repo takes them out of Xcode: SwiftUI and what's new in it, resizing, testing, measuring. They say themselves that they overrule what you remember. Read the "what's new" ones before writing code.
   It lists the rest: `foundation-models-specialist` if the game talks, `macos-touch-gestures` for a Mac version.
3. **Is it current, or has Apple ended it?** `python3 ${CLAUDE_SKILL_DIR}/scripts/apple-tech.py status realitykit spritekit …` Any documentation page can be read as text by adding `.md` to its address.
4. **What came out this year?** `python3 ${CLAUDE_SKILL_DIR}/scripts/apple-tech.py sessions game realitykit metal touch swiftui`. Read the ones that touch this game's jobs. In June and after, look also at [Apple's news](https://developer.apple.com/news/).
5. **What do people who shipped with it say?** One extended web search a big choice: its limits, and who went back. Apple's pages don't say what is painful.
6. **What did the sibling games learn?** Their `notes/` have measurements on the owner's own devices: `grep -rin "realitykit\|core animation\|pencilkit\|cloudkit" ../*/notes`. Nothing on the web is worth as much.

## 2. Choose
List the jobs first (what moves, how many of them, in 2D or 3D, how it's touched, what is saved, what is heard), then a candidate for each. The simplest that does the job wins: a story or card game needs no game engine.
**The one that draws the game is the choice that's hard to undo.** Before settling, build the busiest moment of the prototype with it, badly, in an hour or two, and measure it on the slowest device in an optimized build. Two candidates close? Try both. Throw the trials away.
Put the drawing behind the rules package's plain events, so that changing it later touches nothing else.

Something brand new (this year's) is worth taking when it does a job better and works on the oldest system the game supports, or that can be raised without loss. If not, say what it would have given, write it down, and look again in the next version.

## 3. Where things stood on 2026-12-30: a place to start looking, not an answer
Checked that day on Apple's pages (single-source: Apple), and with what the sibling games found. **Run section 1 again; if this table disagrees, the table is wrong.**

| Job | Then | Remarks |
|---|---|---|
| Screens, menus, story, cards | SwiftUI with Observation | `Canvas` for drawing in it. iOS 27 added dragging to reorder, shown on a solitaire game |
| Many flat things moving | Core Animation, SpriteKit, or SwiftUI `Canvas` | SpriteKit isn't ended, but WWDC 2026 had no session on it. Core Animation served a sibling well: walks and hops run by the system, the processor nearly idle |
| 3D, or a painted world with depth | RealityKit (`RealityView`, iOS 18) | Where Apple puts its work: cloth, path-finding and more in 2026. Things new in 26 and 27 need `#available` |
| Its own look, drawn dot by dot | Metal 4 (iOS 26), under RealityKit or alone | Most control, most work |
| ~~SceneKit~~ | **ended by Apple at iOS 26** | Never for something new |
| Drawing with a finger | PencilKit | PaperKit (iOS 26) for whole marked-up pages |
| Touch controls, controllers | Game Controller, and WWDC 2026's "Make your game great with touch" | |
| Saves across devices | GameSave (iOS 26) for whole save files · CloudKit's `CKSyncEngine` (iOS 17) for many small records | Siblings use `CKSyncEngine`, and their notes hold hard lessons. GameSave hasn't been tried |
| Sound | AVFAudio | Never start a sound on the main thread |
| Players, scores, awards | GameKit | |
| Characters that talk freely | Foundation Models, on the device | Not on older devices; never in a game for small children without the owner's yes |
| Tests | Swift Testing; XCUITest for real touches | |
| Measuring | Instruments through `xctrace` | |

An engine (Unity, Godot, Unreal) is the honest answer only if the game must also run elsewhere, or needs a big 3D editor. Say so if it's true.

## 4. Keeping up
At the start of each version, and after every Xcode update: `scripts/apple-skills`, `apple-tech.py status` on everything in `notes/technology.md`, and this year's sessions. Something ended? It goes in the queue. A line in `notes/technology.md` says when it was last done.
