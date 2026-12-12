# desktop

The look of the desktop: wallpapers, conky, plymouth, GNOME, beacon, banner.

A **logical module** of the GSM bench ([osmo-operator](https://github.com/bbaranoff/osmo-operator)), taken out of it for the
migration to independent modules ([osmo-ppa/operator-full/MIGRATION.md](https://github.com/bbaranoff/osmo-ppa/blob/main/operator-full/MIGRATION.md)).
One module per function of the bench; each configuration and each script lives in the module of its function.

## Install

The package `osmo-banc-desktop` puts this tree, as it is, into **`/opt/GSM/desktop`** (the name of the module, as every
module of the bench: `/opt/GSM/operator`, `/opt/GSM/pbx`, ...).

```sh
sudo apt install -y dpkg-dev debhelper
make deb                       # dist/osmo-banc-desktop_*.deb
sudo apt install ./dist/osmo-banc-desktop_*.deb
```

From the [build](https://github.com/bbaranoff/build) module, for all the modules at once: `modules-install deb` (ready-made
packages) or `modules-install source` (clones each module and builds its package here, as the PPA would).

## What the package gives the machine

Besides the tree in `/opt/GSM/desktop`, `osmo-banc-desktop` gives a plain Ubuntu 24.04 GNOME the desktop of
osmo-operator's ISO (`iso_modules/80-chroot.d/64-apparence.sh`, `85-installeur-bureau.sh`, `85-extensions-gnome.sh`,
`86-finitions.sh`), for every account, without a script per user:

| what | where | from |
|---|---|---|
| launchers Claude, Dino, Help, Paint, Tutorial | `/usr/share/applications/{claude,osmo-dino,osmo-info,osmo-paint,osmo-tutorial}.desktop` | `data/desktop/` |
| their icons | `/usr/share/icons/hicolor/scalable/apps/` (`osmo-claude.svg` for Claude) | `data/*.svg` |
| wallpapers: the beacon (day, evening, its 4 variants rendered at build), the GSM LAB pictures | `/usr/share/backgrounds/osmo-balise/`, `/usr/share/backgrounds/gsm-lab-*.jpg`, listed in Settings by `/usr/share/gnome-background-properties/osmo-banc-desktop.xml` | `configs/` |
| GNOME defaults: wallpaper (beacon, day), dock favorites, Yaru blue light theme, DING (home only, top left), EasyScreenCast enabled | `/usr/share/glib-2.0/schemas/90_osmo-banc-desktop.gschema.override` (compiled by glib's dpkg trigger) | `configs/gnome/` |
| the EasyScreenCast extension (v53, GPL-3, zip of extensions.gnome.org vendored, sha256 checked by `gnome-extensions-install.sh`) | `/usr/share/gnome-shell/extensions/EasyScreenCast@iacopodeenosee.gmail.com/` | `configs/gnome-extensions/` |
| terminal profile, Ctrl+AltGr+arrows (`osmo-op`) | dconf system database `/etc/dconf/db/local.d/{10-osmo-terminal,20-osmo-keys}`; `/etc/dconf/profile/user` created if absent | `configs/dconf/` |
| the beacon follows the bench; DING repainted after login | `/etc/xdg/autostart/{osmo-balise,osmo-ding-refresh}.desktop` | `configs/autostart/` |
| the Plymouth theme « operator », the default boot splash | `/usr/share/plymouth/themes/operator/` (44 frames rendered at package build, ~2 min), `default.plymouth` alternative (priority 250), `Theme=operator` in `/etc/plymouth/plymouthd.conf`, `FRAMEBUFFER=y`, initramfs rebuilt by trigger | `configs/plymouth/operator/`, `tools/plymouth-render-operator.py` |

Every `Exec` is a command of `/usr/bin`: `osmo-claude`, `osmo-dino`, `osmo-info`, `osmo-overlay-draw`, `osmo-tutorial`,
`osmo-balise` (packages `operator-tool-*` of operator-tools, which depend on this one: here they are `Recommends`), and
`osmo-gtk-run` (osmo-gtk). Each launcher has its `TryExec`: without the command it is hidden, never broken.

**Defaults, nothing more**: an account that already chose its wallpaper, its dock or its terminal profile keeps them
(`gsettings reset org.gnome.desktop.background picture-uri` goes back to the bench's). Nothing in the homes is
touched, no picture of the system is removed (the ISO's `osmo-fonds-menage.sh` is not run). On removal the alternative
goes, `plymouthd.conf` and the dconf profile come back as they were (when still as the package left them).
Not in the package (the live session of the ISO only): screen lock and sleep off, the keyboard layout.

## State

**First step of the split: the files, as they are, and their package.** Copied unchanged from osmo-operator at
commit `ac030f6` (2026-12-04), at the same paths under the module. **Nothing is rewired yet**: the scripts still
expect the osmo-operator tree (`/opt/GSM/osmo-operator`, its `lib/`, its `configs/`); the package only declares
`bash` and `python3` as dependencies. osmo-operator itself is untouched and remains the reference until the
module runs from `/opt/GSM/desktop` and is in `osmo-operator-full`.

Done: the look of the desktop (above), the module's launchers on commands of `/usr/bin`. To do: the paths of the
scripts themselves, the desktop panel (`osmo-panel`, Conky: osmo-operator's `osmo-desktop-panel` autostart), the GRUB theme.

## Files (108)

| file | in osmo-operator |
|---|---|
| `LICENSE` | same path |
| `README.md` | same path |
| `configs/autostart/osmo-balise.desktop` | new: was written by `tools/osmo-balise-pose.sh` |
| `configs/autostart/osmo-ding-refresh.desktop` | new: was a heredoc of `iso_modules/85-installeur-bureau.sh` |
| `configs/bash/osmo-invite.bash` | same path |
| `configs/conky/cavalier_lune.gif` | same path |
| `configs/conky/dino.html` | same path |
| `configs/conky/labgsm.html` | same path |
| `configs/conky/osmo-conky.conf` | same path |
| `configs/conky/osmo-conky.lua` | same path |
| `configs/console/osmo-matrix.psf.gz` | same path |
| `configs/dconf/10-osmo-terminal` | new: was a heredoc of `iso_modules/85-installeur-bureau.sh` |
| `configs/dconf/20-osmo-keys` | new: was `gsettings` in `osmo-desktop-panel` (`85-installeur-bureau.sh`) |
| `configs/gnome-extensions/EasyScreenCast@iacopodeenosee.gmail.com.zip` | new: was downloaded by `tools/gnome-extensions-install.sh` |
| `configs/gnome/90_osmo-banc-desktop.gschema.override` | new: was written by `iso_modules/80-chroot.d/64-apparence.sh` |
| `configs/gnome/osmo-banc-desktop.xml` | new: was written by `tools/osmo-fonds-menage.sh` |
| `configs/gsm-lab-antenne.jpg` | same path |
| `configs/gsm-lab-fond.jpg` | same path |
| `configs/gsm-lab-source.png` | same path |
| `configs/gsm-lab-ville.jpg` | same path |
| `configs/gsm-lab-wallpaper.jpg` | same path |
| `configs/gsm-lab-wallpaper.png` | same path |
| `configs/info.html` | same path |
| `configs/osmo-balise-jour.png` | same path |
| `configs/osmo-balise-soir.png` | same path |
| `configs/plymouth/chrome/chrome.plymouth` | same path |
| `configs/plymouth/chrome/chrome.script` | same path |
| `configs/plymouth/operator/initramfs-splash` | new: was written by `tools/plymouth-operator-install.sh` |
| `configs/plymouth/osmo-bts/osmo-bts.plymouth` | same path |
| `configs/plymouth/osmo-bts/osmo-bts.script` | same path |
| `configs/plymouth/pmos-spin/LICENSE` | same path |
| `configs/plymouth/pmos-spin/error.png` | same path |
| `configs/plymouth/pmos-spin/left.png` | same path |
| `configs/plymouth/pmos-spin/pmos-spin.plymouth` | same path |
| `configs/plymouth/pmos-spin/pmos-spin.script` | same path |
| `configs/plymouth/pmos-spin/right.png` | same path |
| `configs/plymouth/pmos-spin/top.png` | same path |
| `configs/plymouth/travelling/neuralyser.gif` | same path |
| `configs/plymouth/travelling/travelling.gif` | same path |
| `configs/plymouth/travelling/travelling.plymouth` | same path |
| `configs/plymouth/travelling/travelling.script` | same path |
| `configs/plymouth/vortex-ubuntu/1.png` | same path |
| `configs/plymouth/vortex-ubuntu/10.png` | same path |
| `configs/plymouth/vortex-ubuntu/2.png` | same path |
| `configs/plymouth/vortex-ubuntu/3.png` | same path |
| `configs/plymouth/vortex-ubuntu/4.png` | same path |
| `configs/plymouth/vortex-ubuntu/5.png` | same path |
| `configs/plymouth/vortex-ubuntu/6.png` | same path |
| `configs/plymouth/vortex-ubuntu/7.png` | same path |
| `configs/plymouth/vortex-ubuntu/8.png` | same path |
| `configs/plymouth/vortex-ubuntu/9.png` | same path |
| `configs/plymouth/vortex-ubuntu/LICENSE` | same path |
| `configs/plymouth/vortex-ubuntu/SOURCE` | same path |
| `configs/plymouth/vortex-ubuntu/bg.png` | same path |
| `configs/plymouth/vortex-ubuntu/dot.png` | same path |
| `configs/plymouth/vortex-ubuntu/logo.png` | same path |
| `configs/plymouth/vortex-ubuntu/logo.svg` | same path |
| `configs/plymouth/vortex-ubuntu/pb.png` | same path |
| `configs/plymouth/vortex-ubuntu/static.png` | same path |
| `configs/plymouth/vortex-ubuntu/vortex-ubuntu.grub` | same path |
| `configs/plymouth/vortex-ubuntu/vortex-ubuntu.plymouth` | same path |
| `configs/plymouth/vortex-ubuntu/vortex-ubuntu.script` | same path |
| `configs/screenfetch/osmo-lab.sh` | same path |
| `configs/wallpaper/tower.png` | same path |
| `data/claude.svg` | same path |
| `data/desktop/claude.desktop` | same path |
| `data/desktop/osmo-dino.desktop` | same path |
| `data/desktop/osmo-info.desktop` | same path |
| `data/desktop/osmo-paint.desktop` | same path |
| `data/desktop/osmo-tutorial.desktop` | same path |
| `data/osmo-dino.svg` | same path |
| `data/osmo-info.svg` | same path |
| `data/osmo-paint.svg` | same path |
| `data/osmo-tutorial.svg` | same path |
| `data/tutorial.html` | same path |
| `helpers/prepare_host.sh` | same path |
| `iso_modules/85-extensions-gnome.sh` | same path |
| `scripts/osmo-disclaimer.sh` | same path |
| `services/osmo-empreinte-fond.service` | same path |
| `tools/conky-osmo-status.sh` | same path |
| `tools/console-font-katakana.py` | same path |
| `tools/gnome-extensions-install.sh` | same path |
| `tools/grub-theme-render.py` | same path |
| `tools/neuralyser-gif.py` | same path |
| `tools/osmo-balise-pose.sh` | same path |
| `tools/osmo-balise.py` | same path |
| `tools/osmo-banner.sh` | same path |
| `tools/osmo-claude.sh` | new: was `/usr/local/bin/osmo-claude-anim` (`85-installeur-bureau.sh`) |
| `tools/osmo-dino.py` | same path |
| `tools/osmo-fond-antenne.py` | same path |
| `tools/osmo-fond-bleu.py` | same path |
| `tools/osmo-fond-repos.py` | same path |
| `tools/osmo-fond.py` | same path |
| `tools/osmo-fonds-menage.sh` | same path |
| `tools/osmo-info` | same path |
| `tools/osmo-moon.py` | same path |
| `tools/osmo-topzone.py` | same path |
| `tools/osmo-tutorial.sh` | new: was `/usr/local/bin/osmo-tutorial` (`85-installeur-bureau.sh`) |
| `tools/osmo-wallpaper.sh` | same path |
| `tools/overlay-draw.py` | same path |
| `tools/paysage-render.py` | same path |
| `tools/plymouth-installer.sh` | same path |
| `tools/plymouth-render-chrome.py` | same path |
| `tools/plymouth-render-gif.py` | same path |
| `tools/plymouth-render.py` | same path |
| `tools/screenfetch-art.py` | same path |
| `tools/unimatrix.py` | same path |
| `tools/wallpaper-render.py` | same path |

## Licence

GNU GPL version 3 or later, as osmo-operator (`LICENSE`).
