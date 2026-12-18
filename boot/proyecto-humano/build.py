#!/usr/bin/env python3
"""Construye dist/ (Plymouth PROYECTO HUMANO // TRINITY) desde ~/.config/matrix2040/current.env + preview 1920x1080."""
import os, re, shutil, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np

H = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(H, "dist")
ENV_PATH = os.path.expanduser("~/.config/matrix2040/current.env")
env = dict(re.findall(r'([A-Z_]+)=(#[0-9a-fA-F]{6})', open(ENV_PATH).read()))
rgb = lambda k: tuple(int(env[k][i:i+2], 16) for i in (1, 3, 5))
fcol = lambda c: tuple(round(v / 255, 3) for v in c)

shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT)

bg, acc, phos, cyan, bright, fg_dim = rgb("BG"), rgb("ACCENT"), rgb("PHOS"), rgb("CYAN"), rgb("FG_BRIGHT"), rgb("FG_DIM")

# 1. Silueta Trinity: fondo exterior transparente, interior del abrigo SÓLIDO para ocluir el halo trasero
from collections import deque
src = Image.open(os.path.join(H, "src/trinity-src.jpg")).convert("RGB")
a = np.asarray(src).astype(np.float32) / 255.0
lum = a.max(axis=2)
# Cierre morfológico previo (dilatar fg 4px) para sellar micro-huecos negros en el borde del abrigo/botas antes del flood-fill
fg_seed = Image.fromarray(((lum >= 0.028).astype(np.uint8)) * 255).filter(ImageFilter.MaxFilter(9))
bg_mask = np.asarray(fg_seed) == 0
hh_s, ww_s = bg_mask.shape
ext = np.zeros_like(bg_mask, dtype=bool)
q = deque()
for x in range(ww_s):
    if bg_mask[0, x]: ext[0, x] = True; q.append((0, x))
    if bg_mask[hh_s-1, x]: ext[hh_s-1, x] = True; q.append((hh_s-1, x))
for y in range(hh_s):
    if bg_mask[y, 0]: ext[y, 0] = True; q.append((y, 0))
    if bg_mask[y, ww_s-1]: ext[y, ww_s-1] = True; q.append((y, ww_s-1))
while q:
    cy, cx_ = q.popleft()
    for ny, nx in ((cy-1, cx_), (cy+1, cx_), (cy, cx_-1), (cy, cx_+1)):
        if 0 <= ny < hh_s and 0 <= nx < ww_s and not ext[ny, nx] and bg_mask[ny, nx]:
            ext[ny, nx] = True
            q.append((ny, nx))
# Suavizar el borde exterior 1.5px para antialiasing limpio sin perder opacidad interior
alpha_img = Image.fromarray(((~ext).astype(np.uint8)) * 255).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.5))
alpha = np.clip(np.asarray(alpha_img).astype(np.float32) / 255.0, 0.0, 1.0)
# Rescatar el rim light fino si tocaba el borde
alpha = np.maximum(alpha, np.clip((lum - 0.04) * 3.0, 0.0, 1.0))
# Desvanecido sutil en el último 14% inferior para que las botas se fundan con la oscuridad
h_s, w_s = alpha.shape
yy_s = np.linspace(0.0, 1.0, h_s)[:, None]
foot_fade = np.clip((1.0 - yy_s) / 0.14, 0.0, 1.0) ** 0.75
alpha *= foot_fade
# Empujar ligeramente hacia la paleta (acento frío + fósforo) preservando contraste
color = np.clip(a * 1.55, 0.0, 1.0)
img = Image.fromarray((np.dstack([color, alpha]) * 255).astype(np.uint8), "RGBA")
bbox = Image.fromarray((alpha * 255).astype(np.uint8)).point(lambda v: 255 if v > 12 else 0).getbbox()
pad = 24
bbox = (max(0, bbox[0]-pad), max(0, bbox[1]-pad), min(img.width, bbox[2]+pad), min(img.height, bbox[3]+pad))
img = img.crop(bbox)
r = 1000 / img.height
img = img.resize((round(img.width * r), 1000), Image.LANCZOS)
img.save(os.path.join(OUT, "trinity.png"), optimize=True)

# 2. Halo radial volumétrico detrás de Trinity (teal frío + corazón fósforo muy tenue)
hs = 512
yy, xx = np.mgrid[0:hs, 0:hs]
dx = (xx - hs / 2) / (hs * 0.44)
dy = (yy - hs * 0.48) / (hs * 0.48)
dist = np.hypot(dx, dy)
fall = np.clip(1.0 - dist, 0.0, 1.0)
h_arr = np.zeros((hs, hs, 4), np.float32)
mix_t = np.clip(dist * 1.2, 0.0, 1.0)
for ch in range(3):
    h_arr[..., ch] = phos[ch] * (1.0 - mix_t) * 0.35 + acc[ch] * (0.65 + 0.35 * mix_t)
