---
name: new-game
description: Starts a new iOS, iPadOS or macOS game from a name and a link to the Claude conversation (or artifact) where it was prototyped - makes the repo, puts an app that opens on the owner's real device first of all, pushes to GitHub, reads the whole prototype and its conversation, picks Apple's newest suitable technology, and writes the plan from first playable moment to App Store. Also carries a game on along that road. Use whenever the owner says "I want to make a game", "new game", "turn this prototype into an app", or gives a prototype link to build for real; and in a game's repo when they ask "what's left?", "what's next before the store?", or need the website, App Store Connect, analytics or release steps for a new game.
argument-hint: "[game name] [link to the prototype's Claude conversation]"
---

# A new game

The owner says a name and gives a link. You do the rest, asking only what can't be found out.

**The aim is a game that's quick to change and good to play, not a copy of the prototype.** The prototype shows how things worked and what the owner liked. The new one is built from first principles, one small finished piece at a time.

In a repo that already has `notes/road.md`: go to **Carrying on**. An older game without one: use its own notes, and offer to add the road.

## The order

### 1. An app on the device. Before anything else
The owner's rule for every game: it's installed on what it's being built for, as the absolute first thing, even if it's a black screen. It proves signing, the device and the tools while there's nothing else to blame, and they have their game in their hand from the first hour. No research, no reading, no plan before it.
1. Ask round one of [decisions.md](references/decisions.md): which device, which way up, a Mac version, and a name if there's none. One AskUserQuestion, and only for what they haven't said.
2. `python3 ${CLAUDE_SKILL_DIR}/scripts/new-repo.py "Name" --devices iphone,ipad,mac --orientation portrait|landscape|any` makes the repo in the owner's games folder. `--help` for the rest.
   (No `~/.config/new-game/settings.json`? It's written by `overconfig.nix` in `~/.config/nixpkgs`, then `hms`. Never guess a team or a device.)
3. In the new repo: `scripts/install`. Not reachable? The device must be unlocked, and plugged in or on the same Wi-Fi (`xcrun devicectl list devices`). An iPad shared with another game's session: ask that session before *opening* anything on it; installing is fine.
4. Tell them it's there and ask them to open it and tap. Go on with step 2 meanwhile; come back to it if it fails.

### 2. On GitHub
Commit, then `gh repo create OWNER/FOLDER --private --source . --push` (`github` in the settings). **Private, always**: it will hold the owner's words and ids. The request to make a game is the yes for this. Tick the road's first section, and work in the new repo from here.

### 3. Read the prototype
[prototype.md](references/prototype.md): every message the owner wrote, the artifacts and files, and play it. Into `reference/`, and what it teaches into `notes/`. Commit.

### 4. What it's built with
[technology.md](references/technology.md): ask Apple's own pages what is newest today, for this game's jobs, and choose. `scripts/apple-skills` in the new repo. Never from memory.

### 5. What people search for
Use the skill `marketing` for a first look: what people type into Google (Keyword Planner) and the App Store for games like this, and what's already there. **Now, not at launch**: a popular search can change the name, the subtitle, or the game. Keep it in `marketing/search-terms.md` with the date.
Show the owner anything big enough to change the game; it's their call. Check the working name the same way: App Store, web, trademarks, domains.

### 6. Decide, and write the plan
1. Round two of [decisions.md](references/decisions.md), only what is still open.
2. Fill `CLAUDE.md`'s first lines and `notes/`: `game.md` (one page), `decisions.md`, `technology.md`, `ideas-and-queue.md`. The queue starts with **the one fun thing, plain, on the device**, then one mechanic at a time, each with a "done means" the owner can see. Detail for the next three or four; one line each for later ones.
3. `notes/road.md`: strike what isn't for this game, with why. Add what this one needs that no other did.
4. Shape the fast loop around what they changed most in the prototype (words, numbers, feel).
5. Add the game to `siblings` in `overconfig.nix` when it has something to teach the next one.
6. Commit, push, and tell the owner: what the game is as you understood it, the first piece, what you chose for them, and what only they can do now. Short. Then build the first piece, unless they want to change the plan.

## Carrying on
Read `CLAUDE.md`, `notes/road.md`, `notes/ideas-and-queue.md`. "What's left?" is answered from the road, checked against what's really there (a ticked box can be wrong). Say the next step or two, and which wait for the owner. Then do the next one.

| For | Read |
|---|---|
| the website, Analytics, Search Console, clicks to the store | [website.md](references/website.md) |
| App Store Connect, keys, TestFlight, release | [store.md](references/store.md) |
| name, subtitle, keywords, price, ads, launch | the skill `marketing` |
| keeping up with Apple | [technology.md](references/technology.md), section 4 |

## Always
- **Ask before** anything is bought, published, submitted, or changed at Apple, Google or Cloudflare. The owner does sign-ins, passwords, payments and agreements.
- **The siblings know.** Before working out how to do something, search the other games' notes and skills. Read only: other sessions may be working in them.
- One heavy job at a time (`scripts/heavy`). Never leave a simulator open.
- **When a game teaches something every game needs, put it in this skill's source**, `~/.config/nixpkgs/modules/claude-code/new-game/`, then `git add`, `hms`, commit, push. That repo is public: no ids, keys, addresses or private words; those go in `overconfig.nix`.
