#!/usr/bin/env python3
"""Extract NESA Stage 5 focus areas -> content groups -> content items, outcomes (with Path labels).
Resolves linked math components anywhere in __NEXT_DATA__ (MathML -> plain text).
Usage: nesa_extract.py <dir with fa*.html> <out.json>"""
import re, json, sys, glob, os, html
d_in, out = sys.argv[1], sys.argv[2]

def mathml_to_text(m):
    m = re.sub(r'<msup>\s*<mrow>(.*?)</mrow>\s*<mrow>(.*?)</mrow>\s*</msup>', lambda g: mathml_to_text(g.group(1)) + '^' + mathml_to_text(g.group(2)), m, flags=re.S)
    m = re.sub(r'<msup>(.*?)</msup>', lambda g: '^'.join(re.findall(r'>([^<]+)<', g.group(1))), m, flags=re.S)
    m = re.sub(r'<mfrac>\s*<mrow>(.*?)</mrow>\s*<mrow>(.*?)</mrow>\s*</mfrac>', lambda g: '(' + mathml_to_text(g.group(1)) + ')/(' + mathml_to_text(g.group(2)) + ')', m, flags=re.S)
    m = re.sub(r'<msqrt>(.*?)</msqrt>', lambda g: '√(' + mathml_to_text(g.group(1)) + ')', m, flags=re.S)
    return re.sub(r'<[^>]+>', '', m)

def strip(h):
    if not h: return ''
    h = re.sub(r'<math[^>]*>(.*?)</math>', lambda g: mathml_to_text(g.group(1)), h, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def index(o, idx):
    if isinstance(o, dict):
        sy = o.get('system')
        if isinstance(sy, dict) and 'codename' in sy and 'elements' in o:
            idx.setdefault(sy['codename'], o)
        for v in o.values(): index(v, idx)
    elif isinstance(o, list):
        for v in o: index(v, idx)

def resolve(h, idx, depth=0):
    if not h or depth > 4: return h or ''
    def rep(g):
        c = idx.get(g.group(1))
        if not c: return ' [?] '
        e = c['elements']
        v = e.get('content', {}).get('value') or e.get('title', {}).get('value') or ''
        if isinstance(v, list): v = ''
        return ' ' + resolve(v, idx, depth + 1) + ' '
    return re.sub(r'<object[^>]*data-codename="([^"]+)"[^>]*>\s*</object>', rep, h)

res = []
for f in sorted(glob.glob(os.path.join(d_in, 'fa*.html'))):
    code = os.path.basename(f)[:-5]
    s = open(f, encoding='utf8').read()
    d = json.loads(re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', s, re.S).group(1))
    idx = {}; index(d, idx)
    fa = idx[code]; E = fa['elements']
    outs = [{'code': idx[oc]['elements']['code']['value'], 'desc': strip(resolve(idx[oc]['elements']['description']['value'], idx))} for oc in E['outcomes']['value'] if oc in idx]
    groups = []
    for cgc in E['contentgroups']['value']:
        cg = idx.get(cgc)
        if not cg: groups.append({'title': '?' + cgc, 'items': []}); continue
        items = []
        for ci in cg['elements']['content_items']['value']:
            c = idx.get(ci)
            if not c: items.append({'code': ci, 'title': None}); continue
            ce = c['elements']
            t = strip(resolve(ce.get('title', {}).get('value', ''), idx))
            items.append({'code': ci, 'title': t})
        groups.append({'title': cg['elements']['title']['value'], 'code': cg['elements']['code']['value'], 'items': items})
    res.append({'codename': code, 'title': E['title']['value'], 'outcomes': outs, 'groups': groups})
json.dump(res, open(out, 'w'), indent=1, ensure_ascii=False)
print(len(res), 'focus areas;', sum(1 for r in res for g in r['groups'] for i in g['items'] if not i['title']), 'missing items')
