#!/usr/bin/env python3
"""Compact question-type view of an exercise: each numbered question's stem (+1 sample line).
Usage: stems.py CH [EX ...] ; with no EX prints every exercise in the chapter."""
import sys, re
ch = sys.argv[1]
L = open(f'/home/user/work/pdf/Chapter{ch}.txt', encoding='utf8').read().split('\n')
heads = [(i, re.search(r'EXERCISE (\d+\.\d+)', l).group(1)) for i, l in enumerate(L) if re.search(r'EXERCISE \d+\.\d+', l)]
want = sys.argv[2:] or [h[1] for h in heads]
for k, (i, ex) in enumerate(heads):
    if ex not in want: continue
    end = heads[k + 1][0] if k + 1 < len(heads) else len(L)
    # stop at next section heading (theory) e.g. "Multiplying and dividing terms   1.02"
    nn = f"{ex.split('.')[0]}.{int(ex.split('.')[1]) + 1:02d}"
    for j in range(i + 3, end):
        if re.search(r'^\s{0,3}\S.*\s{3,}' + re.escape(nn) + r'\s*$|^\s*' + re.escape(nn) + r'\s+[A-Z][a-z]', L[j]) and not re.search(r'EXERCISE', L[j]):
            end = j; break
    title = re.sub(r'\s{2,}.*', '', L[i + 1].strip())
    print(f'== {ex} {title}')
    qn = 0
    for j in range(i + 1, end):
        l = L[j]
        m = re.match(r'^\s{0,24}(\d{1,2})\s{1,3}([A-Z][a-z’].*)', l)
        if m and int(m.group(1)) == qn + 1:
            qn += 1
            stem = re.sub(r'\s{3,}', ' | ', m.group(2).strip())
            # continuation line
            nxt = ''
            for jj in range(j + 1, min(j + 4, end)):
                t = L[jj].strip()
                if t and not re.match(r'^(EXAMPLE|\d+)$', t):
                    nxt = re.sub(r'\s{3,}', ' | ', t); break
            print(f'  {qn}. {stem[:150]}  ⟨{nxt[:110]}⟩')
