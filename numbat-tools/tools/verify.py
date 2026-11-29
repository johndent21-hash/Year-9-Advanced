#!/usr/bin/env python3
"""Independent verification of generated Numbat questions.

Usage: verify.py DUMP.json [--report OUT.md] [--min-variety 30]

For each skill/level: recompute every answer from the question's own numbers
(meta.op handlers, sympy), check the prompt really contains those numbers,
multiple-choice integrity, rounding, clean output, variety and the marker
acceptance results recorded by dump_q.js. Questions produced by unchanged
Standard generators (no meta.op) get every check except recomputation.
"""
import json, sys, re, math, argparse, collections
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication, split_symbols_custom, convert_xor
sys.setrecursionlimit(10000)
TR = standard_transformations + (split_symbols_custom(lambda n: len(n) > 1 and n not in ('sqrt', 'pi', 'real_root')), implicit_multiplication, convert_xor)
ap = argparse.ArgumentParser(); ap.add_argument('dump'); ap.add_argument('--report'); ap.add_argument('--min-variety', type=int, default=30)
ap.add_argument('--skills', default=None)
A = ap.parse_args()
D = json.load(open(A.dump))

def P(s, ev=True):
    s = str(s).replace('−', '-').replace('×', '*').replace('÷', '/').replace('√', 'sqrt').replace('∛', 'cbrt').replace('π', '(pi)')
    s = re.sub(r'cbrt\s*\(([^()]*)\)', r'real_root(\1,3)', s)
    s = re.sub(r'cbrt\s*(\d+)', r'real_root(\1,3)', s)
    s = re.sub(r'sqrt\s*(\d+)', r'sqrt(\1)', s)
    s = re.sub(r'(?<![A-Za-z_])pi(?![A-Za-z_])', '(pi)', s) if '(pi)' not in s else s
    s = re.sub(r'(?<![A-Za-z_])([a-z]{2,})(?![A-Za-z_])', lambda m: m.group(1) if m.group(1) in ('pi', 'sqrt', 'real_root') else ('*'.join(m.group(1))), s)
    return parse_expr(s, transformations=TR, evaluate=ev, local_dict={'real_root': sp.real_root, 'sqrt': sp.sqrt, 'pi': sp.pi, 'E': sp.Symbol('E'), 'S': sp.Symbol('S'), 'N': sp.Symbol('N'), 'I': sp.Symbol('I'), 'Q': sp.Symbol('Q'), 'O': sp.Symbol('O')})
def eq(a, b): return sp.simplify(sp.nsimplify(a) - sp.nsimplify(b)) == 0 if not (isinstance(a, sp.Basic) or isinstance(b, sp.Basic)) else sp.simplify(a - b) == 0
def num(a):
    a = (a or {})
    return a.get('value')
def norm(s): return re.sub(r'\s+', '', str(s)).replace('−', '-').replace('×', '*')
def rnd(v, d): return math.copysign(round(abs(v) * 10**d + 1e-9) / 10**d, v) if d is not None else v

def is_expanded(e):
    e = sp.sympify(e)
    return sp.expand(e) == e and not any(isinstance(x, sp.Add) for x in sp.Mul.make_args(e) if isinstance(e, sp.Mul))

def mul_args(e):
    if isinstance(e, sp.Mul): return [x for a in e.args for x in mul_args(a)]
    return [e]
def factor_ok(qexpr, ansexpr):
    q = P(qexpr); a = P(ansexpr); araw = P(ansexpr, False)
    if sp.expand(q - a) != 0: return False, 'not equal'
    syms = sorted(q.free_symbols, key=str)
    if not syms: return True, ''
    c, fl = sp.factor_list(q)
    want = sum(m for f, m in fl if sp.Poly(f, *syms).total_degree() > 0)
    got = 0; content = 1
    for f in mul_args(araw):
        if f == -1 or (f.is_Number): content *= f; continue
        base, ex = (f.base, int(f.exp)) if isinstance(f, sp.Pow) and f.exp.is_Integer else (f, 1)
        if base.free_symbols:
            pf = sp.Poly(base, *syms)
            if pf.total_degree() > 0:
                if abs(pf.content()) != 1 and any(abs(x) != 1 for x in pf.coeffs()):
                    if sp.gcd_list([int(x) for x in pf.coeffs()]) != 1: return False, f'bracket {base} has common factor'
                got += ex
        else:
            content *= base ** ex
    if got != want: return False, f'factors {got} vs {want}'
    return True, ''

