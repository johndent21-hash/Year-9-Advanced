import re, math
from fractions import Fraction as Fr
def rec_value(I, A, B):
    na, nb = len(A), len(B)
    return Fr(I) + Fr(int(A + B) - (int(A) if A else 0), 10**na * (10**nb - 1))
def dec_of(n, d):
    I = n // d; r = n % d; seen = {}; dig = ''
    while r and r not in seen: seen[r] = len(dig); r *= 10; dig += str(r // d); r %= d
    if not r: return I, dig, ''
    k = seen[r]; return I, dig[:k], dig[k:]
def dot_html(I, A, B):
    b = list(B)
    bh = f'<span class="rec">{b[0]}</span>' if len(b) == 1 else f'<span class="rec">{b[0]}</span>' + ''.join(b[1:-1]) + f'<span class="rec">{b[-1]}</span>'
    return f'{I}.{A}{bh}'
def recdot(q, m, a):
    want = dot_html(m['I'], m['A'], m['B']); ok = a['options'][a['correct']] == want
    # the expanded decimal in the prompt must start with the right digits
    v = rec_value(m['I'], m['A'], m['B']); s = re.search(r'(\d+\.[\d ]+)…', q['plain'])
    pre = s and abs(float(s.group(1).replace(' ', '')) - float(v)) < 1e-5
    # no other option may denote the same value
    dup = sum(1 for o in a['options'] if opt_val(o) == v)
    return ok and pre and dup == 1, f'dot {ok} pre {pre} dup {dup} {a["options"]}'
OPS['recdot'] = recdot
def term(q, m, a):
    d = m['d'] // math.gcd(m['n'], m['d'])
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    txt = re.sub(r'<[^>]+>', '', a['options'][a['correct']])
    return (txt == 'Terminating') == (d == 1), 'term'
OPS['term'] = term
def opt_val(o):
    mm = re.fullmatch(r'(\d+)\.(\d*?)((?:<span class="rec">\d</span>\d*)+)', o)
    if mm:
        dots = re.findall(r'<span class="rec">(\d)</span>', mm.group(3)); body = re.sub(r'<[^>]+>', '', mm.group(3))
        if len(dots) == 1 and len(body) > 1: return None
        if len(dots) == 2 and not mm.group(3).endswith('</span>'): return None
        return rec_value(int(mm.group(1)), mm.group(2), body)
    if re.fullmatch(r'\d+\.\d+', o): return Fr(o)
    return None
def frac2rec(q, m, a):
    I, A, B = dec_of(m['n'], m['d']); ok = a['options'][a['correct']] == dot_html(I, A, B) and rec_value(I, A, B) == Fr(m['n'], m['d'])
    v = Fr(m['n'], m['d']); dup = sum(1 for o in a['options'] if opt_val(o) == v)
    return ok and dup == 1, f'f2r ok {ok} dup {dup} {a["options"]}'
OPS['frac2rec'] = frac2rec
def recfrac(q, m, a):
    v = rec_value(m['I'], m['A'], m['B']); return Fr(a['n'], a['d']) == v, f'{v} vs {a["n"]}/{a["d"]}'
OPS['recfrac'] = recfrac
OPS['ratio3'] = lambda q, m, a: (abs(a['value'] - m['T'] * m['r'][m['i']] / sum(m['r'])) < 1e-9 and str(m['T']).replace(',', '') in q['plain'].replace(' ', ''), 'ratio3')
OPS['pctchain'] = lambda q, m, a: (abs(a['value'] - m['P'] * (1 + m['p'] / 100) * (1 - m['q'] / 100)) < 1e-9, 'pct')
OPS['recsum'] = lambda q, m, a: (Fr(a['n'], a['d']) == Fr(m['a'] + m['b'], 9), 'recsum')
OPS['speeddiff'] = lambda q, m, a: (a['value'] == m['d'] / m['v'] * 60 - m['d'] / m['v2'] * 60 and a.get('dp') == 0, 'speed')
