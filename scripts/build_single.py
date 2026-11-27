# -*- coding: utf-8 -*-
"""生成离线单文件全本 HTML：内联 18 章正文与 18 张义理图，零外链。"""
import json, re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

meta = json.load(open('book/chapters.json', encoding='utf-8'))
ver = open('VERSION', encoding='utf-8').read().strip()

probe = open('docs/ch/xj001.html', encoding='utf-8').read()
css = re.search(r'<style>(.*?)</style>', probe, re.S).group(1)

def body(html):
    m = re.search(r'<div class="wrap">(.*?)\n<div class="foot">', html, re.S)
    t = m.group(1)
    t = re.sub(r'<a[^>]*>原图\s*↗?</a>', '', t)
    t = re.sub(r'href="(?!\#)[^"]*"', 'href="#"', t)
    return t.strip()

CN={1:'一',2:'二',3:'三',4:'四',5:'五',6:'六',7:'七',8:'八',9:'九',10:'十',11:'十一',12:'十二',13:'十三',14:'十四',15:'十五',16:'十六',17:'十七',18:'十八'}
chapters = meta['chapters']

toc = ['<nav class="toc"><h1 class="title">润泽说 道可道之孝经</h1>',
       '<p class="sub">全本离线版　v%s　十八章一百七十九字本　经文一千七百九十九字</p>' % ver,
       '<ul>']
for c in chapters:
    n = int(c['id'][2:])
    toc.append('<li>第%s章　<a href="#xj%03d">%s</a></li>' % (CN[n], n, c['章题']))
toc.append('</ul></nav>')

secs = []
for c in chapters:
    n = int(c['id'][2:])
    html = open('docs/' + c['page'], encoding='utf-8').read()
    secs.append('<section class="chap" id="xj%03d"><div class="wrap">%s</div></section>' % (n, body(html)))

out = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>润泽说 道可道之孝经 · 全本离线版 v%s</title>
<meta name="author" content="润泽">
<style>
%s
.toc{max-width:780px;margin:0 auto;padding:40px 22px 24px;border-bottom:2px solid #DCD5C8}
.toc .sub{color:#7C6D5C;font-size:13px;letter-spacing:.08em}
.toc ul{list-style:none;padding:0;margin:0;columns:2;column-gap:28px}
.toc li{font-size:14px;line-height:2;color:#7C6D5C}
.chap{border-bottom:1px solid #E6E0D4;padding-top:8px}
.foot{max-width:780px;margin:0 auto;padding:24px 22px 60px;color:#7C6D5C;font-size:12px}
body{overflow-x:hidden}html{overflow-x:hidden}
.wrap{max-width:780px;margin:0 auto}
</style>
</head>
<body>
""" % (ver, css) + '\n'.join(toc) + '\n' + '\n'.join(secs) + """
<div class="foot">润泽说 道可道之孝经　全本离线版 v%s　2026-11-27　CC BY-NC-SA 4.0</div>
</body>
</html>
""" % ver

os.makedirs('dist', exist_ok=True)
fp = 'dist/道可道之孝经-v%s-全本离线.html' % ver
open(fp, 'w', encoding='utf-8').write(out)
print(fp, '%.1f MB' % (os.path.getsize(fp) / 1048576), '章', len(secs))
# 站内下载位：docs/dl/ 放一份（ASCII 名，免链接编码问题）
import shutil
dl = os.path.join('docs', 'dl')
os.makedirs(dl, exist_ok=True)
dln = 'xiaojing-quanben-v%s.html' % ver
shutil.copyfile(fp, os.path.join(dl, dln))
print('站内副本 docs/dl/' + dln)
