#!/bin/bash
# osmo-tutorial.sh - opens the quick-start of the bench (the « Tutoriel » icon, osmo-tutorial.desktop;
# the command « osmo-tutorial » of operator-tool-osmo-tutorial).
#
# OVER HTTP, NOT file://: the dashboard serves the page on 8080, the same as from another machine of
# the bench, and its relative links work. When the dashboard does not answer, the module's copy
# (data/tutorial.html) is copied into ~/Documents and opened from there: Firefox is a snap on a native
# Ubuntu and its confinement reads neither /opt nor /usr/share (same fallback as osmo-info).
# Was /usr/local/bin/osmo-tutorial, written by osmo-operator's iso_modules/85-installeur-bureau.sh.
set -u
HERE="$(cd "$(dirname "$(readlink -f "$0")")/.." && pwd)"
URL="${OSMO_TUTORIAL_URL:-http://127.0.0.1:8080/tutorial.html}"
PORT="${URL##*:}"; PORT="${PORT%%/*}"
if (exec 3<>"/dev/tcp/127.0.0.1/${PORT}") 2>/dev/null; then
    exec 3>&- 2>/dev/null
    exec xdg-open "$URL"
fi
echo "Dashboard injoignable sur $PORT - repli sur une copie locale" >&2
D="$(xdg-user-dir DOCUMENTS 2>/dev/null || echo "$HOME/Documents")/osmo-operator"
mkdir -p "$D" && cp -f "$HERE/data/tutorial.html" "$D/tutorial.html" 2>/dev/null
exec xdg-open "file://$D/tutorial.html"