h_arr[..., 3] = (fall ** 2.4) * 0.42 * 255.0
Image.fromarray(np.clip(h_arr, 0, 255).astype(np.uint8), "RGBA").save(os.path.join(OUT, "halo.png"), optimize=True)

# 3. Marco HUD minimalista 2040 (solo esquinas finas + micro-reglas laterales)
fw, fh = 840, 690
hud = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
dr = ImageDraw.Draw(hud)
c_line = acc + (135,)
c_dim = acc + (55,)
L_c = 28
# 4 esquinas tácticas
for (x0, y0, sx, sy) in [(2, 2, 1, 1), (fw-3, 2, -1, 1), (2, fh-3, 1, -1), (fw-3, fh-3, -1, -1)]:
    dr.line([(x0, y0), (x0 + sx*L_c, y0)], fill=c_line, width=2)
    dr.line([(x0, y0), (x0, y0 + sy*L_c)], fill=c_line, width=2)
# micro-ticks verticales en los bordes izquierdo y derecho
for ty in range(90, fh - 90, 26):
    tlen = 8 if (ty % 78 == 0) else 4
    dr.line([(2, ty), (2 + tlen, ty)], fill=c_dim, width=1)
    dr.line([(fw - 3 - tlen, ty), (fw - 3, ty)], fill=c_dim, width=1)
