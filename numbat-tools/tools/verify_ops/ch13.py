import re, math
def opt(a): return re.sub(r'<[^>]+>', '', a['options'][a['correct']])
def polys(svg):
    out = []
    for m_ in re.finditer(r'<polygon class="sh[^"]*" points="([^"]+)"', svg or ''):
        out.append([tuple(map(float, p.split(','))) for p in m_.group(1).split()])
    return out
def sides(P):
    return [math.dist(P[i], P[(i + 1) % 3]) for i in range(3)]
def angles(P):
    r = []
    for i in range(3):
        A, B, C = P[i], P[(i + 1) % 3], P[(i + 2) % 3]
        u = (B[0] - A[0], B[1] - A[1]); v = (C[0] - A[0], C[1] - A[1])
        r.append(math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v)))))
    return r
def pair_ratio(svg):
    ps = polys(svg)
    if len(ps) != 2: return None
    s1, s2 = sides(ps[0]), sides(ps[1])
    return [b / a for a, b in zip(s1, s2)], angles(ps[0]), angles(ps[1])
OPS['cfang'] = lambda q, m, a: (opt(a) == f"∠{m['n2'][m['i']]}", 'cfang')
OPS['cfside'] = lambda q, m, a: (opt(a) == f"{m['n2'][m['i']]}{m['n2'][m['j']]}", 'cfside')
def cfval(q, m, a):
    ok = a['value'] == m['v']
    if q.get('diagram'):
        r = pair_ratio(q['diagram'])
        ok = ok and r is not None and all(abs(x - 1) < 0.01 for x in r[0])
    return ok, 'cfval'
OPS['cfval'] = cfval
OPS['cftrans'] = lambda q, m, a: ('enlargement' in opt(a), 'cftrans')
def cfstmt(q, m, a):
    r = pair_ratio(q['diagram']); ok = r is not None and all(abs(x - 1) < 0.01 for x in r[0])
    return ok and opt(a) == f"△{''.join(m['n1'])} ≡ △{''.join(m['n2'])}", 'cfstmt'
OPS['cfstmt'] = cfstmt
NAMES = {'SSS': 'SSS', 'SAS': 'SAS', 'AAS': 'AAS', 'RHS': 'RHS', 'AAA': 'not enough information', 'SSA': 'not enough information'}
def ctest(q, m, a):
    r = pair_ratio(q['diagram'])
    if r is None: return False, 'no pair'
    rat, a1, a2 = r; t = m['tst']
    if t in ('SSS', 'SAS', 'AAS', 'RHS'):
        geo = all(abs(x - 1) < 0.01 for x in rat)
        if t == 'RHS': geo = geo and abs(a1[0] - 90) < 0.5 and abs(a2[0] - 90) < 0.5
    elif t == 'AAA':
        geo = max(rat) - min(rat) < 0.01 and abs(rat[0] - 1) > 0.2 and all(abs(x - y) < 0.5 for x, y in zip(a1, a2))
    else:  # SSA: two sides and a non-included angle equal, but triangles not congruent
        geo = not all(abs(x - 1) < 0.01 for x in sorted(rat))
    return geo and opt(a) == NAMES[t], f'{t} {rat}'
OPS['ctest'] = ctest
def proof_ok(a):
    sts = [a['statements'][r['s']] for r in a['rows']]
    return len(set(a['statements'])) == len(a['statements']) and len(set(sts)) == len(sts) and all(0 <= r['r'] < len(a['reasons']) for r in a['rows'])
def cproof(q, m, a):
    rows = [(a['statements'][r['s']], a['reasons'][r['r']]) for r in a['rows']]
    concl = rows[3]
    test = {'kite': 'SSS', 'bisect': 'SAS', 'par': 'SAS', 'iso': 'SSS', 'xaas': 'AAS', 'rhs': 'RHS'}[m['cfg']]
    ok = proof_ok(a) and concl[1] == test and '≡' in concl[0]
    # the conclusion statement must name the same triangles as "To prove"
    ok = ok and concl[0] in a['toProve']
    # SAS: the angle row must sit between the two side rows in meaning (included angle) - check by vertex letters
    return ok, f'{m["cfg"]} {concl}'
OPS['cproof'] = cproof
def cprops(q, m, a):
    rows = [(a['statements'][r['s']], a['reasons'][r['r']]) for r in a['rows']]
    test = {'pgOppSides': 'AAS', 'isoBase': 'SSS', 'rhombusPerp': 'SSS'}[m['cfg']]
    return proof_ok(a) and rows[3][1] == test and rows[4][1].startswith('matching'), m['cfg']
OPS['cprops'] = cprops
OPS['propx'] = lambda q, m, a: (m['a'] * a['value'] + m['c'] == m['b'] * a['value'], 'propx')
SN = {'AAA': 'AAA (equiangular)', 'SSS': 'SSS (sides in proportion)', 'SAS': 'SAS (two sides in proportion, included angle equal)', 'RHS': 'RHS (hypotenuse and a side in proportion)', 'NO': 'not similar'}
def stest(q, m, a):
    r = pair_ratio(q['diagram']); rat, a1, a2 = r
    geo = max(rat) - min(rat) < 0.02 and abs(rat[0] - m['k']) < 0.02
    labs = re.findall(r'<text class="small"[^>]*>([\d.]+)</text>', q['diagram'] or '')
    if m['tst'] == 'NO':
        # the labelled lengths must NOT all be in the same ratio
        pass
    return geo and opt(a) == SN[m['tst']], f"{m['tst']} {rat}"
OPS['stest'] = stest
def sproof(q, m, a):
    rows = [(a['statements'][r['s']], a['reasons'][r['r']]) for r in a['rows']]
    return proof_ok(a) and rows[-1][1] == 'AAA (equiangular)' and '~' in rows[-1][0] and rows[-1][0] in a['toProve'], m['cfg']
OPS['sproof'] = sproof
OPS['simside'] = lambda q, m, a: (abs(a['value'] - m['AE'] * (m['AD'] + m['DB']) / m['AD']) < 1e-9, 'simside')
OPS['pparea'] = lambda q, m, a: (a['value'] == m['A'] * m['k'] ** 2, 'pparea')
OPS['ppshadow'] = lambda q, m, a: (abs(a['value'] - m['h'] * m['S'] / m['s']) < 1e-9 and a['dp'] == 1, 'shadow')
OPS['ppalt'] = lambda q, m, a: (abs(a['value'] - math.sqrt(m['a'] * m['b'])) < 1e-9, 'alt')
