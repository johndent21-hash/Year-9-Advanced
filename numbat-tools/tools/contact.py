#!/usr/bin/env python3
"""Make a contact sheet per scenario: 4 viewports side by side, scaled to a fixed height.
Usage: contact.py SHOTDIR OUTDIR [height=900]"""
import sys, os, glob, re
from PIL import Image
src, out = sys.argv[1], sys.argv[2]; H = int(sys.argv[3]) if len(sys.argv) > 3 else 900
os.makedirs(out, exist_ok=True)
groups = {}
for f in sorted(glob.glob(os.path.join(src, '*.png'))):
    m = re.match(r'(.+)_(desktop|w360|iphone13|s9)(_FAIL)?\.png$', os.path.basename(f))
    if m: groups.setdefault(m.group(1), {})[m.group(2)] = f
for sc, vs in groups.items():
    ims = []
    for v in ('desktop', 'w360', 'iphone13', 's9'):
        if v in vs:
            im = Image.open(vs[v]).convert('RGB'); im = im.resize((max(1, int(im.width * H / im.height)), H)); ims.append(im)
    W = sum(i.width for i in ims) + 12 * (len(ims) - 1)
    sheet = Image.new('RGB', (W, H), 'white'); x = 0
    for i in ims: sheet.paste(i, (x, 0)); x += i.width + 12
    if sheet.width > 1900: sheet = sheet.resize((1900, int(H * 1900 / sheet.width)))
    sheet.save(os.path.join(out, sc + '.jpg'), quality=70)
    print(sc, sheet.size)