def plain_has(plain, q):
    return norm(q) in norm(plain)
def word_ok(q, m):
    return all(str(x) in q['plain'] for x in m.get('nums', []))

OPS = {}
def op(name):
    def d(f): OPS[name] = f; return f
    return d

@op('expand')
def _(q, m, a):
    if a['kind'] == 'mc':
        exp = sp.expand(P(m['q']))
        ok = [i for i, o in enumerate(a['options']) if sp.expand(P(re.sub(r'<[^>]+>', '', o.replace('<sup>', '^').replace('</sup>', ''))) - exp) == 0]
        return ok == [a['correct']], f'mc correct {ok}'
    e = P(a['expr']); want = sp.expand(P(m['q']))
    if sp.expand(e - want) != 0: return False, f'{a["expr"]} != expand({m["q"]})'
    if e != sp.expand(e): return False, 'answer not expanded'
    if m.get('word'): return word_ok(q, m), 'word numbers missing'
    return plain_has(q['plain'], m['q']), 'prompt lacks q'

@op('factor')
def _(q, m, a):
    ok, why = factor_ok(m['q'], a['expr'])
    if not ok: return False, why
    if m.get('word'): return word_ok(q, m), 'word numbers missing'
    return plain_has(q['plain'], m['q']), 'prompt lacks q'

@op('eval')
def _(q, m, a):
    v = sp.nsimplify(P(m['q']))
    return abs(float(v) - float(a['value'])) < 1e-9, f'{m["q"]}={v} vs {a["value"]}'

@op('ratsimp')
def _(q, m, a):
    e = P(a['expr']); want = P(m['q'])
    if sp.simplify(e - want) != 0: return False, 'not equal'
    n, d = sp.fraction(sp.together(e))
    g = sp.gcd(sp.expand(n), sp.expand(d))
    if g.free_symbols: return False, f'not lowest terms (gcd {g})'
    if a.get('form') == 'ratDeg':
        syms = list(e.free_symbols)
        dn = sp.Poly(sp.expand(n), *syms).total_degree() if syms else 0
        dd = sp.Poly(sp.expand(d), *syms).total_degree() if syms else 0
        if dn != a.get('nd', 0) or dd != a.get('dd', 0): return False, f'degrees {dn},{dd} vs {a.get("nd")},{a.get("dd")}'
    return True, ''

@op('div')
def _(q, m, a): return sp.expand(P(m['q']) / m['k'] - P(a['expr'])) == 0 and plain_has(q['plain'], m['q']), 'div'
@op('rectw')
def _(q, m, a): return sp.expand((P(m['q']) - 2 * P(m['l'])) / 2 - P(a['expr'])) == 0, 'rectw'
@op('tri3')
def _(q, m, a): return sp.expand(P(m['q']) - P(m['a']) - P(m['b']) - P(a['expr'])) == 0, 'tri3'
@op('subtest')
def _(q, m, a):
    x = sp.Symbol(m['v']); l = P(m['lhs']).subs(x, m['x']); r = P(m['rhs']).subs(x, m['x'])
    ok = (l == r); txt = re.sub(r'<[^>]+>', '', a['options'][a['correct']])
    return (txt == 'Correct') == ok and ok == m['ok'], f'{l} vs {r}'
@op('twonum')
def _(q, m, a):
    v = a['values']; return len(v) == 2 and v[0] * v[1] == m['prod'] and v[0] + v[1] == m['sum'] and str(m['prod']).replace('-', '') in q['plain'], 'twonum'
@op('blankmid')
def _(q, m, a):
    e = sp.expand(P(m['q'])); x = list(e.free_symbols)[0]
    return sp.expand(e.coeff(x, 1) * x - P(a['expr'])) == 0, 'mid'
@op('avg')
def _(q, m, a): return sp.expand(sum(P(t) for t in m['terms']) / len(m['terms']) - P(a['expr'])) == 0, 'avg'
@op('simpeq')
def _(q, m, a): return sp.simplify(P(m['q']) - P(a['expr'])) == 0, 'simpeq'

