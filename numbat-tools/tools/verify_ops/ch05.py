import re
from fractions import Fraction as Fr
def aval(a):
    if a['kind'] == 'num': return sp.nsimplify(a['value'])
    if a['kind'] == 'frac': return sp.Rational(a['n'], a['d'])
    if a['kind'] == 'expr': return P(a['expr'])
def val(q, m, a):
    v = P(m['q'])
    if m.get('dp') is not None: return abs(float(sp.N(v, 30)) - a['value']) < 1e-9 and a.get('dp') == m['dp'], f'{sp.N(v)} vs {a["value"]}'
    d = sp.simplify(sp.nsimplify(v) - aval(a)) if a['kind'] != 'expr' else sp.simplify(v - aval(a))
    return d == 0, f'{v} vs {a}'
OPS['val'] = val
def pos(e): return e.subs({s: sp.Symbol(str(s), positive=True) for s in e.free_symbols})
def simp(q, m, a):
    d = sp.simplify(pos(P(m['q'])) - pos(aval(a)))
    return d == 0, f'{m["q"]} vs {a.get("expr")}'
OPS['simp'] = simp
OPS['mcroot'] = lambda q, m, a: (f'root-idx">{m["n"]}<' in a['options'][a['correct']], 'mcroot')
OPS['findy'] = lambda q, m, a: (Fr(a['n'], a['d']) == m['p'] + Fr(1, m['n']), 'findy')
OPS['expeq'] = lambda q, m, a: (m['b'] ** (a['value'] + m['a']) == m['rhs'], 'expeq')
def powof(q, m, a):
    o = re.sub(r'<sup>(\d+)</sup>', r'^\1', a['options'][a['correct']]); b, e = o.split('^')
    return int(b) ** int(e) == m['big'] and int(b) == m['B'], 'powof'
OPS['powof'] = powof
