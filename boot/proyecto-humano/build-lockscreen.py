#!/usr/bin/env python3
"""Compone wallpaper 1920x1080 PROYECTO HUMANO // TRINITY 2040 para Lockscreen y Login."""
import os, re
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import numpy as np

H = os.path.dirname(os.path.abspath(__file__))
ENV = dict(re.findall(r'([A-Z_]+)=(#[0-9a-fA-F]{6})', open(os.path.expanduser("~/.config/matrix2040/current.env")).read()))
rgb = lambda k: tuple(int(ENV[k][i:i+2], 16) for i in (1, 3, 5))

bg, acc, phos, cyan, bright, fg_dim = rgb("BG"), rgb("ACCENT"), rgb("PHOS"), rgb("CYAN"), rgb("FG_BRIGHT"), rgb("FG_DIM")

W, HH = 1920, 1080
base_rain = Image.open("/home/exeq/.gemini/antigravity/brain/62f0afdf-95e8-46f9-a78a-0defed56d513/scratch/vol2040-v2.png").convert("RGBA").resize((W, HH), Image.LANCZOS)

# 1. Oscurecer ligeramente el fondo y crear zona calma profunda en centro-izquierda (legibilidad reloj/password KDE)
arr = np.asarray(base_rain).astype(np.float32) / 255.0
yy, xx = np.mgrid[0:HH, 0:W]
nx, ny = xx / W, yy / HH
# Máscara calma centrada en x=0.42, y=0.50 para reloj + login prompt
calm_d = np.hypot((nx - 0.44) * 1.45, (ny - 0.48) * 1.25)
calm_m = 1.0 - 0.52 * np.exp(-(calm_d ** 2) * 3.2)
# Viñeta periférica cinematográfica
vig_d = np.hypot((nx - 0.52) * 1.05, (ny - 0.50) * 1.15)
vig_m = np.clip(1.0 - np.clip((vig_d - 0.35) / 0.72, 0, 1) ** 1.8 * 0.65, 0.35, 1.0)
arr[..., :3] *= (calm_m * vig_m * 0.88)[..., None]

# 2. Aura volumétrica fría detrás de Trinity en el tercio derecho (x = 0.77, y = 0.46)
hd = np.hypot((nx - 0.775) * 2.55, (ny - 0.45) * 1.55)
hfall = np.clip(1.0 - hd, 0.0, 1.0) ** 2.3
aura = np.zeros((HH, W, 3), np.float32)
for ch in range(3):
    aura[..., ch] = (acc[ch] * 0.70 + cyan[ch] * 0.20 + phos[ch] * 0.10) / 255.0
arr[..., :3] = np.clip(arr[..., :3] + aura * hfall[..., None] * 0.32, 0.0, 1.0)

# Niebla inferior atmosférica donde se funden las botas
fog_y = np.clip((ny - 0.74) / 0.26, 0.0, 1.0) ** 1.6
for ch in range(3):
    arr[..., ch] = arr[..., ch] * (1.0 - 0.65 * fog_y) + (bg[ch] / 255.0) * (0.65 * fog_y) + (acc[ch] / 255.0) * 0.045 * np.exp(-((ny - 0.96) * 7.5) ** 2)

canvas = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8), "RGBA")

# 3. Silueta Trinity nítida y sólida desde dist/trinity.png en el tercio derecho
trinity = Image.open(os.path.join(H, "dist/trinity.png")).convert("RGBA")
th = int(HH * 0.86)
tw = int(trinity.width * (th / trinity.height))
trinity = trinity.resize((tw, th), Image.LANCZOS)
tx = int(W * 0.785) - tw // 2
ty = int(HH * 0.10)

# Desvanecer suavemente los últimos 10% inferiores para integrarla en la niebla del suelo
t_arr = np.asarray(trinity).astype(np.float32)
t_yy = np.linspace(0.0, 1.0, th)[:, None]
t_fade = np.clip((1.0 - t_yy) / 0.12, 0.0, 1.0) ** 0.85
t_arr[..., 3] *= t_fade
trinity_clean = Image.fromarray(t_arr.astype(np.uint8), "RGBA")
canvas.alpha_composite(trinity_clean, (tx, ty))

