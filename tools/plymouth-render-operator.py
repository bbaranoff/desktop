#!/usr/bin/env python3
"""plymouth-render-operator.py - the « operator » mark, computed: a blue target disc, violet neon
arcs turning around it, their light reflected on the disc and on the line written under it.

    plymouth-render-operator.py --out DIR [--frames N] [--size W H]   the Plymouth theme's images:
                                   DIR/operator-NNN.png (N frames, one turn), DIR/fond.png (1x1, the
                                   background colour), DIR/champ.png (the entry field), prints N
    plymouth-render-operator.py --gif FILE.gif [--frames N] [--size W H]   the same, as a looping GIF
                                   (and FILE.png, a still)

Everything is a function of the pixel's polar coordinates (r, theta) around the disc's centre:
  - the disc: R_IN < r < R_OUT, a blue gradient lit from the top left, minus three spokes at 90, 210
    and 330 degrees (a spoke: distance to its ray < half its width);
  - two rings of arcs (R_A1, R_A2), a few angular intervals each, dim violet;
  - the head of light turns clockwise, one turn per loop: an arc point at angle d behind it is lit
    exp(-d / TAIL); the lit part gets a white core and a gaussian glow;
  - the disc reflects that light: the light layer blurred wide (what reaches each point), violet
    over the blue, strongest at the rim (fresnel-like), plus a sharp sheen on the rim;
  - the text, orange, is lit by the SAME light: the head and its trail are point sources on the outer ring,
    each weighted as the arc is (exp(-d / TAIL)), falling off as 1 / (1 + (dist / D0)^2): the
    letters nearest the head take violet reflections, a white sheen where it is strongest, and a soft mirror
    of the text under it carries the same light.
Supersampled x2, reduced with LANCZOS. Loops seamlessly.
"""
import argparse, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("--out"); ap.add_argument("--gif")
ap.add_argument("--frames", type=int, default=44)          # 44: 2 refreshes of 1/50 s each, a turn in 1.76 s
ap.add_argument("--size", type=int, nargs=2, default=(1200, 900))
ap.add_argument("--texte", default="One operator, some ms and norf.")
a = ap.parse_args()
if not (a.out or a.gif):
    ap.error("--out DIR or --gif FILE")

N = a.frames; W, H = a.size
SS = 2
w, h = W * SS, H * SS
s = H / 400 * SS                          # one unit: the original logo's pixel (it was 357x267)
cx, cy = w / 2, h * 0.40
R_OUT, R_IN, SPOKE = 61 * s, 21 * s, 6.5 * s
R_A1, R_A2, ARC_W = 80 * s, 94 * s, 2.8 * s
TAIL = math.radians(85)
TEXTE_Y = cy + 140 * s                    # the text's centre line
TEXTE_PX = int(21 * s)

BG = np.array([10, 11, 20], float)
BLUE_HI, BLUE_LO = np.array([46, 150, 240], float), np.array([18, 88, 200], float)
VIOLET_DIM = np.array([92, 56, 160], float)
VIOLET = np.array([170, 110, 255], float)
REFLET = np.array([150, 95, 255], float)
CORE = np.array([245, 230, 255], float)
ORANGE_HI, ORANGE_LO = np.array([255, 178, 80], float), np.array([235, 105, 20], float)  # the letters: orange, lighter at the top

y, x = np.mgrid[0:h, 0:w].astype(float)
dx, dy = x - cx, y - cy
r = np.hypot(dx, dy)
th = np.arctan2(-dy, dx) % (2 * math.pi)  # counter-clockwise from 3 o'clock, y up
TOUR = 2 * math.pi

def lisse(d, largeur):                    # 1 inside, 0 outside, antialiased over `largeur`
    return np.clip(0.5 - d / largeur, 0, 1)

def flou(m, rayon):
    u8 = Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))
    return np.asarray(u8.filter(ImageFilter.GaussianBlur(rayon)), float) / 255

# ── the disc ─────────────────────────────────────────────────────────────────────────────────
disque = lisse(r - R_OUT, SS) * lisse(R_IN - r, SS)
for ang in (90, 210, 330):
    ar = math.radians(ang); ux, uy = math.cos(ar), -math.sin(ar)
    le_long = dx * ux + dy * uy
    ecart = np.abs(-dx * uy + dy * ux)
    disque *= 1 - lisse(ecart - SPOKE / 2, SS) * (le_long > 0)
