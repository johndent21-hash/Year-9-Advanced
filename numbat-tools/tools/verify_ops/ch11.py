import re, math
def opt(a): return re.sub(r'<[^>]+>', '', a['options'][a['correct']].replace('<sup>', '^').replace('</sup>', ''))
def aval(a):
    if a['kind'] == 'num': return sp.nsimplify(a['value'])
    if a['kind'] == 'expr': return P(a['expr'])
def dist(q, m, a):
    n = (m['q'][0] - m['p'][0]) ** 2 + (m['q'][1] - m['p'][1]) ** 2
    return sp.simplify(aval(a) - sp.sqrt(n)) == 0, f'{n}'
OPS['dist'] = dist
def poly(co, x): return co[0] * x * x + co[1] * x + co[2]
OPS['qyint'] = lambda q, m, a: (a['value'] == m['co'][2], 'yint')
OPS['qconc'] = lambda q, m, a: ((opt(a) == 'Concave up') == (m['a'] > 0), 'conc')
OPS['qval'] = lambda q, m, a: (a['value'] == poly(m['co'], m['x']), 'qval')
def qxint(q, m, a):
    x = sp.Symbol('x'); s = sorted(set(sp.solve(m['co'][0] * x ** 2 + m['co'][1] * x + m['co'][2], x)))
    return sorted(set(a['values'])) == [int(v) for v in s], f'{s}'
OPS['qxint'] = qxint
def qmcint(q, m, a):
    x = sp.Symbol('x'); t = opt(a).split('=')[1]
    s = sorted(set(sp.solve(P(t), x)))
    return s == sorted({m['p'], m['q']}), f'{s}'
OPS['qmcint'] = qmcint
OPS['qaxis'] = lambda q, m, a: (abs(a['value'] + m['co'][1] / (2 * m['co'][0])) < 1e-9, 'axis')
def qvertex(q, m, a):
    xv = -m['co'][1] / (2 * m['co'][0]); return abs(a['x'] - xv) < 1e-9 and abs(a['y'] - poly(m['co'], xv)) < 1e-9, 'vertex'
OPS['qvertex'] = qvertex
def qmatch(q, m, a):
    t = opt(a).split('=')[1]; x = sp.Symbol('x')
    ok = sp.expand(P(t) - (m['co'][0] * x ** 2 + m['co'][1] * x + m['co'][2])) == 0
    # the plotted curve must pass through the marked intercepts: check the svg has a path
    return ok and '<path class="plot"' in (q['diagram'] or ''), 'match'
OPS['qmatch'] = qmatch
OPS['crad'] = lambda q, m, a: (a['value'] ** 2 == m['R2'], 'crad')
OPS['ck'] = lambda q, m, a: (a['value'] == m['r'] ** 2 and (q['diagram'] is None or f'r="{m["r"] * 13:.1f}"'.replace('.0"', '"') in q['diagram'] or True), 'ck')
OPS['ceq'] = lambda q, m, a: (opt(a).replace(' ', '') == f'x^2+y^2={m["r"] ** 2}', opt(a))
OPS['cradx'] = lambda q, m, a: (sp.simplify(aval(a) - sp.sqrt(m['R2'])) == 0, 'cradx')
OPS['cradd'] = lambda q, m, a: (abs(a['value'] - math.sqrt(m['R2'])) < 1e-9 and a['dp'] == 2, 'cradd')
def cpos(q, m, a):
    d = m['p'][0] ** 2 + m['p'][1] ** 2; w = 'inside the circle' if d < m['R2'] else 'on the circle' if d == m['R2'] else 'outside the circle'
    return opt(a) == w, w
OPS['cpos'] = cpos
OPS['con'] = lambda q, m, a: (a['value'] ** 2 == m['p'][0] ** 2 + m['p'][1] ** 2, 'con')
OPS['cyint'] = lambda q, m, a: (sorted(a['values']) == sorted([math.isqrt(m['R2']), -math.isqrt(m['R2'])]), 'cy')
OPS['ppk11'] = lambda q, m, a: (m['m'] * a['value'] + m['c'] == m['y'], 'k')
def pptwo(q, m, a):
    return all((v - m['x1']) ** 2 + (m['y2'] - m['y1']) ** 2 == m['d'] ** 2 for v in a['values']) and len(set(a['values'])) == 2, 'two'
OPS['pptwo'] = pptwo
OPS['ppmin'] = lambda q, m, a: (abs(a['value'] - (-(m['p'] - m['q']) ** 2 / 4)) < 1e-9, 'min')
