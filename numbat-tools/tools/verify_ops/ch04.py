import math
D = math.pi / 180
OPS['comp'] = lambda q, m, a: (a['value'] == 90 - m['a'] and f"{m['a']}°" in q['plain'], 'comp')
OPS['plane'] = lambda q, m, a: (abs(a['value'] - m['v'] * m['t'] / 60 * 1000 * math.sin(m['a'] * D)) < 1e-6 and a['dp'] == 0, 'plane')
def twoelev(q, m, a):
    al, be, d = m['al'] * D, m['be'] * D, m['d']
    # solve h/tan(be) - h/tan(al) = d independently
    h = d / (1 / math.tan(be) - 1 / math.tan(al))
    return abs(a['value'] - h) < 1e-6 and a['dp'] == 1 and str(m['d']) in q['plain'], f'{h} vs {a["value"]}'
OPS['twoelev'] = twoelev
