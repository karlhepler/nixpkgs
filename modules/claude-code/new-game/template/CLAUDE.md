# {{NAME}}

(One or two sentences: what it is, who plays it, what it feels like.)

For {{DEVICES}}, {{ORIENTATION}}. Rebuilt from a prototype (`reference/`), which shows how a mechanic worked and what the owner liked. **It is
not a port**: never copy its code or build on it.

## How we work

- **One piece at a time, mechanics before polish.** The next one is in `notes/ideas-and-queue.md`, with what "done" means. Do it, install it,
  show it, stop. No extra features, words or taps. If looks are being tuned before the mechanic works, say so.
- **Go to the source.** The owner's own words are in `reference/owners-messages.md`. Read the ones about a thing before building it. The later
  one wins.
- **Speed of changing it is a feature.** Words, numbers and levels change without a rebuild where that's worth having; any moment of the game can be opened directly.
  If something makes the loop slower, fix that first.
- **The owner always has the latest**: `scripts/install` after each finished piece.
- **Look at a picture of every visual change** before showing it.
- **Always be learning.** Each decision (dated, in the owner's words), trap and failed try goes in the `notes/` file it belongs to as it
  happens, unasked, and is committed with the work.
- **Apple's newest, checked and not remembered**: `notes/technology.md`, and Apple's own guides (`scripts/apple-skills`, again after each Xcode update).

## The loop

| To | Run |
|---|---|
| put it on the owner's devices | `scripts/install` |
| check everything before a push | `scripts/check` |
| test the rules alone, in seconds | `swift test --package-path Packages/GameCore` |

**One heavy job at a time on this Mac**, shared with the owner's other games: any long build, test or simulator goes through `scripts/heavy COMMAND`
(the two scripts do so themselves). One simulator at a time, shut down when done. If the owner says the Mac is slow, end the job.
The test devices are shared too: before a test on one, ask the other games' sessions (`ListAgents`, `SendMessage`), and say when done.

## Rules for the code

- **Rules, content and drawing never mix.** Rules in `Packages/GameCore` (no screen, all tested), content as data, and the app only shows things and passes touches on.
- Typed values in, results out through a plain function, never a throw. Clock and chance are handed in, so any moment can be made again.
- Every rule gets a test. A new subject gets its own files and target; no file that every change has to touch.
- A view's `body` under about 100 lines, a function under 80, a file under 800. After each piece, tidy what it touched.
- Debug-only code, and whatever uses it, inside `#if DEBUG`.
- Swift 6, SwiftUI, Observation, Swift Testing. iOS {{IOS}} (macOS {{MACOS}}) and up. No third-party code without the owner's yes.
- Plain names, whole words.

## Where things are

| Where | What |
|---|---|
| `notes/road.md` | everything between here and the App Store, and what's done |
| `notes/ideas-and-queue.md` | what's next, and what's open |
| `notes/game.md` | what the game is |
| `notes/decisions.md` | what was decided, when, by whom |
| `notes/technology.md` | what it's built with, and why |
| `notes/code.md` | how it's put together, and the traps |
| `reference/` | the prototype and the owner's words. For reading only |
| `App/`, `Packages/GameCore` | the app; the game with no screen |

This file is read in every session: only standing rules and where things are. Everything else goes in `notes/`, one file a subject.

## Git

Private, `{{GITHUB}}/{{FOLDER}}`. Straight to `main`, as often as needed; `scripts/check` before every push.
Versions are semantic, three numbers: 0.y.z until the store, 1.0.0 the first one in it. The build number goes up one with every upload.

## Sibling games

{{SIBLINGS}}. Not sure how to sign, save, release, or build a website? Read their `notes/` and `.claude/skills/` first; copy and adapt.
What's left before the store: the skill `new-game`. Names, search words, prices, buyers: the skill `marketing`.
