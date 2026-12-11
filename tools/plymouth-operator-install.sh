#!/bin/bash
# plymouth-operator-install.sh - the Plymouth theme « operator » (the blue target, its violet neon arcs,
# « One operator, some ms and norf. » in orange): rendered, installed, made the default.
#
#     sudo tools/plymouth-operator-install.sh                 this machine (update-initramfs at the end)
#     sudo tools/plymouth-operator-install.sh --root DIR      a system being built (operator-full's ISO:
#                                                             build's CIBLE=iso), run inside it by chroot
#     sudo tools/plymouth-operator-install.sh --voir          what is installed, changes nothing
#     --taille WxH   the frames' size (default 1280x960: shown 1:1 on a 1080p screen, scaled down below)
#
# The frames are COMPUTED here (tools/plymouth-render-operator.py: Pillow and numpy, ~2 min), not
# shipped: 44 frames, one turn of the light. The theme is registered as an alternative of
# default.plymouth (priority 250, above the others of the bench) and named in plymouthd.conf;
# the stock initramfs hook copies the default theme, so nothing else is needed for the boot.
# The same theme asks the LUKS passphrase and the TPM PIN (systemd-ask-password's plymouth agent).
#
# ON A SECURED BENCH (measured boot): the initramfs changes, so the next boot no longer matches what
# the TPM sealed: it says so and asks the owner to accept and seal again (osmo-tpm). Expected, once.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd)"
RACINE=""; VOIR=0; TAILLE=1280x960
while [ $# -gt 0 ]; do
    case "$1" in
        --root) RACINE="${2:?--root DIR}"; shift ;;
        --root=*) RACINE="${1#--root=}" ;;
        --voir) VOIR=1 ;;
        --taille) TAILLE="${2:?--taille WxH}"; shift ;;
        -h|--help) sed -n '2,19p' "$0"; exit 0 ;;
        *) echo "plymouth-operator-install.sh : option inconnue : $1" >&2; exit 2 ;;
    esac
    shift
done
T=/usr/share/plymouth/themes/operator
if [ "$VOIR" = 1 ]; then
    echo "theme par defaut : $(readlink -f "$RACINE/usr/share/plymouth/themes/default.plymouth" 2>/dev/null || echo aucun)"
    echo "plymouthd.conf   : $(grep -s '^Theme=' "$RACINE/etc/plymouth/plymouthd.conf" || echo aucun)"
    echo "operator         : $(ls "$RACINE$T"/operator-*.png 2>/dev/null | wc -l) image(s)"
    exit 0
fi
[ "$(id -u)" = 0 ] || { echo "root requis : sudo $0" >&2; exit 1; }
[ -x "$RACINE/usr/sbin/plymouthd" ] || { echo "plymouth n'est pas installe${RACINE:+ dans $RACINE}" >&2; exit 1; }
python3 -c 'import PIL, numpy' 2>/dev/null || { echo "Pillow et numpy requis ici : apt install python3-pil python3-numpy" >&2; exit 1; }

# the frames are rendered by THIS machine's python (in a chroot: the host's), then copied in
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
n="$(python3 "$REPO/tools/plymouth-render-operator.py" --out "$tmp" --size ${TAILLE%x*} ${TAILLE#*x})"
[ "$n" = 44 ] || { echo "rendu : $n images au lieu de 44 (operator.script en attend 44)" >&2; exit 1; }
install -d "$RACINE$T"
install -m644 "$tmp"/*.png "$REPO/configs/plymouth/operator/operator.plymouth" "$REPO/configs/plymouth/operator/operator.script" "$RACINE$T/"

dans() { if [ -n "$RACINE" ]; then chroot "$RACINE" "$@"; else "$@"; fi; }
dans update-alternatives --install /usr/share/plymouth/themes/default.plymouth default.plymouth "$T/operator.plymouth" 250 >/dev/null
dans update-alternatives --set default.plymouth "$T/operator.plymouth" >/dev/null
install -d "$RACINE/etc/plymouth"
if [ -f "$RACINE/etc/plymouth/plymouthd.conf" ] && grep -q '^Theme=' "$RACINE/etc/plymouth/plymouthd.conf"; then
    sed -i 's/^Theme=.*/Theme=operator/' "$RACINE/etc/plymouth/plymouthd.conf"
else
    printf '[Daemon]\nTheme=operator\n' > "$RACINE/etc/plymouth/plymouthd.conf"
fi
# Plymouth draws its images in the initramfs only with a framebuffer
install -d "$RACINE/etc/initramfs-tools/conf.d"; echo FRAMEBUFFER=y > "$RACINE/etc/initramfs-tools/conf.d/splash"
dans update-initramfs -u >/dev/null 2>&1 || echo "update-initramfs en echec : le theme sera pris au prochain update-initramfs" >&2
echo "plymouth : theme operator ($n images ${TAILLE}) par defaut${RACINE:+ dans $RACINE} - le noyau doit avoir « splash » sur sa ligne"
