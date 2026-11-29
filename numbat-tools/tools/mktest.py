#!/usr/bin/env python3
"""Make a test copy of a Numbat HTML (unwrapped) that exposes p6 and CL on window."""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
k = 'nbMoreVar(p6);'
assert s.count(k) == 1, s.count(k)
s = s.replace(k, k + 'window.__P6=p6;window.__CL=CL;', 1)
open(dst, 'w', encoding='utf8').write(s)
print('wrote', dst)
