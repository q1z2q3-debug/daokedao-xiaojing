#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成《孝经》APK 图标：纸底、朱框、墨字「孝」。

用法：
    python3 scripts/make_icon.py            # 出 dist/apk-xiaojing/app/src/main/res 下五档 mipmap 与前景层
画法沿用本系列纸墨五色：纸 #F7F4EE、墨 #25211D、朱 #C0492E。
字形直接取系统 Noto Serif CJK（宋体），不描不改。
"""
import os
from PIL import Image, ImageDraw, ImageFont

INK = (0x25, 0x21, 0x1D, 255)
ZHU = (0xC0, 0x49, 0x2E, 255)
PAPER = (0xF7, 0xF4, 0xEE, 255)

FONT = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
FONT_IDX = 2  # SC

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
RES = os.path.join(ROOT, "dist", "apk-xiaojing", "app", "src", "main", "res")
DENS = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
SS = 4  # 超采样倍数


def draw_icon(size, transparent=False):
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0) if transparent else PAPER)
    d = ImageDraw.Draw(img)
    # 双线朱框：外框贴边留 4%，内框再收 7%
    m1 = int(S * 0.045)
    m2 = int(S * 0.085)
    w1 = max(1, int(S * 0.014))
    w2 = max(1, int(S * 0.009))
    d.rectangle([m1, m1, S - m1 - 1, S - m1 - 1], outline=ZHU, width=w1)
    d.rectangle([m2, m2, S - m2 - 1, S - m2 - 1], outline=ZHU, width=w2)
    # 墨字「孝」：按字面高度定字号，居中（宋体字身略偏下，上抬 2%）
    fs = int(S * 0.56)
    f = ImageFont.truetype(FONT, fs, index=FONT_IDX)
    l, t, r, b = d.textbbox((0, 0), "孝", font=f)
    d.text(((S - (r - l)) / 2 - l, (S - (b - t)) / 2 - t - int(S * 0.012)), "孝", font=f, fill=INK)
    if transparent:
        return img
    return img.convert("RGBA")


def main():
    for name, px in DENS.items():
        out = os.path.join(RES, "mipmap-" + name, "ic_launcher.png")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        draw_icon(px).resize((px, px), Image.LANCZOS).save(out)
    # 前景层：xxxhdpi 432，透明底，仅留字与内框（供自适应图标用）
    fg = draw_icon(432, transparent=True)
    fg.resize((432, 432), Image.LANCZOS).save(
        os.path.join(RES, "mipmap-xxxhdpi", "ic_launcher_foreground.png"))
    # 自适应图标描述与纸底色
    d = os.path.join(RES, "mipmap-anydpi-v26")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "ic_launcher.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="utf-8"?>\n'
                '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
                '    <background android:drawable="@color/ic_launcher_background"/>\n'
                '    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n'
                '</adaptive-icon>\n')
    os.makedirs(os.path.join(RES, "values"), exist_ok=True)
    with open(os.path.join(RES, "values", "colors.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
                '    <color name="ic_launcher_background">#F7F4EE</color>\n</resources>\n')
    print("icons ok ->", RES)


if __name__ == "__main__":
    main()
