import re
from fractions import Fraction as Fr
def sols(eq, v):
    l, r = eq.split('=')
    x = sp.Symbol(v)
    e = P(l).subs(sp.Symbol(v), x) - P(r).subs(sp.Symbol(v), x)
    return sorted(set(sp.solve(sp.Eq(e, 0), x)), key=lambda z: float(z))
def aset(a):
    if a['kind'] == 'num': return [sp.nsimplify(a['value'])]
    if a['kind'] == 'frac': return [sp.Rational(a['n'], a['d'])]
    if a['kind'] == 'nums': return sorted(set(sp.nsimplify(x) for x in a['values']), key=float)
def solve(q, m, a):
    s = sols(m['eq'], m['v']); g = aset(a)
    ok = len(s) == len(g) and all(sp.simplify(x - y) == 0 for x, y in zip(s, g))
    return ok and plain_has(q['plain'].replace('[', '(').replace(']', ')'), '') , f'{s} vs {g}'
OPS['solve'] = solve
def quadExact(q, m, a):
    n = Fr(m['c'], m['a'])
    assert n.denominator == 1
    k = 1; r = int(n)
    for f in range(int(r ** .5), 1, -1):
        if r % (f * f) == 0: k, r = f, r // (f * f); break
    want = (f'{k}' if k > 1 else '') + f'<span class="sqrt"><span class="rs">√</span><span class="rad">{r}</span></span>'
    txt = a['options'][a['correct']]
    return txt.endswith('= ±' + want) and txt.count('±') == 1, f'{txt} vs {want}'
OPS['quadExact'] = quadExact
def solve3(q, m, a):
    c = Fr(m['c'], m['a']); x = sp.real_root(sp.Rational(c.numerator, c.denominator), 3)
    if a['kind'] == 'num':
        if m.get('dp') is not None: return abs(float(x) - a['value']) < 1e-9 and a['dp'] == m['dp'], 'dp'
        return sp.simplify(x - a['value']) == 0, f'{x}'
    return sp.simplify(P(a['expr']) - x) == 0, f'{x} vs {a["expr"]}'
OPS['solve3'] = solve3
import random
def fparse(f):
    f = f.replace('²', '^2').replace('½', '(1/2)').replace('⅓', '(1/3)')
    return f
def numcheck(f, x, cand):
    l, r = fparse(f).split('=')
    L_, R_, C_ = P(l), P(r), P(cand)
    syms = (L_.free_symbols | R_.free_symbols) - {sp.Symbol(x)}
    X = sp.Symbol(x); good = 0
    for t in range(30):
        vals = {s_: sp.Rational(random.randint(2, 40), random.randint(1, 7)) for s_ in syms}
        xv = C_.subs(vals)
        if not xv.is_real or xv.is_infinite: continue
        d = (L_ - R_).subs(vals).subs(X, xv)
        if abs(complex(sp.N(d))) > 1e-9: return False
        good += 1
        if good >= 5: break
    return good >= 3
def subj(q, m, a):
    return numcheck(m['f'], m['x'], a['expr']), f'{m["f"]} -> {a["expr"]}'
OPS['subj'] = subj
def subjR(q, m, a):
    txt = re.sub(r'<[^>]+>', '', a['options'][a['correct']]).replace(' ', '')
    c = txt.split('=', 1)[1].replace('√', 'sqrt').replace('²', '^2')
    ok = numcheck(m['f'], m['x'], c)
    # every distractor must fail
    bad = []
    for i, o in enumerate(a['options']):
        if i == a['correct']: continue
        t2 = re.sub(r'<[^>]+>', '', o).replace(' ', '').split('=', 1)[1].replace('√', 'sqrt').replace('²', '^2')
        try:
            if numcheck(m['f'], m['x'], t2): bad.append(t2)
        except Exception: pass
    return ok and not bad, f'{ok} {bad}'
OPS['subjR'] = subjR
OPS['rectquad'] = lambda q, m, a: (a['value'] * (a['value'] + m['d']) == m['A'] and a['value'] > 0, 'rq')
OPS['consec'] = lambda q, m, a: (a['value'] * (a['value'] + 1) == m['P'], 'consec')