# 4. Sutil capa de lluvia atmosférica "por delante" (screen blend al 16% sobre los bordes del abrigo para profundidad 3D real)
fg_rain = base_rain.copy().filter(ImageFilter.GaussianBlur(1.2))
fga = np.asarray(fg_rain).astype(np.float32) / 255.0
ca = np.asarray(canvas).astype(np.float32) / 255.0
# Solo los glifos más brillantes del primer plano pasan por delante muy suavemente
bright_mask = np.clip((fga[..., :3].max(axis=2) - 0.28) * 1.4, 0.0, 1.0)[..., None]
ca[..., :3] = np.clip(ca[..., :3] + fga[..., :3] * bright_mask * 0.24, 0.0, 1.0)
canvas = Image.fromarray((ca * 255).astype(np.uint8), "RGBA")

# 5. Micro-HUD arquitectónico 2040 ultra-limpio (bordes, nunca invade el centro ni la cara)
hud = Image.new("RGBA", (W, HH), (0, 0, 0, 0))
dr = ImageDraw.Draw(hud)
f_bold = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFont-Bold.ttf"
f_reg = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFont-Regular.ttf"
if not os.path.exists(f_reg): f_reg = f_bold
F = lambda p, sz: ImageFont.truetype(p, sz)

c_acc = acc + (155,)
c_dim = fg_dim + (145,)
c_hair = acc + (60,)
c_br = bright + (215,)

# Marco sutil de pantalla completa (esquinas 28px con margen 36px)
m = 36
L = 26
for (x0, y0, sx, sy) in [(m, m, 1, 1), (W-m, m, -1, 1), (m, HH-m, 1, -1), (W-m, HH-m, -1, -1)]:
    dr.line([(x0, y0), (x0 + sx*L, y0)], fill=c_acc, width=2)
    dr.line([(x0, y0), (x0, y0 + sy*L)], fill=c_acc, width=2)

# Respaldos vidrio ahumado sutil detrás de rótulos de esquina para contraste limpio
dr.rectangle([(m + 10, m + 6), (m + 356, m + 58)], fill=bg + (170,))
dr.rectangle([(W - m - 210, m + 8), (W - m - 10, m + 34)], fill=bg + (170,))
dr.rectangle([(m + 10, HH - m - 36), (m + 230, HH - m - 10)], fill=bg + (170,))

# Header superior izquierdo (tipografía HUD fina)
dr.text((m + 18, m + 12), "PROYECTO HUMANO // TRINITY", font=F(f_bold, 15), fill=c_br)
dr.text((m + 18, m + 34), "PROTOCOLO 2040  ·  ARCH / WAYLAND  ·  NEURAL LOCK", font=F(f_reg, 11), fill=c_dim)
dr.line([(m + 18, m + 54), (m + 345, m + 54)], fill=c_hair, width=1)

# Telemetría minimalista superior derecha
txt_r = "SYS::0x00FF41 // TEAL-2040"
bb = dr.textbbox((0, 0), txt_r, font=F(f_reg, 11))
dr.text((W - m - 18 - (bb[2]-bb[0]), m + 14), txt_r, font=F(f_reg, 11), fill=c_dim)

# Micro-regla vertical en el borde izquierdo
for y in range(180, HH - 180, 28):
    tl = 10 if (y % 112 == 0) else 4
    dr.line([(m, y), (m + tl, y)], fill=c_hair, width=1)

# Pie inferior izquierdo
dr.text((m + 18, HH - m - 30), "> seguí al conejo blanco_", font=F(f_reg, 12), fill=acc + (190,))

# Línea fina de horizonte / acento inferior derecho bajo Trinity
dr.line([(W - m - 240, HH - m - 22), (W - m - 18, HH - m - 22)], fill=c_hair, width=1)
dr.rectangle([(W - m - 24, HH - m - 24), (W - m - 18, HH - m - 20)], fill=phos + (220,))

canvas = Image.alpha_composite(canvas, hud)

out_user = os.path.expanduser("~/.local/share/wallpapers/proyecto-humano-trinity-2040.png")
out_scratch = "/home/exeq/.gemini/antigravity/brain/62f0afdf-95e8-46f9-a78a-0defed56d513/scratch/lockscreen-preview.png"
canvas.convert("RGB").save(out_user, optimize=True)
canvas.convert("RGB").save(out_scratch, optimize=True)
print("lockscreen OK:", out_user, f"{os.path.getsize(out_user)/1024:.0f} KiB")
