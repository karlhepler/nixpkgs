{ config, pkgs, lib, ... }:

let
  # ==========================================================================
  # Managed Claude Code user settings
  # ==========================================================================
  # Source of truth for the ~/.claude/settings.json keys this repo owns. Keys not
  # listed here are left untouched — see the claudeCodeSettings activation below.
  managedSettings = {
    # Opus while planning, Sonnet for execution. Re-asserted on every `hms`, so a
    # model picked with /model lasts only until the next `hms`; change the default here.
    model = "opusplan";

    # settings.json accepts low|medium|high|xhigh ("max"/"ultracode" are session-only).
    effortLevel = "xhigh";

    # Alt-screen renderer with virtualized scrollback: mouse-wheel scrolling,
    # scroll acceleration, page jumps, jump-to-bottom. Pinned explicitly so the
    # fullscreen upsell counter can't decide this for us.
    tui = "fullscreen";
  };

  # writeText rather than runCommand+echo: echo '${builtins.toJSON ...}' breaks on
  # any single quote in a value.
  managedSettingsJson =
    pkgs.writeText "claude-code-settings.json" (builtins.toJSON managedSettings);
in {
  # claudeCodeSettings
  # Purpose: Assert this repo's owned keys in ~/.claude/settings.json
  # Why: Claude Code (/tui, /config, /plugin) and Maze tooling both write that file,
  #      so it must stay a real writable file — merge our keys in, never replace it
  # When: After writeBoundary
  # Dependencies: pkgs.jq
  home.activation.claudeCodeSettings = lib.hm.dag.entryAfter [ "writeBoundary" ] ''
    # The redirects below would capture `run`'s dry-run message, so the whole step is
    # skipped in a dry run rather than wrapped in `run`.
    if [[ ! -v DRY_RUN ]]; then
      mkdir -p ~/.claude
      [[ -f ~/.claude/settings.json ]] || echo '{}' > ~/.claude/settings.json

      # Recursive merge; managed keys win, everything else is preserved
      ${pkgs.jq}/bin/jq -s '.[0] * .[1]' \
        ~/.claude/settings.json ${managedSettingsJson} > ~/.claude/settings.json.tmp

      mv ~/.claude/settings.json.tmp ~/.claude/settings.json
      chmod 644 ~/.claude/settings.json
    fi
  '';

  # ==========================================================================
  # Managed Claude Code user memory + skills
  # ==========================================================================
  # Plain home.file symlinks, not activation-copies — unlike settings.json, nothing
  # writes to these paths at runtime. Verified: Claude Code's old "#"-shortcut memory
  # append was removed upstream (replaced by auto-memory under
  # ~/.claude/projects/<project>/memory/, which is a different path entirely); the one
  # remaining writer, `/import --scope user`, resolves the symlink and fails loudly
  # (EROFS/EACCES) rather than silently replacing it. ~/.claude/skills/ has no writer
  # at all today. A read-only store symlink is therefore safe for both.
  home.file.".claude/CLAUDE.md".source = ./claude-memory.md;
  home.file.".claude/skills/decision-protocol/SKILL.md".source = ./decision-protocol-skill.md;
  home.file.".claude/skills/git-sync/SKILL.md".source = ./git-sync-skill.md;
  # marketing is a whole folder (SKILL.md, references/, scripts/), linked as one directory.
  # What it learns is never written here: per app in that app's repo (marketing/), across
  # apps in ~/.config/marketing/, neither managed by Nix.
  home.file.".claude/skills/marketing".source = ./marketing;
  # new-game is a whole folder too, with the starter repo it copies (template/). What is private to
  # the owner (team, device ids) is ~/.config/new-game/settings.json, written by overconfig.nix.
  home.file.".claude/skills/new-game".source = ./new-game;
}
