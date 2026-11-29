import math
def vpyr(q, m, a):
    V = m['A'] * m['h'] / 3
    ok = abs(a['value'] - V) < 1e-9
    if a.get('dp') is None and abs(V - round(V)) > 1e-9: ok = False
    return ok, f'{V} vs {a["value"]}'
OPS['vpyr'] = vpyr
OPS['vcone'] = lambda q, m, a: (abs(a['value'] - math.pi * m['r'] ** 2 * m['h'] / 3) < 1e-9 and a['dp'] == m['dp'], 'vcone')
OPS['hpyr'] = lambda q, m, a: (abs(a['value'] - 3 * m['V'] / m['A']) < 1e-9, 'hpyr')
OPS['spyr'] = lambda q, m, a: (abs(a['value'] - math.sqrt(3 * m['V'] / m['h'])) < 1e-9 and a['dp'] == 0, 'spyr')
OPS['rcone'] = lambda q, m, a: (abs(a['value'] - math.sqrt(3 * m['V'] / (math.pi * m['h']))) < 1e-9 and a['dp'] == 1, 'rcone')
OPS['const3'] = lambda q, m, a: (a['value'] == 3, 'c3')
OPS['pour'] = lambda q, m, a: (abs(a['value'] - (m['r'] ** 2 * m['h'] / 3) / m['R'] ** 2) < 1e-9, 'pour')
OPS['carve'] = lambda q, m, a: (abs(a['value'] - 2 * m['a'] ** 2 * m['h'] / 3) < 1e-9, 'carve')
