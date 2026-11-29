OPS['ppjobs'] = lambda q, m, a: (abs(a['value'] - abs(m['sal'] - m['rate'] * m['h'] * 52)) < 1e-6, 'jobs')
OPS['ppcomm'] = lambda q, m, a: (abs(a['value'] - (m['goal'] - m['ret']) / (m['c'] / 100)) < 1e-6, 'comm')
OPS['ppleave'] = lambda q, m, a: (abs(a['value'] * 4 * 1.175 - m['tot']) < 0.01, 'leave')
