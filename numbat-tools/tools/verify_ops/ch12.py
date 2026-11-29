from fractions import Fraction as Fr
def evn(c, k):
    a, b, o, n = c
    return {'and': b, 'or': a + b + o, 'notA': o + n, 'xor': a + o, 'onlyA': a, 'neither': n}[k]
def venn(q, m, a):
    n = evn(m['c'], m['ev']); T = sum(m['c'])
    ok = a['value'] == n if m['q'] == 'n' else Fr(a['n'], a['d']) == Fr(n, T)
    # every count must be printed in the diagram
    d = q['diagram'] or ''
    return ok and all(f'>{x}<' in d for x in m['c']), f'{n}'
OPS['venn'] = venn
def vennc(q, m, a):
    a_, b, o, n = m['c']; den = a_ + b if m['g'] == 'A' else b + o
    return Fr(a['n'], a['d']) == Fr(b, den), 'vennc'
OPS['vennc'] = vennc
OPS['venncomp'] = lambda q, m, a: (a['value'] == m['T'] - (m['nA'] + m['nB'] - m['both']), 'vcomp')
def atleast(q, m, a):
    p0 = Fr(m['qn'], m['qd']) ** m['n']
    return Fr(a['n'], a['d']) == 1 - p0, 'atleast'
OPS['atleast'] = atleast
OPS['same2'] = lambda q, m, a: (Fr(a['n'], a['d']) == Fr(m['r'], m['r'] + m['b']) * Fr(m['r'] - 1, m['r'] + m['b'] - 1) + Fr(m['b'], m['r'] + m['b']) * Fr(m['b'] - 1, m['r'] + m['b'] - 1), 'same2')
def ppcond(q, m, a):
    both = m['nA'] + m['nB'] + m['nei'] - m['T']
    return Fr(a['n'], a['d']) == Fr(both, m['nB']) and 0 < both <= min(m['nA'], m['nB']), 'cond'
OPS['ppcond'] = ppcond
