#!/usr/bin/env python3
"""Print one exercise (or Test yourself / Power plus) from a chapter's layout text, compacted.
Usage: ex.py CH EXNUM|ty|pp [width]"""
import sys, re
ch, ex = sys.argv[1], sys.argv[2]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 150
L = open(f'/home/user/work/pdf/Chapter{ch}.txt', encoding='utf8').read().split('\n')
def find(pat, start=0):
    for i in range(start, len(L)):
        if re.search(pat, L[i]): return i
    return None
if ex == 'ty':
    a = find(r'Test yourself\s*$|^\s*Test yourself|TEST YOURSELF'); 
    # take the last occurrence near end of chapter
    idx = [i for i, l in enumerate(L) if re.search(r'^\s*Test yourself\s*\d*\s*$|^\s*\d*\s*Test yourself\s*$', l)]
    a = idx[-1] if idx else a; b = len(L)
elif ex == 'pp':
    idx = [i for i, l in enumerate(L) if re.search(r'Power plus', l)]
    a = idx[-1] if idx else 0; b = find(r'Chapter \d+ review|Test yourself', a + 1) or len(L)
else:
    a = find(r'EXERCISE ' + re.escape(ex) + r'\b')
    nxt = ex.split('.'); nn = f"{nxt[0]}.{int(nxt[1])+1:02d}"
    b = find(r'EXERCISE ' + re.escape(nn) + r'\b|^\s*' + re.escape(nn) + r'\s+[A-Z]|Power plus|Chapter \d+ review|Mental skills', a + 3) or len(L)
out = []
for l in L[a:b]:
    if not l.strip() or re.search(r'9780170479585|New Century Maths 9 Advanced|Foundation\s+Standard\s+Complex', l): continue
    l = re.sub(r'\s{4,}', '   ', l.rstrip())
    out.append(l[:W])
print('\n'.join(out))
