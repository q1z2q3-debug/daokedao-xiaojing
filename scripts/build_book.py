#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建《润泽说 道可道之孝经》卷首页与站首页。

源：book/*.md（前言、序、体例、章表）；章文件 book/XJ###-*.md（有则并入目录）
产出：docs/book.html（封面·扉页·前言·序·体例·章表）、docs/index.html（目录入口）
用法：python3 scripts/build_book.py
"""
import os, re, subprocess, sys, json, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import daokedao_book as kit  # noqa: E402

SITE = "https://q1z2q3-debug.github.io/daokedao-xiaojing"
REPO = "https://github.com/q1z2q3-debug/daokedao-xiaojing"
VER = open(os.path.join(ROOT, "VERSION"), encoding="utf-8").read().strip()
def _apk_size():
    apk = os.path.join(ROOT, "dist", "daokedao-xiaojing-v" + VER + ".apk")
    if not os.path.isfile(apk):
        return "待出包"
    return str(round(os.path.getsize(apk) / 1048576.0, 1)) + " MB"


APKSIZE = _apk_size()
DATE = "2026-11-27"
CSS = open(os.path.join(ROOT, "scripts/_style.css"), encoding="utf-8").read()
CSS += "\n.wrap table.t{width:100%;table-layout:fixed}\n.wrap table.t td,.wrap table.t th{word-break:break-word}\n"
book = os.path.join(ROOT, "book")
docs = os.path.join(ROOT, "docs")


def md2html(path):
    return subprocess.run(["pandoc", "-f", "markdown", "-t", "html5",
                           "--no-highlight", path],
                          capture_output=True, text=True, check=True).stdout


COVER = kit.cover(
    title="孝经",
    sub="孝经 · 通释读本",
    tag="十 八 章 · 一 千 八 百 字",
    seal="孝",
    gatha_first=("孝为德本", "教所由生"),
    gatha_second=("通于神明", "光于四海"),
    meta=["底本　今文《孝经》十八章", "参校　古文孔传 · 朱子刊误",
          "体例　一章一页 · 每章十二节", "v" + VER + " · 二〇二六"],
)

FRONTIS = kit.frontis(
    title="润泽说 道可道之孝经",
    sub="孝经 · 通释读本",
    lines=[
        ("底本", "今文《孝经》十八章，一千七百九十九字（唐玄宗注、邢昺疏本）"),
        ("参校", "《古文孝经》孔安国传、朱熹《孝经刊误》、阮元《十三经注疏》校勘记"),
        ("体例", "一章一页；每章十二节；一问三判：答什么／立什么／留给后人什么"),
        ("章次", "XJ001–XJ018，依十八章原序连排"),
        ("图", "义理图手写 SVG，一图一文件，纸墨五色"),
        ("版本", "v%s · 二〇二六" % VER),
    ],
)

SECTIONS = [("前言", "前言-读孝经之前.md"), ("序", "序-为什么读孝经.md"),
            ("体例", "体例.md"), ("章表", "卷表.md")]
body = []
for name, fn in SECTIONS:
    p = os.path.join(book, fn)
    if os.path.exists(p):
        body.append('<section class="ch" id="%s">%s</section>' % (name, md2html(p)))

TPL = open(os.path.join(ROOT, "scripts/_shell_book.html"), encoding="utf-8").read()
SHELL = (TPL.replace("__COVER__", COVER).replace("__FRONTIS__", FRONTIS)
            .replace("__BODY__", "\n".join(body))
            .replace("__VER__", VER).replace("__DATE__", DATE))
os.makedirs(docs, exist_ok=True)
open(os.path.join(docs, "book.html"), "w", encoding="utf-8").write(SHELL)

# 首页：章表 + 入口 + 已成章清单
ch_files = sorted(glob.glob(os.path.join(book, "XJ*.md")))
rows = []
for f in ch_files:
    b = os.path.basename(f)[:-3]
    m = re.match(r"(XJ\d{3})-(.+)", b)
    rows.append((m.group(1), m.group(2)))
chs = "".join('<li><a href="ch/%s.html">%s　%s</a></li>' % (i.lower(), i, t) for i, t in rows) \
    or '<li class="todo">正文尚未开笔。</li>'

d = json.load(open(os.path.join(book, "chapters.json"), encoding="utf-8"))
done = sum(1 for c in d["chapters"] if glob.glob(os.path.join(book, c["id"] + "-*.md")))
total = len(d["chapters"])

INDEX = """<!DOCTYPE html>
<html lang="zh-Hans">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>润泽说 道可道之孝经</title>
<style>%s</style>
</head>
<body>
<div class="bar"><div></div><div><span class="bname">润 泽 说 · 道 可 道 之 孝 经</span></div></div>
<div class="wrap">
<h1 class="ch">润泽说 道可道之孝经</h1>
<p>十八章，一千七百九十九字。今文《孝经》全书不足两千字，却是十三经里争议最深的一本：谁作的、什么时代作的、孔子到底有没有说过这些话，两千年来没有定论。此本不替它定案，只把每一章摆开——经文、今译、字义句读、注家、分寸、义理、时代之问，一页一章。</p>
<p><a href="book.html">▸ 进入卷首（封面 · 扉页 · 前言 · 序 · 体例 · 章表）</a></p>
<!-- apk-dl:start --><p><a href="dl/xiaojing-quanben-v@@VER@@.html">▸ 全本离线单文件（一章一屏，零外链，可存可传）</a></p><!-- apk-dl:end -->
<!-- apk-dl:start --><p><a href="dl/daokedao-xiaojing-v@@VER@@.apk">▸ 安卓安装包 APK（v@@VER@@　@@APKSIZE@@　零权限 · 断网可读）</a></p><!-- apk-dl:end -->
<p class="t">已成 %d 章 / 共 %d 章　·　v%s</p>
<h2>十八章</h2>
<ul class="list">%s</ul>
<h2>章次</h2>
<table class="t" style="width:100%%;table-layout:fixed"><thead><tr><th style="width:110px">章号</th><th>章名</th><th style="width:70px">状态</th></tr></thead>
<tbody>%s</tbody></table>
<div class="foot"><div>润泽说 道可道之孝经　v%s　（%s）</div>
<div><a href="book.html">卷首</a><a href="%s">GitHub</a></div></div>
</div>
</body>
</html>
""" % (CSS, done, total, VER, chs,
       "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % (
           c["id"], c["章题"], "已成" if c.get("state") == "已成" else "待成") for c in d["chapters"]),
       VER, DATE, SITE)

open(os.path.join(docs, "index.html"), "w", encoding="utf-8").write(INDEX.replace("@@VER@@", VER).replace("@@APKSIZE@@", APKSIZE))
open(os.path.join(docs, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % SITE)
print("book.html / index.html 已出，已成 %d/%d 章" % (done, total))
