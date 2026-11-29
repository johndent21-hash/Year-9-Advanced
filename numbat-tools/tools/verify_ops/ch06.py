import re
def rowtxt(a):
    return [(a['statements'][r['s']], a['reasons'][r['r']]) for r in a['rows']]
def ok_rows(a, expect):
    got = rowtxt(a)
    if len(got) != len(expect): return False, f'rows {len(got)}'
    for (st, re_), (es, er) in zip(got, expect):
        if st != es or re_ != er: return False, f'row {st}|{re_} vs {es}|{er}'
    # distractor statements must differ from every model statement
    if len(set(a['statements'])) != len(a['statements']): return False, 'dup statements'
    return True, ''
def A(p, q, r): return f'∠{p}{q}{r}'
def chainExt(q, m, a):
    A0, B0, C0, D0 = m['L']; c = 180 - m['a'] - m['b']
    ok, why = ok_rows(a, [(f'{A(A0,C0,B0)} = {c}°', 'angle sum of a triangle is 180°'), (f'{A(A0,C0,D0)} = {m["a"] + m["b"]}°', 'angles on a straight line add to 180°')])
    # the exterior-angle reason must not be offered (it would also justify row 2)
    if any('exterior angle' in r for r in a['reasons']): return False, 'ambiguous reason offered'
    return ok, why
OPS['chainExt'] = chainExt
def chainIso(q, m, a):
    A0, B0, C0 = m['L']; b = (180 - m['a']) / 2
    if b != int(b): return False, 'non-integer'
    return ok_rows(a, [(f'{A(A0,B0,C0)} = {A(A0,C0,B0)}', 'base angles of an isosceles triangle are equal'), (f'{A(A0,B0,C0)} = {int(b)}°', 'angle sum of a triangle is 180°')])
OPS['chainIso'] = chainIso
def chainPgram(q, m, a):
    A0, B0, C0, D0 = m['L']
    return ok_rows(a, [(f'{A(A0,B0,C0)} = {180 - m["a"]}°', 'co-interior angles on parallel lines add to 180°'), (f'{A(B0,C0,D0)} = {m["a"]}°', 'opposite angles of a parallelogram are equal')])
OPS['chainPgram'] = chainPgram
def proofAngleSum(q, m, a):
    A0, B0, C0, D0, E0 = m['L']
    return ok_rows(a, [(f'{A(D0,A0,B0)} = {A(A0,B0,C0)}', 'alternate angles on parallel lines are equal'), (f'{A(E0,A0,C0)} = {A(A0,C0,B0)}', 'alternate angles on parallel lines are equal'), (f'{A(D0,A0,B0)} + {A(B0,A0,C0)} + {A(E0,A0,C0)} = 180°', 'angles on a straight line add to 180°'), (f'{A(A0,B0,C0)} + {A(B0,A0,C0)} + {A(A0,C0,B0)} = 180°', 'from the statements above')])
OPS['proofAngleSum'] = proofAngleSum
def proofExt(q, m, a):
    A0, B0, C0, D0 = m['L']
    return ok_rows(a, [(f'{A(A0,C0,B0)} + {A(A0,C0,D0)} = 180°', 'angles on a straight line add to 180°'), (f'{A(B0,A0,C0)} + {A(A0,B0,C0)} + {A(A0,C0,B0)} = 180°', 'angle sum of a triangle is 180°'), (f'{A(A0,C0,D0)} = {A(B0,A0,C0)} + {A(A0,B0,C0)}', 'from the statements above')])
OPS['proofExt'] = proofExt
def proofQuad(q, m, a):
    A0, B0, C0, D0 = m['L']
    return ok_rows(a, [(f'{A(B0,A0,C0)} + {A(A0,B0,C0)} + {A(B0,C0,A0)} = 180°', 'angle sum of a triangle is 180°'), (f'{A(D0,A0,C0)} + {A(A0,C0,D0)} + {A(C0,D0,A0)} = 180°', 'angle sum of a triangle is 180°'), (f'{A(B0,A0,D0)} = {A(B0,A0,C0)} + {A(D0,A0,C0)} and {A(B0,C0,D0)} = {A(B0,C0,A0)} + {A(A0,C0,D0)}', 'adjacent angles add'), (f'{A(B0,A0,D0)} + {A(A0,B0,C0)} + {A(B0,C0,D0)} + {A(C0,D0,A0)} = 360°', 'from the statements above')])
