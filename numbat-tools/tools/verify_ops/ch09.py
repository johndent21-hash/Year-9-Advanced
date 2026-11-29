from fractions import Fraction as Fr
OPS['ppmean2'] = lambda q, m, a: (abs(a['value'] - (m['n1'] * m['m1'] + m['n2'] * m['m2']) / (m['n1'] + m['n2'])) < 1e-9, 'mean2')
def ppk(q, m, a):
    xs = [1, 2, 3, 4, 5]; k = a['value']
    fs = [k if f is None else f for f in m['fs']]
    M = Fr(sum(f * x for f, x in zip(fs, xs)), sum(fs))
    return abs(float(M) - m['M']) < 1e-9 and k > 0 and int(k) == k, f'{M} vs {m["M"]}'
OPS['ppk'] = ppk
def ppout(q, m, a):
    d = m['d']; out = max(d)
    m1 = sum(d) / len(d); m0 = (sum(d) - out) / (len(d) - 1)
    return abs(a['value'] - (m1 - m0)) < 1e-9 and a['dp'] == 1, 'out'
OPS['ppout'] = ppout