# chapter-specific op modules register more handlers
import importlib.util, glob, os
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verify_ops', '*.py'))):
    spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f); mod = importlib.util.module_from_spec(spec)
    mod.OPS = OPS; mod.P = P; mod.sp = sp; mod.plain_has = plain_has; mod.norm = norm; mod.factor_ok = factor_ok; mod.rnd = rnd
    spec.loader.exec_module(mod)

BAD_TXT = [(r'(?<![\w.])−0(?![.\d])', '−0'), (r'NaN', 'NaN'), (r'undefined', 'undefined'), (r'Infinity', 'Infinity'), (r'\d\.\d*[1-9]0{6,}[1-9]|\d\.\d*9{7,}', 'float junk'), (r'\[object', 'object'), (r'(?<=[\s(])-(?=\d)', 'hyphen-minus'), (r'\bnull\b', 'null')]
def clean_issues(txt):
    out = []
    for pat, name in BAD_TXT:
        if re.search(pat, txt): out.append(name)
    return out

def opt_plain(o):
    o = re.sub(r'<span class="fn">([\s\S]*?)</span><span class="fd">([\s\S]*?)</span>', r'((\1)/(\2))', o)
    o = re.sub(r'<span class="sqrt">(?:<sup class="root-idx">3</sup>)?<span class="rs">√</span><span class="rad">([\s\S]*?)</span></span>', r'√(\1)', o)
    return re.sub(r'<[^>]+>', '', o.replace('<sup>', '^(').replace('</sup>', ')')).strip()
def mc_issues(a, prompt=''):
    if any('class="rec"' in o for o in a['options']):
        return ['duplicate option html'] if len(set(a['options'])) != len(a['options']) else []
    opts = [opt_plain(o) for o in a['options']]
    form_q = bool(re.search(r'complete|fully|simplest|lowest terms|without|which form|best|precis|accura|significant', prompt, re.I))
    iss = []
    if len(set(opts)) != len(opts): iss.append('duplicate option text')
    if not (0 <= a['correct'] < len(opts)): iss.append('correct index out of range')
    # value-equality between options (numbers, surds, algebra)
    vals = []
    for o in opts:
        try:
            s = o.replace(' ', '').replace('°', '').replace('$', '').replace('%', '').replace('cm', '').replace(',', '')
            if ',' not in o and not re.search(r'[A-Za-z]{3,}', o) and re.fullmatch(r'[-−\d.+*/^()a-zA-Z√∛π×÷]+', s) and len(s) < 60 and not re.fullmatch(r'[A-Za-z]+', s):
                vals.append(P(s))
            else: vals.append(None)
        except Exception: vals.append(None)
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            if vals[i] is not None and vals[j] is not None:
                try:
                    if sp.simplify(vals[i] - vals[j]) == 0 and not form_q: iss.append(f'options equal in value: {opts[i]} = {opts[j]}')
                except Exception: pass
    return iss