OPS['proofQuad'] = proofQuad
NAMES = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon', 9: 'nonagon', 10: 'decagon', 11: 'undecagon', 12: 'dodecagon'}
def opt(a): return re.sub(r'<[^>]+>', '', a['options'][a['correct']])
OPS['pname'] = lambda q, m, a: (opt(a) == NAMES[m['n']], 'pname')
OPS['psides'] = lambda q, m, a: (a['value'] == m['n'], 'psides')
OPS['psum'] = lambda q, m, a: (a['value'] == (m['n'] - 2) * 180 and str(m['n']) in q['plain'], 'psum')
OPS['pnfrom'] = lambda q, m, a: ((a['value'] - 2) * 180 == m['S'], 'pnfrom')
OPS['preg'] = lambda q, m, a: (abs(a['value'] - (m['n'] - 2) * 180 / m['n']) < 1e-9, 'preg')
OPS['pmiss'] = lambda q, m, a: (a['value'] == (m['n'] - 2) * 180 - sum(m['as']) and all(f'{x}°' in (q['diagram'] or '') for x in m['as']), 'pmiss')
OPS['pregn'] = lambda q, m, a: (abs((a['value'] - 2) * 180 / a['value'] - m['e']) < 1e-9, 'pregn')
def palg(q, m, a):
    x = a['value']; angs = [c * x + d for c, d in zip(m['cs'], m['ds'])]
    return sum(angs) == (m['n'] - 2) * 180 and all(0 < t < 180 for t in angs), 'palg'
OPS['palg'] = palg
SYMT = {'equilateral triangle': (3, 3), 'square': (4, 4), 'rectangle': (2, 2), 'rhombus': (2, 2), 'parallelogram': (0, 2), 'kite': (1, 1), 'isosceles trapezium': (1, 1), 'regular pentagon': (5, 5), 'regular hexagon': (6, 6), 'regular octagon': (8, 8), 'isosceles triangle': (1, 1), 'scalene triangle': (0, 1)}
LETT = {'H': (2, 2), 'N': (0, 2), 'S': (0, 2), 'X': (2, 2), 'Z': (0, 2), 'A': (1, 1), 'E': (1, 1), 'M': (1, 1), 'T': (1, 1), 'I': (2, 2), 'B': (1, 1), 'F': (0, 1), 'K': (1, 1), 'U': (1, 1), 'C': (1, 1), 'D': (1, 1), 'O': (2, 2)}
OPS['symax'] = lambda q, m, a: (a['value'] == SYMT[m['nm']][0], 'symax')
OPS['symrot'] = lambda q, m, a: (a['value'] == SYMT[m['nm']][1], 'symrot')
OPS['letax'] = lambda q, m, a: (a['value'] == LETT[m['c']][0], 'letax')
OPS['letrot'] = lambda q, m, a: (a['value'] == LETT[m['c']][1], 'letrot')
OPS['symreg'] = lambda q, m, a: (abs(a['value'] - (360 / m['n'] if m['q'] == 'ang' else m['n'])) < 1e-9, 'symreg')
def T(p, k):
    x, y = p
    return {'rx': (x, -y), 'ry': (-x, y), 'r90c': (y, -x), 'r90a': (-y, x), 'r180': (-x, -y)}[k]
def tf(q, m, a):
    p = tuple(m['P'])
    for s in m['seq']:
        p = (p[0] + s[1], p[1] + s[2]) if s[0] == 'tl' else T(p, s[0])
    return (a['x'], a['y']) == p and f"P({m['P'][0]}, {m['P'][1]})".replace('-', '−') in q['plain'], f'{p}'
