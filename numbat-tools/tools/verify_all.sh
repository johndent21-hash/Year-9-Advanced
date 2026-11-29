#!/bin/bash
# Re-run the full verification for every chapter and the review set; print each report's summary line.
# Usage: tools/verify_all.sh [N=300]
cd "$(dirname "$0")/.." || exit 1
N=${1:-300}
for s in ch01 ch02 ch03 ch04 ch05 ch06 ch07 ch08 ch09 ch10 ch11 ch12 ch13 review; do
  sel=$s; [ "$s" = review ] && sel=$(seq -f 'y9a-mix%02g' 1 13 | paste -sd,)
  node tools/dump_q.js build/test_main.html verify/$s.json $sel $N >/dev/null 2>verify/$s.err || { echo "$s: dump failed"; tail -3 verify/$s.err; continue; }
  python3 tools/verify.py verify/$s.json --report verify/report_$s.md >/dev/null 2>>verify/$s.err || echo "$s: verify error"
  echo "$s: $(sed -n 3p verify/report_$s.md)"
done