R = collections.OrderedDict(); fails = []; stats = collections.Counter()
only = set(A.skills.split(',')) if A.skills else None
for sid, S in D.items():
    if only and sid not in only: continue
    for L, arr in S['levels'].items():
        key = f'{sid} L{L}'; r = R.setdefault(key, collections.Counter()); prompts = set()
        for q in arr:
            r['n'] += 1
            if 'error' in q: r['gen_error'] += 1; fails.append((key, 'generator error', q['error'])); continue
            prompts.add(q['plain'] + '|' + str(hash(q.get('diagram') or '')))
            a = q['answer']; m = q.get('meta') or {}
            # recomputation
            if m.get('op'):
                r['recomputed'] += 1
                h = OPS.get(m['op'])
                if not h: r['no_handler'] += 1; fails.append((key, 'no handler', m['op']))
                else:
                    try: ok, why = h(q, m, a)
                    except Exception as e: ok, why = False, f'handler exception {e}'
                    if not ok: r['mismatch'] += 1; fails.append((key, 'MISMATCH ' + why, q['plain'][:160]))
            else: r['std_delegated'] += 1
            # marker acceptance
            for v, res in q.get('accept', []):
                if not (res.get('correct') and not res.get('invalid')): r['accept_fail'] += 1; fails.append((key, f'marker rejected correct "{v}" -> {res}', q['plain'][:120]))
            for v, res in q.get('reject', []):
                if res.get('correct'): r['reject_fail'] += 1; fails.append((key, f'marker accepted wrong "{v}"', q['plain'][:120]))
            # MC
            if a['kind'] == 'mc':
                for i in mc_issues(a, q['plain']): r['mc_issue'] += 1; fails.append((key, 'MC ' + i, q['plain'][:100]))
            # rounding
            if a['kind'] == 'num' and a.get('dp') is not None:
                x = abs(a['value']) * 10 ** a['dp']
                if abs(x - math.floor(x) - 0.5) < 1e-7: r['round_edge'] += 1; fails.append((key, 'answer on .5 rounding edge', q['plain'][:100]))
                if not re.search(r'decimal place|nearest|significant|d\.p\.|correct to|round|cents|whole number|minute|degree|\$', q['plain'] + ' ' + (q.get('suffix') or ''), re.I):
                    r['round_unstated'] += 1; fails.append((key, 'rounding not stated', q['plain'][:120]))
            # clean output
            txt = q['plain'] + ' ' + ' '.join(q.get('plainSteps') or []) + ' ' + (q.get('shown') or '')
            for iss in clean_issues(txt): r['clean_' + iss] += 1; fails.append((key, 'clean: ' + iss, txt[:160]))
            # steps end with answer
            if not q.get('steps'): r['no_steps'] += 1; fails.append((key, 'no steps', q['plain'][:80]))
            elif m.get('op') and a['kind'] in ('expr', 'num', 'frac'):
                last = re.sub(r'[()]', '', norm(q['plainSteps'][-1]))
                if a['kind'] == 'expr': want = norm(re.sub(r'<[^>]+>', '', a.get('showText') or a['expr'])).replace('*', '').replace('sqrt', '√').replace('cbrt', '∛'); want = re.sub(r'[()]', '', want)
                elif a['kind'] == 'num': want = None
                else: want = None
                if want and want.replace('-', '−').replace('−', '-') not in last.replace('−', '-').replace('×', ''):
                    try:
                        tail = re.split(r'=', q['plainSteps'][-1])[-1].replace('[', '(').replace(']', ')').replace(':', ' ').split('  ')[-1]
                        tail = re.sub(r'^.*?:\s*', '', tail)
                        ok_tail = sp.simplify(P(tail.replace('×', '*')) - P(a['expr'])) == 0
                    except Exception: ok_tail = False
                    if not ok_tail: r['steps_end'] += 1; fails.append((key, 'last step does not show the answer', q['plainSteps'][-1][:100] + ' || ' + a.get('expr', '')))
        r['distinct'] = len(prompts)
        if len(prompts) < A.min_variety and r['n'] >= 300: fails.append((key, f'low variety {len(prompts)}', ''))

lines = ['| skill / level | n | recomputed | std | mismatch | marker fails | MC issues | distinct |', '|---|---|---|---|---|---|---|---|']
for k, r in R.items():
    lines.append(f"| {k} | {r['n']} | {r['recomputed']} | {r['std_delegated']} | {r['mismatch']} | {r['accept_fail'] + r['reject_fail']} | {r['mc_issue']} | {r['distinct']} |")
tot = collections.Counter()
for r in R.values(): tot.update(r)
summary = f"levels {len(R)}; questions {tot['n']}; recomputed {tot['recomputed']}; std-delegated {tot['std_delegated']}; mismatches {tot['mismatch']}; gen errors {tot['gen_error']}; marker fails {tot['accept_fail'] + tot['reject_fail']}; MC issues {tot['mc_issue']}; rounding {tot['round_edge'] + tot['round_unstated']}; steps-end {tot['steps_end']}; clean {sum(v for k, v in tot.items() if k.startswith('clean_'))}; low-variety levels {sum(1 for r in R.values() if r['distinct'] < A.min_variety and r['n'] >= 300)}"
print(summary)
agg = collections.Counter((x[0].split(' L')[0], x[1][:70]) for x in fails)
for (k, why), c in agg.most_common(60): print(f'  {c:4d}  {k}: {why}')
ex = {}
for k, why, s in fails:
    kk = (k.split(' L')[0], why[:40])
    if kk not in ex: ex[kk] = (k, why, s)
for kk, (k, why, s) in list(ex.items())[:40]: print('   e.g.', k, '|', why[:150], '|', s[:150])
if A.report:
    open(A.report, 'w').write('# Verification report\n\n' + summary + '\n\n' + '\n'.join(lines) + '\n')