lum = np.clip(0.5 + (-dx - dy) / (2.6 * R_OUT), 0, 1)[..., None]
bleu = BLUE_LO + (BLUE_HI - BLUE_LO) * lum
bleu *= (1 - 0.18 * np.clip((r - R_IN) / (R_OUT - R_IN), 0, 1) ** 2)[..., None]
bord = np.clip((r - R_IN) / (R_OUT - R_IN), 0, 1)
lueur_disque = flou(disque, 10 * s)

# ── the arcs ─────────────────────────────────────────────────────────────────────────────────
ANNEAUX = [(R_A1, [(20, 70), (110, 160), (200, 250), (290, 340)]),
           (R_A2, [(-15, 45), (75, 130), (165, 215), (250, 300)])]
ARCS = np.zeros((h, w))
for R, segs in ANNEAUX:
    bande = lisse(np.abs(r - R) - ARC_W / 2, SS)
    for a0, a1 in segs:
        a0r, a1r = math.radians(a0) % TOUR, math.radians(a1) % TOUR
        dedans = ((th - a0r) % TOUR) <= ((a1r - a0r) % TOUR)
        ARCS = np.maximum(ARCS, bande * dedans)

def sur_arc(t_rad):                       # is there an arc of the outer ring at that angle (0/1)
    deg = math.degrees(t_rad) % 360
    return any(((deg - a0) % 360) <= ((a1 - a0) % 360) for a0, a1 in ANNEAUX[1][1]) or \
           any(((deg - a0) % 360) <= ((a1 - a0) % 360) for a0, a1 in ANNEAUX[0][1])