# hairline superior central
dr.line([(fw//2 - 90, 2), (fw//2 + 90, 2)], fill=c_dim, width=1)
hud.save(os.path.join(OUT, "hud_frame.png"), optimize=True)

# 4. Barra degradé acento -> fósforo + glow + línea de barrido
bar = Image.new("RGBA", (256, 1))
for x in range(256):
    t = x / 255.0
    bar.putpixel((x, 0), tuple(int(phos[i] + (acc[i] - phos[i]) * t) for i in range(3)) + (255,))
bar.save(os.path.join(OUT, "bar.png"))

g = np.zeros((48, 48, 4), np.uint8)
gy, gx = np.mgrid[0:48, 0:48]
gd = np.hypot(gx - 23.5, gy - 23.5) / 24.0
g[..., :3] = acc
g[..., 3] = (np.clip(1.0 - gd, 0.0, 1.0) ** 2.1 * 255).astype(np.uint8)
Image.fromarray(g, "RGBA").save(os.path.join(OUT, "glow.png"))

sc = Image.new("RGBA", (4, 2))
for x in range(4):
    sc.putpixel((x, 0), cyan + (235,))
    sc.putpixel((x, 1), acc + (95,))
sc.save(os.path.join(OUT, "scan.png"))

# 5. Generar script Plymouth sustituyendo placeholders de paleta
m = {"BG": fcol(bg), "HEAD": fcol(bright), "BRIGHT": fcol(bright), "ACC": fcol(acc), "PHOS": fcol(phos), "FGDIM": fcol(fg_dim)}
s = open(os.path.join(H, "proyecto-humano.script.in")).read()
for k, v in m.items():
    for ch, val in zip("RGB", v):
        s = s.replace(f"@{k}_{ch}@", f"{val:.3f}")
assert "@" not in re.sub(r'"[^"]*"', "", s), "placeholder sin resolver"
assert "Math.Mod" not in s, "Math.Mod no existe en plymouth"
open(os.path.join(OUT, "proyecto-humano.script"), "w").write(s)
shutil.copy(os.path.join(H, "proyecto-humano.plymouth.in"), os.path.join(OUT, "proyecto-humano.plymouth"))

tot = sum(os.path.getsize(os.path.join(OUT, x)) for x in os.listdir(OUT))
print("dist OK:", sorted(os.listdir(OUT)), f"{tot/1024:.0f} KiB")

# 6. Preview fiel 1920x1080 en scratch/boot-preview.png
W, HH = 1920, 1080
cx = W // 2
canvas = Image.new("RGBA", (W, HH), bg + (255,))
# Gradiente vertical fondo (BG arriba -> negro puro abajo)
bg_arr = np.zeros((HH, W, 4), np.uint8)
grad = np.linspace(1.0, 0.0, HH)[:, None]
for ch in range(3):
    bg_arr[..., ch] = (bg[ch] * grad).astype(np.uint8)
bg_arr[..., 3] = 255
canvas = Image.fromarray(bg_arr, "RGBA")

font_paths = [
    "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFont-Bold.ttf",
    "/usr/share/fonts/TTF/JetBrainsMonoNerdFontMono-Bold.ttf",
    "/usr/share/fonts/TTF/JetBrainsMonoNerdFontMono-Regular.ttf",
]
f_bold = next((p for p in font_paths if os.path.exists(p)), None)
f_reg = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFont-Regular.ttf"
if not os.path.exists(f_reg):
    f_reg = f_bold
mkfont = lambda path, sz: ImageFont.truetype(path, sz) if path else ImageFont.load_default()

# Lluvia lateral simulada
rain_layer = Image.new("RGBA", (W, HH), (0, 0, 0, 0))
rd = ImageDraw.Draw(rain_layer)
rng = random.Random(2040)
glyphs = "0123456789ABCDEF<>/|=+*:;%#"
f_g = mkfont(f_reg, 15)
zone = int(W * 0.235)
for x in range(4, W, 24):
    if cx - zone <= x <= cx + zone:
        continue
    depth = 0.30 + rng.random() * 0.70
    hy = rng.randint(120, HH + 160)
    for k in range(9):
        y = hy - k * 24
        if 0 <= y < HH:
            col = bright if k == 0 else (acc if k < 4 else phos)
            al = int(255 * (0.16 + 0.52 * depth) * (1.0 - k / 10.0))
            rd.text((x, y), rng.choice(glyphs), font=f_g, fill=col + (al,))
canvas = Image.alpha_composite(canvas, rain_layer)

# Halo + HUD + Trinity + scanline
halo_p = Image.open(os.path.join(OUT, "halo.png")).resize((int(HH*0.78), int(HH*0.78)), Image.LANCZOS)
canvas.alpha_composite(halo_p, (cx - halo_p.width//2, int(HH*0.02)))

hud_p = Image.open(os.path.join(OUT, "hud_frame.png")).resize((int(W*0.44), int(HH*0.64)), Image.LANCZOS)
hud_arr = np.asarray(hud_p).copy(); hud_arr[..., 3] = (hud_arr[..., 3] * 0.55).astype(np.uint8)
canvas.alpha_composite(Image.fromarray(hud_arr), (cx - hud_p.width//2, int(HH*0.06)))

fig_p = Image.open(os.path.join(OUT, "trinity.png"))
fs = (HH * 0.57) / fig_p.height
fig_p = fig_p.resize((int(fig_p.width * fs), int(fig_p.height * fs)), Image.LANCZOS)
fx, fy = cx - fig_p.width // 2, int(HH * 0.095)
canvas.alpha_composite(fig_p, (fx, fy))

sc_p = Image.open(os.path.join(OUT, "scan.png")).resize((fig_p.width, 2))
sc_arr = np.asarray(sc_p).copy(); sc_arr[..., 3] = (sc_arr[..., 3] * 0.32).astype(np.uint8)
canvas.alpha_composite(Image.fromarray(sc_arr), (fx, fy + int(fig_p.height * 0.38)))

# Textos + barra de progreso
td = ImageDraw.Draw(canvas)
def ctext(text, y_frac, font, color):
    bb = td.textbbox((0, 0), text, font=font)
    tw = bb[2] - bb[0]
    td.text((cx - tw // 2, int(HH * y_frac)), text, font=font, fill=color)

ctext("SYS // NODE 2040", 0.072, mkfont(f_reg, 12), fg_dim + (210,))
ctext("PROYECTO HUMANO", 0.715, mkfont(f_bold, 32), bright + (255,))
ctext("T  R  I  N  I  T  Y   //   2 0 4 0", 0.768, mkfont(f_bold, 16), acc + (240,))
ctext("> proyecto humano // protocolo trinity_", 0.822, mkfont(f_reg, 15), acc + (235,))

tw_b = int(W * 0.28)
bx = cx - tw_b // 2
by = int(HH * 0.885)
td.line([(bx, by), (bx + tw_b, by)], fill=acc + (55,), width=1)
bw = int(tw_b * 0.64)
fill_p = Image.open(os.path.join(OUT, "bar.png")).resize((bw, 3))
canvas.alpha_composite(fill_p, (bx, by - 1))
glow_p = Image.open(os.path.join(OUT, "glow.png"))
canvas.alpha_composite(glow_p, (bx + bw - glow_p.width // 2, by - glow_p.height // 2 + 1))

prev_out = "/home/exeq/.gemini/antigravity/brain/62f0afdf-95e8-46f9-a78a-0defed56d513/scratch/boot-preview.png"
canvas.convert("RGB").save(prev_out, optimize=True)
print("preview OK:", prev_out)
