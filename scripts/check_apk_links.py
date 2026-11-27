import os
import re
import sys

root = sys.argv[1] if len(sys.argv) > 1 else "build/assets_check/assets"
bad = []
n = 0
for dp, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding="utf-8", errors="ignore").read()
        for m in re.finditer(r'(?:href|src)="([^"]+)"', s):
            u = m.group(1)
            if u.startswith(("http:", "https:", "mailto:", "#", "data:", "javascript:")):
                continue
            n += 1
            t = os.path.normpath(os.path.join(dp, u.split("#")[0].split("?")[0]))
            if not os.path.exists(t):
                bad.append((os.path.relpath(p, root), u))

nch = len(os.listdir(os.path.join(root, "ch")))
nft = len(os.listdir(os.path.join(root, "fonts")))
print("links=" + str(n) + " broken=" + str(len(bad)))
for b in bad[:8]:
    print(b)
print("ch=" + str(nch))
print("fonts=" + str(nft))
