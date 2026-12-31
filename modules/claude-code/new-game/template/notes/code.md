# How it's put together

A touch → the app → `Move` → `Game.take` → the changed `Game`, and `Event`s through a function → the app shows, sounds and saves them.

The project file (`App/{{MODULE}}.xcodeproj/project.xcproj`) is Xcode 27's readable format. `App/{{MODULE}}` is a whole folder in it: a new file needs no change there.

## Traps

- In the project file, a plain setting beats its own `[config=Debug]` beside it, without a word. Write both, `[config=Debug]` and `[config=Release]`.
- `sed -i` differs between this Mac's two seds: edit files with the editing tool or a short script.
- `scripts/heavy` won't start while any simulator is open.
- Swift Testing's `#expect` can't hold a call that changes a value: call it first, then expect the result.