# ── the text, and its mirror ─────────────────────────────────────────────────────────────────
def police():
    for f in ("/usr/share/fonts/truetype/ubuntu/Ubuntu[wdth,wght].ttf", "/usr/share/fonts/truetype/ubuntu/Ubuntu-L.ttf",
              "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-ExtraLight.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(f):
            p = ImageFont.truetype(f, TEXTE_PX)
            try: p.set_variation_by_axes([100, 400])        # Ubuntu variable: width 100, weight 400
            except Exception: pass
            return p
    return ImageFont.load_default()
pol = police()
calque = Image.new("L", (w, h), 0)
d = ImageDraw.Draw(calque)
bb = d.textbbox((0, 0), a.texte, font=pol)
tw, th_ = bb[2] - bb[0], bb[3] - bb[1]
tx, ty = (w - tw) / 2 - bb[0], TEXTE_Y - th_ / 2 - bb[1]
d.text((tx, ty), a.texte, font=pol, fill=255)
TEXTE = np.asarray(calque, float) / 255
haut, bas = TEXTE_Y - th_ / 2, TEXTE_Y + th_ / 2
# the mirror: flipped about the text's bottom, fading out over its own height
miroir = np.zeros_like(TEXTE)
b0 = int(bas + 2 * s)
hauteur = int(th_ * 0.8)
src = TEXTE[int(bas) - hauteur:int(bas), :][::-1]
miroir[b0:b0 + hauteur, :] = src[:min(hauteur, h - b0)]
fondu = np.clip(1 - (y - b0) / hauteur, 0, 1) ** 1.6 * (y >= b0)
MIROIR = flou(miroir, 1.2 * s) * fondu * 0.22
# the letters' own shading: lighter at their top (a polished edge)
grad_texte = np.clip((y - haut) / max(th_, 1), 0, 1)

# the light reaching the text: the head and its trail, point sources on the outer ring
D0 = 55 * s
def eclairage(tete):
    L = np.zeros((h, w))
    zone = slice(int(haut - 10 * s), min(h, int(b0 + hauteur + 2)))
    yy, xx = y[zone], x[zone]
    for k in range(0, 36):
        retard = k * math.radians(4)
        ang = tete + retard                    # behind the head: counter-clockwise of it
        if not sur_arc(ang):
            continue
        poids = math.exp(-retard / TAIL)
        sx, sy = cx + R_A2 * math.cos(ang), cy - R_A2 * math.sin(ang)
        L[zone] += poids / (1 + ((xx - sx) ** 2 + (yy - sy) ** 2) / D0 ** 2)
    return L

# normalise everything on frame 0 and a frame with the head at the bottom (the brightest for the text)
def _gains():
    l = np.exp(-((th - math.pi / 2) % TOUR) / TAIL) * ARCS
    on = disque > 0.5
    gr = 1 / max(flou(l, 18 * s)[on].max(), 1e-3)
    ge = 1 / max(flou(l, 6 * s)[on].max(), 1e-3)
    gt = max(eclairage(t_head) [TEXTE > 0.5].max() for t_head in np.linspace(0, TOUR, 12, endpoint=False))
    return gr, ge, 1 / max(gt, 1e-6)
GAIN_R, GAIN_E, GAIN_T = _gains()

def image(t):
    tete = (math.pi / 2 - TOUR * t) % TOUR                        # clockwise, from 12 o'clock
    retard = (th - tete) % TOUR
    lumiere = np.exp(-retard / TAIL) * ARCS
    img = np.broadcast_to(BG, (h, w, 3)).copy()
    img += (VIOLET_DIM - BG) * (0.30 * ARCS)[..., None]
    couleur = VIOLET + (CORE - VIOLET) * (lumiere ** 3)[..., None]
    img = img * (1 - lumiere[..., None]) + couleur * lumiere[..., None]
    img += VIOLET * 1.6 * flou(lumiere, 6 * s)[..., None]
    # the disc and its reflection of the arcs
    img += np.array([20, 70, 160]) * 0.35 * lueur_disque[..., None] * (1 - disque[..., None])
    reflet = np.clip(GAIN_R * flou(lumiere, 18 * s) * (0.25 + 0.75 * bord ** 2), 0, 1)
    eclat = np.clip(GAIN_E * flou(lumiere, 6 * s), 0, 1) * np.exp(-((R_OUT - r) / (3.5 * s)) ** 2)
    surface = bleu + (REFLET - bleu) * (0.55 * reflet)[..., None]
    surface = surface + (CORE - surface) * (0.8 * eclat)[..., None]
    img = img * (1 - disque[..., None]) + surface * disque[..., None]
    # the text, lit by the same head
    L = np.clip(GAIN_T * eclairage(tete), 0, 1)
    lettres = ORANGE_LO + (ORANGE_HI - ORANGE_LO) * (1 - grad_texte)[..., None]
    lettres = lettres + (VIOLET - lettres) * (0.75 * L ** 2.5)[..., None]
    lettres = lettres + (CORE - lettres) * (0.9 * L ** 4 * (1 - grad_texte) ** 0.5)[..., None]
    halo_t = flou(TEXTE * L, 5 * s)
    img += VIOLET * 0.9 * halo_t[..., None]
    img = img * (1 - TEXTE[..., None]) + lettres * TEXTE[..., None]
    reflet_sol = MIROIR * (0.35 + 0.65 * L)
    img = img * (1 - reflet_sol[..., None]) + (ORANGE_LO * 0.6 + (VIOLET - ORANGE_LO * 0.6) * L[..., None]) * reflet_sol[..., None]
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    return im.resize((W, H), Image.LANCZOS)

images = [image(i / N) for i in range(N)]
if a.out:
    os.makedirs(a.out, exist_ok=True)
    for i, im in enumerate(images):
        im.save(os.path.join(a.out, f"operator-{i:03d}.png"), optimize=True)
    Image.new("RGB", (1, 1), tuple(int(v) for v in BG)).save(os.path.join(a.out, "fond.png"))
    # the entry field of the passphrase and PIN prompts: dark glass, a violet edge and its glow
    fw, fh = 1040, 120
    champ = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    lueur = Image.new("L", (fw, fh), 0)
    ImageDraw.Draw(lueur).rounded_rectangle((14, 14, fw - 15, fh - 15), radius=36, outline=255, width=8)
    lueur = lueur.filter(ImageFilter.GaussianBlur(7))
    champ.paste(Image.new("RGBA", (fw, fh), (170, 110, 255, 255)), (0, 0), lueur.point(lambda v: v * 0.55))
    dessus = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    ImageDraw.Draw(dessus).rounded_rectangle((16, 16, fw - 17, fh - 17), radius=34, fill=(16, 17, 32, 235),
                                             outline=(170, 110, 255, 255), width=3)
    Image.alpha_composite(champ, dessus).save(os.path.join(a.out, "champ.png"))
    print(N)
if a.gif:
    pal = images[N // 2].quantize(colors=255, method=Image.Quantize.MEDIANCUT)
    q = [im.quantize(palette=pal, dither=Image.Dither.NONE) for im in images]
    q[0].save(a.gif, save_all=True, append_images=q[1:], duration=round(1760 / N), loop=0, disposal=1)
    images[N // 2].save(a.gif.rsplit(".", 1)[0] + ".png")
