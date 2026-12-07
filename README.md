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

## State

**First step of the split: the files, as they are, and their package.** Copied unchanged from osmo-operator at
commit `ac030f6` (2026-12-04), at the same paths under the module. **Nothing is rewired yet**: the scripts still
expect the osmo-operator tree (`/opt/GSM/osmo-operator`, its `lib/`, its `configs/`); the package only declares
`bash` and `python3` as dependencies. osmo-operator itself is untouched and remains the reference until the
module runs from `/opt/GSM/desktop` and is in `osmo-operator-full`.

To do: paths and dependencies on the other modules, real `Depends`, commands in `/usr/bin`, the PPA.

## Files (98)

| file | in osmo-operator |
|---|---|
| `LICENSE` | same path |
| `README.md` | same path |
| `configs/bash/osmo-invite.bash` | same path |
| `configs/conky/cavalier_lune.gif` | same path |
| `configs/conky/dino.html` | same path |
| `configs/conky/labgsm.html` | same path |
| `configs/conky/osmo-conky.conf` | same path |
| `configs/conky/osmo-conky.lua` | same path |
| `configs/console/osmo-matrix.psf.gz` | same path |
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
| `tools/osmo-dino.py` | same path |
| `tools/osmo-fond-antenne.py` | same path |
| `tools/osmo-fond-bleu.py` | same path |
| `tools/osmo-fond-repos.py` | same path |
| `tools/osmo-fond.py` | same path |
| `tools/osmo-fonds-menage.sh` | same path |
| `tools/osmo-info` | same path |
| `tools/osmo-moon.py` | same path |
| `tools/osmo-topzone.py` | same path |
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
