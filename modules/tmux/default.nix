{ config, pkgs, lib, theme, shellapps, user, ... }:

let
  homeDirectory = config.home.homeDirectory;

  # Import shared shellApp helper
  shellApp = import ../lib/shellApp.nix { inherit pkgs lib; moduleDir = ./.; };

  # Powerline separator character (U+E0B0) as separate derivations to avoid Nix escaping issues
  separatorsConf = pkgs.writeText "separators.conf" ''
    set -g @theme_left_separator ""
    set -g @theme_right_separator ""
  '';
  bellFormatConf = pkgs.writeText "bell-format.conf" ''
    # Inactive window format: red tab while the window has an unseen bell. tmux clears
    # window_bell_flag itself when the window is selected.
    set -g window-status-format "#{?window_bell_flag,#[bg=#f7768e fg=#292e42]#{@theme_left_separator}#[none],#[bg=#737aa2 fg=#292e42]#{@theme_left_separator}#[none]}#[fg=#ffffff] #I #{?window_bell_flag,#[bg=#db4b5e fg=#f7768e]#{@theme_left_separator}#[none],#[bg=#545c7e fg=#737aa2]#{@theme_left_separator}#[none]}#[fg=#ffffff] #{?window_zoomed_flag,#{@theme_plugin_zoomed_window_icon} ,#{@theme_plugin_inactive_window_icon} }#W #[bg=#292e42]#{?window_bell_flag,#[fg=#db4b5e]#{@theme_left_separator}#[none],#[fg=#545c7e]#{@theme_left_separator}#[none]}"

    # Active window format with dynamic icon variable
    set -g window-status-current-format "#[bg=#bb9af7,fg=#292e42]#{@theme_left_separator}#[none]#[fg=#ffffff] #I #[bg=#9d7cd8,fg=#bb9af7]#{@theme_left_separator}#[none]#[fg=#ffffff] #{?window_zoomed_flag,#{@theme_plugin_zoomed_window_icon} ,#{@theme_plugin_active_window_icon} }#W #{?pane_synchronized,✵,}#[bg=#292e42,fg=#9d7cd8]#{@theme_left_separator}#[none]#[none]"

  '';
  sessionIconConf = pkgs.writeText "session-icon.conf" ''
    # Override status-left to use session-specific icon
    # Replace hardcoded ⋅ with #{@session_icon}, fallback to ⋅ if not set
    set -g status-left "#[fg=#3b4261,bold]#{?client_prefix,#[bg=#e0af68],#[bg=#9ece6a]} #{?@session_icon,#{@session_icon},⋅} #S #[bg=#292e42]#{?client_prefix,#[fg=#e0af68],#[fg=#9ece6a]}#{@theme_left_separator}#[none]"
  '';

  # macOS's Local Network privacy exempts command-line tools launched from
  # Terminal, INCLUDING their child processes -- but only while the process
  # ancestry stays connected to Terminal. tmux's server detaches and gets
  # reparented to launchd once it's running (confirmed via `ps`: tmux's own
  # PPID is 1, not the terminal app), which breaks that exemption chain. From
  # that point on, tmux is just another unsigned Nix-built binary whose
  # identity changes on every rebuild -- the same disease as Alacritty's
  # (see modules/alacritty.nix), one layer deeper and easy to miss because it
  # only shows up when a terminal app is used *with* tmux, not without it.
  # Give it a stable, private code-signing identifier so it isn't a brand-new
  # unrecognized program on every version bump.
  tmux = pkgs.symlinkJoin {
    name = "tmux-${pkgs.tmux.version}-signed";
    inherit (pkgs.tmux) version;
    # pkgs.tmux is multi-output (has a separate "man" output); this wrapper
    # only produces one output, so outputsToInstall must be trimmed to match
    # or `home.packages` fails looking up the (now nonexistent) .man output.
    meta = pkgs.tmux.meta // { outputsToInstall = [ "out" ]; };
    paths = [ pkgs.tmux ];
    postBuild = ''
      rm $out/bin/tmux
      cp ${pkgs.tmux}/bin/tmux $out/bin/tmux
      chmod u+w $out/bin/tmux
      /usr/bin/codesign --force --sign - --identifier com.${user.username}.tmux $out/bin/tmux
    '';
  };
