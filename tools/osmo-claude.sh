#!/bin/bash
# osmo-claude.sh - Claude Code in a bench GTK window (osmo-gtk-run: a VTE terminal, claude is
# interactive end to end). Claude Code is not shipped: the first click installs it with the
# supplement (osmo-addition --claude, as root through pkexec), then opens it in the same window.
# The menu entry claude.desktop runs it as « osmo-claude » (operator-tool-osmo-claude).
# Was /usr/local/bin/osmo-claude-anim, written by osmo-operator's iso_modules/85-installeur-bureau.sh.
set -u
exec osmo-gtk-run --tty --title "Claude" -- bash -lc '
if ! command -v claude >/dev/null 2>&1; then
    ADD="$(command -v osmo-addition || true)"
    if [ -n "$ADD" ]; then
        if [ "$(id -u)" -ne 0 ] && command -v pkexec >/dev/null 2>&1; then
            pkexec env DISPLAY="${DISPLAY:-}" XAUTHORITY="${XAUTHORITY:-}" "$ADD" --claude
        else
            "$ADD" --claude
        fi
    fi
fi
if command -v claude >/dev/null 2>&1; then exec claude; fi
echo "Claude non installe - lancez le supplement (osmo-addition --claude)."
exit 1'
