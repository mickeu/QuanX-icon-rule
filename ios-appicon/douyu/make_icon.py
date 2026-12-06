#!/usr/bin/env python3
"""斗鱼图标 -> iOS 26 自适应图标（any / dark），1024 平铺、无透明。"""
import os
from PIL import Image, ImageDraw, ImageFilter

SRC = "/var/minis/workspace/iconwork/douyu.png"
OUT = "/var/minis/workspace/iconwork/out"
S = 1024
SUBJECT = 0.78          # 主体占画布高度比例
ORANGE_L = (255, 154, 60)
ORANGE_D = (240, 90, 0)
DARK_T = (35, 35, 38)
DARK_B = (11, 11, 13)


def vgrad(size, top, bottom):
    w, h = size
    img = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        img.putpixel((0, y), tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img.resize((w, h), Image.BILINEAR)


def subject_alpha():
    im = Image.open(SRC).convert("RGBA")
    a = im.split()[3]
    bbox = a.getbbox()
    rgb = im.crop(bbox)
    return rgb


def place(canvas, rgb, scale, dy=0, shadow=None):
    w, h = rgb.size
    k = (S * scale) / h
    nw, nh = max(1, round(w * k)), max(1, round(h * k))
    art = rgb.resize((nw, nh), Image.LANCZOS)
    x = (S - nw) // 2
    y = (S - nh) // 2 + dy
    if shadow:
        sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        sil = Image.new("RGBA", art.size, (0, 0, 0, 0))
        sil.paste(shadow[0], (0, 0), art.split()[3])
        sh.paste(sil, (x, y + shadow[1]), sil)
        sh = sh.filter(ImageFilter.GaussianBlur(shadow[2]))
        canvas.alpha_composite(sh)
    canvas.alpha_composite(art, (x, y))
    return canvas


def main():
    os.makedirs(OUT, exist_ok=True)
    art = subject_alpha()

    # ── 浅色（any）：品牌橙渐变 + 白鲨 ──
    light = vgrad((S, S), ORANGE_L, ORANGE_D).convert("RGBA")
    # 顶部柔光
    glow = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(glow)
    d.ellipse([-S * 0.3, -S * 0.55, S * 1.3, S * 0.55], fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    light = Image.composite(Image.new("RGBA", (S, S), (255, 255, 255, 255)), light, glow.point(lambda v: v // 3))
    place(light, art, SUBJECT, dy=-6, shadow=((0, 0, 0, 90), 18, 26))
    light.convert("RGB").save(f"{OUT}/AppIcon-any.png")

    # ── 深色（dark）：近黑渐变 + 暖光晕 + 白鲨 ──
    dark = vgrad((S, S), DARK_T, DARK_B).convert("RGBA")
    halo = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse([S * 0.08, S * 0.22, S * 0.92, S * 1.02], fill=(255, 112, 0, 46))
    halo = halo.filter(ImageFilter.GaussianBlur(150))
    dark.alpha_composite(halo)
    place(dark, art, SUBJECT, dy=-6, shadow=((0, 0, 0, 160), 18, 30))
    dark.convert("RGB").save(f"{OUT}/AppIcon-dark.png")

    for n in ("AppIcon-any.png", "AppIcon-dark.png"):
        im = Image.open(f"{OUT}/{n}")
        print(n, im.size, im.mode)


if __name__ == "__main__":
    main()