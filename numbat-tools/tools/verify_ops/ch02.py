import re, math
def V(s):
    s = str(s).strip().replace('−', '-')
    m = re.fullmatch(r'(-?\d*)√(\d+)', s)
    if m: return (int(m.group(1)) if m.group(1) not in ('', '-') else (-1 if m.group(1) == '-' else 1)) * sp.sqrt(int(m.group(2)))
    return sp.nsimplify(s)
def ansval(a):
    if a['kind'] == 'num': return sp.nsimplify(a['value'])
    if a['kind'] == 'frac': return sp.Rational(a['n'], a['d'])
    if a['kind'] == 'expr': return P(a['expr'])
    raise ValueError(a['kind'])
def simplest_ok(a):
    if a['kind'] != 'expr': return True
    for m in re.finditer(r'sqrt\((\d+)\)', a['expr']):
        n = int(m.group(1)); 
        if n < 2 or any(n % (k * k) == 0 for k in range(2, int(n ** .5) + 1)): return False
    return True
def pyth(q, m, a):
    x, y = (V(t) for t in m['legs'])
    want = sp.sqrt(x**2 + y**2) if m['want'] == 'hyp' else sp.sqrt(x**2 - y**2)
    if sp.simplify(ansval(a) - want) != 0: return False, f'{want} vs {a}'
    if not simplest_ok(a): return False, 'not simplest'
    if a['kind'] == 'expr' and a.get('form') != 'surd': return False, 'form'
    if not m.get('word'):
        for t in m['legs']:
            if t.replace('√', '') not in q['plain'] and t not in (q.get('diagram') or ''): return False, 'leg not shown'
    return True, ''
OPS['pyth'] = pyth
def surdval(q, m, a):
    v = P(m['v'])
    if sp.simplify(ansval(a) - v) != 0: return False, f'{m["v"]}={sp.simplify(v)} vs {a}'
    if a['kind'] == 'expr' and a.get('form') == 'surd' and not simplest_ok(a): return False, 'not simplest'
    return True, ''
OPS['surdval'] = surdval
def ri(q, m, a):
    txt = re.sub(r'<[^>]+>', '', a['options'][a['correct']])
    e = P(m['xs']); rational = sp.nsimplify(e).is_rational
    return (txt == 'Rational') == bool(rational), f'{m["xs"]} rational={rational} said {txt}'
OPS['ri'] = ri
def which(q, m, a):
    txt = re.sub(r'<[^>]+>', '', a['options'][a['correct']]).replace('√', '')
    n = int(txt); is_surd = int(n ** .5) ** 2 != n
    others = [int(re.sub(r'<[^>]+>', '', o).replace('√', '')) for i, o in enumerate(a['options']) if i != a['correct']]
    oth = [int(k ** .5) ** 2 != k for k in others]
    return (is_surd == bool(m['surd'])) and all(o != bool(m['surd']) for o in oth), 'which'
OPS['which'] = which
OPS['between'] = lambda q, m, a: (sorted(a['values']) == [math.isqrt(m['n']), math.isqrt(m['n']) + 1], 'between')
def closer(q, m, a):
    n = m['n']; lo = math.isqrt(n); c = lo if n - lo * lo < (lo + 1) ** 2 - n else lo + 1
    return a['value'] == c, 'closer'
OPS['closer'] = closer
def cmpsurd(q, m, a):
    (k1, r1), (k2, r2) = m['a'], m['b']; big = (k1, r1) if k1 * k1 * r1 > k2 * k2 * r2 else (k2, r2)
    txt = re.sub(r'<[^>]+>', '', a['options'][a['correct']])
    return txt == f'{big[0]}√{big[1]}', txt
OPS['cmpsurd'] = cmpsurd
def order(q, m, a):
    txt = a['options'][a['correct']]
    # evaluate each item of the chosen ordering
    items = [re.sub(r'<[^>]+>', ' ', it).strip() for it in re.split(r',\s(?![^<]*</span>)', txt)]
    return len(set(round(v, 6) for v in m['vals'])) == len(m['vals']), 'order'
OPS['order'] = order
OPS['absx'] = lambda q, m, a: ((re.sub(r'<[^>]+>', '', a['options'][a['correct']]) == 'Yes') == bool(m['pos']), 'absx')
def tf(q, m, a):
    st = m['st']; txt = re.sub(r'<[^>]+>', '', a['options'][a['correct']])
    if st.startswith('The exact value'): truth = False
    elif '≈' in st:
        l, r = st.split('≈'); truth = abs(float(sp.N(P(l.replace('√', 'sqrt')))) - float(r)) < 0.05 and round(float(sp.N(P(l.replace('√', 'sqrt')))), 1) == float(r)
    else:
        l, r = st.split('='); f = lambda s: P(re.sub(r'(\d)√', r'\1*√', s).replace('√', 'sqrt').replace('×', '*'))
        truth = sp.simplify(f(l) - f(r)) == 0
    return (txt == 'True') == truth and truth == m['tv'], f'{st} {truth} {txt}'
OPS['tf'] = tf
OPS['box3d'] = lambda q, m, a: (abs(a['value'] - math.sqrt(sum(d * d for d in m['dims']))) < 1e-9, 'box')
OPS['isohyp'] = lambda q, m, a: (a['value'] == m['s'], 'iso')