OPS['tform'] = tf
NM = {'rx': 'Reflection in the x-axis', 'ry': 'Reflection in the y-axis', 'r90c': 'Rotation of 90° clockwise about O', 'r90a': 'Rotation of 90° anticlockwise about O', 'r180': 'Rotation of 180° about O'}
def tfwhich(q, m, a):
    img = [T(p, m['k']) for p in m['tri']]
    others = [k for k in NM if k != m['k'] and [T(p, k) for p in m['tri']] == img]
    return opt(a) == NM[m['k']] and not others, 'tfwhich'
OPS['tfwhich'] = tfwhich
OPS['ppshare'] = lambda q, m, a: (abs(a['value'] - (360 - 2 * (m['n'] - 2) * 180 / m['n'])) < 1e-9, 'share')
OPS['euler'] = lambda q, m, a: (m['v'] - m['e'] + a['value'] == 2, 'euler')
OPS['diag'] = lambda q, m, a: (a['value'] == m['n'] * (m['n'] - 3) // 2, 'diag')
OPS['extmiss'] = lambda q, m, a: (a['value'] == 360 - sum(m['es']), 'extmiss')
OPS['extreg'] = lambda q, m, a: (abs(a['value'] - 360 / m['n']) < 1e-9, 'extreg')
OPS['extint'] = lambda q, m, a: (abs(a['value'] - (180 - 360 / m['n'])) < 1e-9, 'extint')
OPS['extn'] = lambda q, m, a: (abs(a['value'] * m['e'] - 360) < 1e-9, 'extn')
def extalg(q, m, a):
    x = a['value']; angs = [c * x + d for c, d in zip(m['cs'], m['ds'])]
    return sum(angs) == 360 and all(0 < t < 180 for t in angs), 'extalg'
OPS['extalg'] = extalg
OPS['extcan'] = lambda q, m, a: ((opt(a) == 'Yes') == (360 % (180 - m['e']) == 0), 'extcan')
def psumreg(q, m, a):
    n = m['S'] // 180 + 2; v = (n - 2) * 180 / n
    return abs(a['value'] - v) < 1e-9 and (a.get('dp') == 1 or v * 10 == int(v * 10)), 'psumreg'
OPS['psumreg'] = psumreg
OPS['diagn'] = lambda q, m, a: (a['value'] * (a['value'] - 3) // 2 == m['d'], 'diagn')
import math as _m
def _polys(svg):
    return [[tuple(map(float, p.split(','))) for p in m_.group(1).split()] for m_ in re.finditer(r'<polygon class="sh[^"]*" points="([^"]+)"', svg or '')]
def _ang(P, i):
    A, B, C = P[i], P[(i + 1) % 3], P[(i + 2) % 3]
    u = (B[0] - A[0], B[1] - A[1]); v = (C[0] - A[0], C[1] - A[1])
    return _m.degrees(_m.acos((u[0] * v[0] + u[1] * v[1]) / (_m.hypot(*u) * _m.hypot(*v))))
_ce = OPS['chainExt']
def chainExt_dg(q, m, a):
    ok, why = _ce(q, m, a)
    P = _polys(q['diagram'])[0]
    if abs(_ang(P, 0) - m['a']) > 1 or abs(_ang(P, 1) - m['b']) > 1: return False, f'angles drawn {_ang(P,0):.0f},{_ang(P,1):.0f} vs {m["a"]},{m["b"]}'
    return ok, why
OPS['chainExt'] = chainExt_dg
_ci = OPS['chainIso']
def chainIso_dg(q, m, a):
    ok, why = _ci(q, m, a)
    P = _polys(q['diagram'])[0]
    if abs(_ang(P, 0) - m['a']) > 1 or abs(_ang(P, 1) - _ang(P, 2)) > 0.5: return False, 'iso drawn wrong'
    return ok, why
OPS['chainIso'] = chainIso_dg