in {
  # ============================================================================
  # Tmux Configuration & Shell Applications
  # ============================================================================
  # Terminal multiplexer with plugins, theme integration, and bell-based alerts
  # ============================================================================

  _module.args.tmuxShellapps = let
    # Read shared arrays once
    emojisContent = builtins.readFile ./emojis.bash;
    simpsonsContent = builtins.readFile ./simpsons-words.bash;
  in {
    random-emoji = shellApp {
      name = "random-emoji";
      runtimeInputs = [ pkgs.tmux ];
      text = ''
        ${emojisContent}
        ${builtins.readFile ./random-emoji.bash}
      '';
      description = "Set random emoji icon for tmux windows (internal utility)";
      sourceFile = "random-emoji.bash";
    };

    random-session-name = shellApp {
      name = "random-session-name";
      runtimeInputs = [ pkgs.tmux ];
      text = ''
        ${simpsonsContent}
        ${builtins.readFile ./random-session-name.bash}
      '';
      description = "Generate Simpsons-themed random session names (internal utility)";
      sourceFile = "random-session-name.bash";
    };

    random-session-icon = shellApp {
      name = "random-session-icon";
      runtimeInputs = [ pkgs.tmux ];
      text = ''
        ${emojisContent}
        ${builtins.readFile ./random-session-icon.bash}
      '';
      description = "Set random emoji icon for tmux sessions (internal utility)";
      sourceFile = "random-session-icon.bash";
    };

    tmux-session-cycle = shellApp {
      name = "tmux-session-cycle";
      runtimeInputs = [ pkgs.tmux pkgs.coreutils ];
      text = builtins.readFile ./tmux-session-cycle.bash;
      description = "Switch tmux to the next or previous session by creation order, wrapping (bound to prefix+( and prefix+))";
      sourceFile = "tmux-session-cycle.bash";
    };

    tmux-restore = shellApp {
      name = "tmux-restore";
      runtimeInputs = [ pkgs.fzf pkgs.gawk ];
      text = builtins.readFile ./tmux-restore.bash;
      description = "Select a tmux-resurrect snapshot and set it as the active restore target (press Ctrl-g Ctrl-r in tmux to restore)";
      sourceFile = "tmux-restore.bash";
    };
  };

  # Link config files to home directory (using writeText to avoid Nix escaping issues with powerline chars)
  home.file.".config/tmux/separators.conf".source = separatorsConf;
  home.file.".config/tmux/bell-format.conf".source = bellFormatConf;
  home.file.".config/tmux/session-icon.conf".source = sessionIconConf;

  programs.tmux = {
    enable = true;
    package = tmux;
    keyMode = "vi";
    customPaneNavigationAndResize = false;
    mouse = true;
    shell = "${homeDirectory}/.nix-profile/bin/zsh";
    shortcut = "g";
    terminal = "tmux-256color";
    historyLimit = 50000;
    sensibleOnTop = true;
    plugins = with pkgs.tmuxPlugins; [
      {
        plugin = mkTmuxPlugin {
          pluginName = "tmux-tokyo-night";
          rtpFilePath = "tmux-tokyo-night.tmux";
          version = "1.10.0";
          src = pkgs.fetchFromGitHub {
            owner = "fabioluciano";
            repo = "tmux-tokyo-night";
            rev = "5ce373040f893c3a0d1cb93dc1e8b2a25c94d3da";
            hash = "sha256-9nDgiJptXIP+Hn9UY+QFMgoghw4HfTJ5TZq0f9KVOFg=";
          };
        };
        extraConfig = ''
          set -g @theme_variation '${theme.variant}'
          set -g @theme_plugins 'datetime'
          set -g @theme_plugin_datetime_format '%a %b %d %I:%M%p'
          set -g @theme_plugin_datetime_icon ' '

          # Source separator config (avoids Nix escaping issues)
          source-file ${homeDirectory}/.config/tmux/separators.conf

          # Bell-based attention alerting
          # When a bell rings in a non-active window, that window's tab turns red
          # The flag is automatically cleared when the window becomes active
          set -g monitor-bell on
          set -g bell-action other
          set -g visual-bell off
        '';
      }
      {
        plugin = better-mouse-mode;
        extraConfig = ''
          set -g @scroll-speed-num-lines-per-scroll 1
          set -g @scroll-without-changing-pane on
          set -g @scroll-down-exit-copy-mode on
          set -g @prevent-scroll-for-fullscreen-alternate-buffer on
        '';
      }
      {
        plugin = resurrect;
        extraConfig = ''
          # Restore pane contents
          set -g @resurrect-capture-pane-contents 'on'
          # Restore Neovim sessions
          set -g @resurrect-strategy-nvim 'session'
        '';
      }
      {
        plugin = continuum;
        extraConfig = ''
          # Disable automatic restore (use prefix+Ctrl-r to manually restore if needed)
          set -g @continuum-restore 'off'
          # Save interval in minutes (default: 15)
          set -g @continuum-save-interval '15'
        '';
      }
    ];
    extraConfig = ''
      # Pane navigation (hjkl)
      bind-key -N "Select pane to the left" h select-pane -L
      bind-key -N "Select pane below" j select-pane -D
      bind-key -N "Select pane above" k select-pane -U
      bind-key -N "Select pane to the right" l select-pane -R

      # Swap panes (vim-like behavior) - override default kill-pane
      unbind-key x
      bind-key -N "Swap pane with next" x swap-pane -D

      # Pane resizing (HJKL) - repeatable with -r flag
      # Note: L is intentionally omitted and remapped to session chooser below
      bind-key -r -N "Resize pane left by 5" H resize-pane -L 5
      bind-key -r -N "Resize pane down by 5" J resize-pane -D 5
      bind-key -r -N "Resize pane up by 5" K resize-pane -U 5

      # Performance optimizations
      set-option -sg escape-time 10
      set-option -g focus-events on
      set-option -g aggressive-resize on

      # Session switching on close
      # When a session is destroyed (Ctrl+D in all panes), switch to the most recently
      # active session instead of detaching and closing the terminal. This improves
      # workflow continuity when working across multiple sessions.
      set-option -g detach-on-destroy off

      # Random emoji for each new window
      set-hook -g after-new-window "run-shell '${shellapps.random-emoji}/bin/random-emoji'"

      # Kitty keyboard protocol passthrough (required for <C-CR> and other distinguishable
      # modifier+key combinations in nvim). Without these, tmux absorbs nvim's kkp probe
      # and never forwards it to the outer terminal (Alacritty), so nvim falls back to
      # legacy keyboard handling. The xterm* glob matches the TERM value that Alacritty
      # sets (xterm-256color, see modules/alacritty.nix). Kkp is negotiated per-app, so
      # only nvim opts in; Claude Code and other panes are unaffected.
      set -s extended-keys on
      set -as terminal-features 'xterm*:extkeys'
      set -as terminal-features 'tmux*:extkeys'

      # OSC 8 hyperlink passthrough (fixes markdown links rendering as dead blue text).
      # Claude Code assumes any tmux >= 3.4 forwards OSC 8 and emits the escape
      # unconditionally; without this feature tmux swallows it and only the blue SGR
      # coloring survives, so the URL is lost. Alacritty 0.16.1 handles OSC 8 via its
      # default hint (Ctrl+Shift+O to label, Shift+Click to open, URL previewed in the
      # footer bar on hover). The xterm* glob matches the TERM Alacritty sets
      # (xterm-256color, see modules/alacritty.nix); tmux* covers nested tmux.
      set -as terminal-features 'xterm*:hyperlinks'
      set -as terminal-features 'tmux*:hyperlinks'
      set -g status-interval 5
      set -g renumber-windows on

      # vim keys in copy mode (mode-keys itself comes from keyMode above)
      bind-key -T copy-mode-vi 'v' send -X begin-selection
      bind-key -T copy-mode-vi 'y' send -X copy-selection-and-cancel

      # Custom mouse bindings to prevent jumping to bottom after selection
      bind-key -T copy-mode-vi MouseDragEnd1Pane send -X copy-selection
      bind-key -T copy-mode-vi Escape send -X cancel
      bind-key N new-window -c "#{pane_current_path}"

      # Unbind 'b' (was previously remapped; now unused)
      unbind-key b

      # customize status bar ---------------------------------------------------
      set-option -g status-position top

      # Panes run zsh directly as an interactive, non-login shell (default-command);
      # without it tmux would start default-shell (set from `shell` above) as a
      # login shell, re-running .zprofile in every pane -------------------------
      set-option -g default-command ${homeDirectory}/.nix-profile/bin/zsh

      # fix colors -------------------------------------------------------------
      # The only terminal-overrides entry. (An older smcup@/rmcup@ line here was always
      # overwritten by this one, so alternate-screen behaviour is tmux's default.)
      set -g terminal-overrides ",*256col*:Tc"

      # ========================================================================
      # Override window-status-format with the bell-aware conditional.
      # The theme plugin sets these synchronously while the config loads, so a single
      # source-file after it is enough.
      # ========================================================================
      source-file ${homeDirectory}/.config/tmux/bell-format.conf

      # Per-session setup. `set-hook -g` (no -a) on the first entry resets the list, so
      # reloading the config (prefix+R) does not stack up copies of these hooks.
      set-hook -g after-new-session "run-shell '${shellapps.random-emoji}/bin/random-emoji'"
      set-hook -ga after-new-session "run-shell '${shellapps.random-session-name}/bin/random-session-name'"
      set-hook -ga after-new-session "run-shell '${shellapps.random-session-icon}/bin/random-session-icon'"

      # ========================================================================
      # Override status-left with session-specific icon
      # ========================================================================
      source-file ${homeDirectory}/.config/tmux/session-icon.conf

      # tmux 3.7+ only paints a prompt/message across the whole status line when
      # message-style has "fill"; the theme sets bg/fg only, so the rename prompts
      # (prefix+$, prefix+,) overlapped the status bar instead of covering it.
      set -g message-style "bg=#f7768e,fg=#1f2335,fill=#f7768e"

      # ========================================================================
      # Session chooser on prefix+L
      # We intentionally don't use L for resize-pane-right like the other resize bindings
      # ========================================================================
      #
      # choose-tree's default template wraps the picked name in single quotes
      # (switch-client -Zt '%%'), so a session name with an apostrophe ("Who's Out
      # Post") breaks the command. Double quotes + %%% (which escapes the characters
      # special inside double quotes) work for any name. Same fix for prefix+w.
      bind-key -N "Choose session" L choose-tree -s 'switch-client -Zt "%%%"'
      bind-key -N "Choose window" w choose-tree -Zw 'switch-client -Zt "%%%"'

      # ========================================================================
      # Split and session bindings (prefix table)
      # ========================================================================

      # Splits — open in current pane's working directory
      # -v creates top/bottom split; new pane appears below; -l sets new pane size
      # s: 75% top, 25% bottom → new bottom pane is 25%
      bind-key -N "Split vertically (25% bottom)" s split-window -v -c "#{pane_current_path}" -l "25%"
      # S: 50/50 top/bottom → new bottom pane is 50%
      bind-key -N "Split vertically (50/50)" S split-window -v -c "#{pane_current_path}" -l "50%"
      # -h creates left/right split; new pane appears to the right; -l sets new pane size
      # v: 60% left, 40% right → new right pane is 40%
      bind-key -N "Split horizontally (40% right)" v split-window -h -c "#{pane_current_path}" -l "40%"
      # V: 50/50 left/right → new right pane is 50%
      bind-key -N "Split horizontally (50/50)" V split-window -h -c "#{pane_current_path}" -l "50%"

      # Session management
      bind-key -N "Create new session" + new-session
      bind-key -N "Kill current session (with confirmation)" - confirm-before -p "CAUTION: This will kill all windows in session #S. Continue? (y/n)" kill-session

      # Session navigation (creation order, wrapping)
      bind-key -N "Next session (by creation order)" ) run-shell '${shellapps.tmux-session-cycle}/bin/tmux-session-cycle next'
      bind-key -N "Previous session (by creation order)" ( run-shell '${shellapps.tmux-session-cycle}/bin/tmux-session-cycle prev'
      bind-key -N "Next session (by creation order, held Ctrl)" C-) run-shell '${shellapps.tmux-session-cycle}/bin/tmux-session-cycle next'
      bind-key -N "Previous session (by creation order, held Ctrl)" C-( run-shell '${shellapps.tmux-session-cycle}/bin/tmux-session-cycle prev'
    '';
  };
}
