#!/usr/bin/env python3
"""Build Numbat Maths with the Year 9 Advanced layer.

Usage: build.py [--orig DIR] [--out DIR]
Reads DIR/main.html and DIR/v5.html (unwrapped artifact HTML), applies scripted
find/replace patches (each find string must occur exactly once), inserts
src/runtime.js and the nbY9Adv layer (src/adv/*.js, concatenated in name order
inside `function nbY9Adv(T){...}`) before the topic pipeline, adds src/style.css
(+ src/style_v5.css for v5), and writes OUT/main.html, OUT/v5.html plus test
copies OUT/test_main.html, OUT/test_v5.html that expose internals on window.
"""
import sys, os, glob, re, argparse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument('--orig', default=os.path.join(ROOT, 'orig'))
ap.add_argument('--out', default=os.path.join(ROOT, 'build'))
a = ap.parse_args()

def rd(p): return open(p, encoding='utf8').read()
runtime = rd(os.path.join(ROOT, 'src', 'runtime.js'))
layer = '\n'.join(rd(p) for p in sorted(glob.glob(os.path.join(ROOT, 'src', 'adv', '*.js'))))
css = rd(os.path.join(ROOT, 'src', 'style.css'))
css5p = os.path.join(ROOT, 'src', 'style_v5.css')
css5 = rd(css5p) if os.path.exists(css5p) else ''
for name, code in (('runtime', runtime), ('layer', layer)):
    assert '</script' not in code.lower(), name + ' contains </script'

PIPE = 'nbRebuild(p6);nbFixEx();nbStage5(p6);nbTextbook(p6);nbMoreVar(p6);var y6=new Map;for(let e of[...p6,...l6])for(let t of e.skills)y6.set(t.id,{skill:t,topic:e});function b6(e){return y6.get(e)}'
PIPE_NEW = ('\n' + runtime + '\nfunction nbY9Adv(T){\n' + layer + '\n}\n' +
            'nbRebuild(p6);nbFixEx();nbStage5(p6);nbTextbook(p6);nbY9Adv(p6);nbMoreVar(p6);var y6=new Map,y6a=new Map;for(let e of[...p6,...l6])for(let t of e.skills)(e.course===`adv`?y6a:y6).set(t.id,{skill:t,topic:e});function b6(e){return nbCourse()===`adv`?y6a.get(e)??y6.get(e):y6.get(e)??y6a.get(e)}')

P = [
 # topic pipeline: runtime + layer, course-aware skill map
 ('pipe', PIPE, PIPE_NEW),
 # nbMoreVar's id map must keep pointing at the Standard skills
 ('mv', 'function nbMoreVar(T){const S={};for(const t of T)for(const s of t.skills)S[s.id]=s;',
        'function nbMoreVar(T){const S={};for(const t of T)if(t.course!==`adv`)for(const s of t.skills)S[s.id]=s;'),
 # year topic lists follow the Year 9 course
 ('v6', 'function v6(e){return p6.filter(t=>t.year===e)}', 'function v6(e){let r=p6.filter(t=>t.year===e&&nbInCourse(t));return e===9&&nbCourse()===`adv`?nbSortT(r):r}'),
 ('stats', 'o=p6.filter(t=>t.skills.every(t=>e.items[t.id]?.mastered)).length,s=p6.filter(t=>t.skills.some(t=>e.items[t.id])).length',
           'o=p6.filter(nbInCourse).filter(t=>t.skills.every(t=>e.items[t.id]?.mastered)).length,s=p6.filter(nbInCourse).filter(t=>t.skills.some(t=>e.items[t.id])).length'),
 # every page re-renders when the course changes
 ('keyed', 'Try again in a few minutes.`}),e]})', 'Try again in a few minutes.`}),(0,b.jsx)(NbKeyed,{children:e})]})'),
 ('nav', '(0,b.jsx)(x_e,{}),', '(0,b.jsx)(x_e,{}),(0,b.jsx)(NbNavCourse,{}),'),
 # year page: switch + heading
 ('aye_sw', 'e&&l!==e.year&&(0,b.jsxs)(`p`,{className:`text-sm text-muted-foreground`,children:[`You’re looking at Year `',
            'l===9&&(0,b.jsx)(NbCourseSwitch,{}),e&&l!==e.year&&(0,b.jsxs)(`p`,{className:`text-sm text-muted-foreground`,children:[`You’re looking at Year `'),
 ('aye_h', 'children:[`Year `,l,` topics`]', 'children:[`Year `,l,l===9&&nbCourse()===`adv`?` Advanced chapters`:` topics`]'),
 ('k6', '(0,b.jsxs)(`h3`,{className:`font-display text-xl font-semibold`,children:[`Year `,e]})',
        '(0,b.jsxs)(`h3`,{className:`font-display text-xl font-semibold`,children:[`Year `,e,e===9&&nbCourse()===`adv`?` Advanced`:``]})'),
 # teacher pages
 ('vxe', 'children:m6.map(e=>(0,b.jsxs)(`option`,{value:e,children:[`Year `,e]},e))})]}),(0,b.jsxs)(`label`,{className:`grid min-w-56 gap-1',
         'children:m6.map(e=>(0,b.jsxs)(`option`,{value:e,children:[`Year `,e]},e))})]}),t===9&&(0,b.jsx)(NbCourseSwitch,{compact:!0}),(0,b.jsxs)(`label`,{className:`grid min-w-56 gap-1'),
 ('yxe', 'children:m6.map(e=>(0,b.jsx)(`optgroup`,{label:`Year ${e}`,children:v6(e).map(e=>(0,b.jsx)(`option`,{value:e.id,children:e.title},e.id))},e))',
         'children:nbTaskYears(m6).map(g=>(0,b.jsx)(`optgroup`,{label:g.label,children:g.topics.map(e=>(0,b.jsx)(`option`,{value:e.id,children:e.title},e.id))},g.key))'),
 ('cxe', 'onClick:()=>r(e),children:[`Year `,e]},e))})]}),(0,b.jsx)(`div`,{className:`grid gap-3 lg:grid-cols-2`,children:c.map(',
         'onClick:()=>r(e),children:[`Year `,e]},e))})]}),s===9&&(0,b.jsx)(NbCourseSwitch,{compact:!0}),(0,b.jsx)(`div`,{className:`grid gap-3 lg:grid-cols-2`,children:c.map('),
 ('parent', '(0,b.jsxs)(`div`,{className:`grid gap-3 md:grid-cols-3`,children:[(0,b.jsxs)(`div`,{className:`panel grid content-start gap-2 p-4`,children:[(0,b.jsx)(`p`,{className:`text-sm font-bold text-muted-foreground`,children:`In class`})',
            'n.class.year===9&&(0,b.jsx)(NbCourseSwitch,{compact:!0}),(0,b.jsxs)(`div`,{className:`grid gap-3 md:grid-cols-3`,children:[(0,b.jsxs)(`div`,{className:`panel grid content-start gap-2 p-4`,children:[(0,b.jsx)(`p`,{className:`text-sm font-bold text-muted-foreground`,children:`In class`})'),
 # teacher/parent components subscribe to the course so they re-render in place (NbKeyed does not remount these routes)
 ('sub_vxe', 'function vxe({report:e}){let[t,n]=', 'function vxe({report:e}){nbUseCourse();let[t,n]='),
 ('sub_cxe', 'function Cxe(){let{id:e}=N9.useSearch(),', 'function Cxe(){nbUseCourse();let{id:e}=N9.useSearch(),'),
 ('sub_be', 'function $be({example:e,childId:t}){let n=qbe(e,t),', 'function $be({example:e,childId:t}){nbUseCourse();let n=qbe(e,t),'),
 ('sub_yxe', 'function yxe({report:e}){let{token:t}=Sc(),', 'function yxe({report:e}){nbUseCourse();let{token:t}=Sc(),'),
 # printed worksheets: proofs get Given/To prove, a blank statement-reason table and the choice bank; the key shows the model proof once
 ('ws_key', 'let n=s?`<b>${NB_L[e.answer.correct]}</b> ${e.answer.options[e.answer.correct]}`:`<b>${i7(e).replace(/\\s+([°′″])/g,`$1`)}</b>`;c+=`<li value="${a}"><span class="mx">${n}</span>${t.worked&&e.steps&&e.steps.length?',
            'let n=e.answer.kind===`proof`?nbProofPrint(e.answer,!0):s?`<b>${NB_L[e.answer.correct]}</b> ${e.answer.options[e.answer.correct]}`:`<b>${i7(e).replace(/\\s+([°′″])/g,`$1`)}</b>`;c+=`<li value="${a}"><span class="mx">${n}</span>${t.worked&&e.steps&&e.steps.length&&e.answer.kind!==`proof`?'),
 ('ws_q', 'c+=s?`<ol class="opts">${e.answer.options.map((e,t)=>', 'c+=e.answer.kind===`proof`?nbProofPrint(e.answer,!1):s?`<ol class="opts">${e.answer.options.map((e,t)=>'),
 ('ws_css', '.q.wide .dgw svg{max-height:70mm}</style>', '.q.wide .dgw svg{max-height:70mm}${NB_PP_CSS}</style>'),
 # structured proof input
 ('mc', ',g.kind===`mc`){let c=g.options.some(', ',g.kind===`proof`)return(0,b.jsx)(NbProof,{q:e,value:t,onChange:n,onEnter:r,state:i,locked:a});if(g.kind===`mc`){let c=g.options.some('),
 # marker: proofs, exact surd answers
 ('cl_mc', 'case`mc`:return{correct:Number(n)===e.correct};', 'case`mc`:return{correct:Number(n)===e.correct};case`proof`:return nbProofCL(e,n);'),
 ('cl_expr', 'case`expr`:{let t,r;try{r=KI(e.expr)}', 'case`expr`:{if(e.form===`surd`||e.form===`entire`){let z=nbSurdPre(e,n);if(z)return z}let t,r;try{r=KI(e.expr)}'),
 ('cl_form', 'let i=e.form??`any`,a={ok:!0};return i===`simplified`?a=lL(t)',
             'let i=e.form??`any`,a={ok:!0};if(i===`radical`){a=nbRadForm(t);return a.ok?{correct:!0}:{correct:!1,invalid:!0,feedback:`That’s equivalent, but not finished. `+(a.why??``)}}if(i===`indexForm`&&nbHasFn(t))return{correct:!1,invalid:!0,feedback:`That’s equivalent, but write it with a fractional index, e.g. 7^(1/2), not a root sign.`};if(i===`ratDeg`){a=nbRatForm(t,e);return a.ok?{correct:!0}:{correct:!1,invalid:!0,feedback:`That’s equivalent, but not finished. `+(a.why??``)}}if(i===`surd`||i===`entire`||nbHasFn(t)){a=i===`surd`||i===`entire`||i===`any`?nbSurdForm(t,i):{ok:!1,why:`Write it without a root sign.`};return a.ok?{correct:!0}:{correct:!1,invalid:!0,feedback:`That’s equivalent, but not finished. `+(a.why??``)}}return i===`simplified`?a=lL(t)'),
 # parser: √ ∛ sqrt cbrt as functions
 ('ide', 'else if(e.startsWith(`pi`,n))t.push({k:`num`,v:Math.PI}),n+=2;else if(/[a-zA-Z]/.test(r))',
         'else if(e.startsWith(`pi`,n)){let z=t[t.length-1];z&&(z.k===`num`||z.k===`var`||z.k===`rp`)&&t.push({k:`op`,v:`*`}),t.push({k:`num`,v:Math.PI}),n+=2}else if(r===`√`||r===`∛`)t.push({k:`fn`,f:r===`√`?`sqrt`:`cbrt`}),n++;else if(e.startsWith(`sqrt`,n)||e.startsWith(`cbrt`,n))t.push({k:`fn`,f:e.slice(n,n+4)}),n+=4;else if(/[a-zA-Z]/.test(r))'),
 ('ki_l', 'if(e.k===`var`)return{t:`var`,n:e.n};if(e.k===`lp`)', 'if(e.k===`var`)return{t:`var`,n:e.n};if(e.k===`fn`)return{t:`fn`,f:e.f,a:c()};if(e.k===`lp`)'),
 ('ki_imp', 'else if(t.k===`var`||t.k===`lp`||t.k===`num`&&(e.t===`paren`||qI(e)))', 'else if(t.k===`var`||t.k===`lp`||t.k===`fn`||t.k===`num`&&(e.t===`paren`||qI(e)))'),
 ('ji', 'case`paren`:return JI(e.a,t)}}', 'case`paren`:return JI(e.a,t);case`fn`:return e.f===`sqrt`?Math.sqrt(JI(e.a,t)):Math.cbrt(JI(e.a,t))}}'),
 ('yi', 'e.t===`neg`||e.t===`paren`?YI(e.a,t):e.t!==`num`&&(YI(e.a,t),YI(e.b,t)),t', 'e.t===`neg`||e.t===`paren`||e.t===`fn`?YI(e.a,t):e.t!==`num`&&(YI(e.a,t),YI(e.b,t)),t'),
 ('yye', 'symbols:[...t,m7,p7,h7,g7,_7,v7,y7]', 'symbols:[...t,...nbRootKeys(e),m7,p7,h7,g7,_7,v7,y7]'),
 # answer display
 ('r7', 'case`expr`:return j(e.expr.replace(', 'case`proof`:return nbProofTable(e);case`expr`:return e.show??j(e.expr.replace('),
 ('tl', 'case`expr`:return e.expr;', 'case`expr`:return e.showText??e.expr;case`proof`:return`(see the model proof)`;'),
 ('review', 'e.q.answer.kind===`mc`?(0,b.jsx)(g8,{inline:!0,html:e.q.answer.options[Number(n[t])]??``}):(0,b.jsx)(`strong`,{children:n[t]})',
            'e.q.answer.kind===`mc`?(0,b.jsx)(g8,{inline:!0,html:e.q.answer.options[Number(n[t])]??``}):e.q.answer.kind===`proof`?(0,b.jsx)(g8,{inline:!0,html:nbProofGiven(e.q.answer,n[t])}):(0,b.jsx)(`strong`,{children:n[t]})'),
 # chapter test intro: suggested time
 ('dxe', '`10 questions from across the topic, from Foundation to Challenge.`}),',
         '`10 questions from across the topic, from Foundation to Challenge.`}),t.testTime&&(0,b.jsx)(`li`,{children:`Suggested time: ${t.testTime} minutes (about the time the textbook’s Test yourself takes).`}),'),
 # short practice sets (SkillCheck, Power plus)
 ('pbe', 'u=nye(t.year,t.subject)', 'u=e.nbLevels??nye(t.year,t.subject)'),
 # lesson cards without a number (SkillCheck, Power plus)
 ('card', 'children:[Bye(e)??e.lessonNo??t+1,`. `,e.title]', 'children:e.nbNoNum?[e.title]:[Bye(e)??e.lessonNo??t+1,`. `,e.title]'),
 # topic numbers in the Advanced view (core topics after the chapters)
 ('tnum', 'function nbTopicNum(e){if(e.num)return e.num;', 'function nbTopicNum(e){if(e.nbAdvNum&&nbCourse()===`adv`)return e.nbAdvNum;if(e.num)return e.num;'),
 # marker fix: tiny values (e.g. 10^-7 vs 11^-7) were treated as equal by the absolute tolerance
 ('zi', 'let c=Math.max(1,Math.abs(o),Math.abs(s));if(Math.abs(o-s)>1e-7*c)return!1}return r>=3}', 'let c=Math.max(1,Math.abs(o),Math.abs(s));if(Math.abs(o-s)>1e-7*c)return!1;let mx=Math.max(Math.abs(o),Math.abs(s));if(mx<1e-3&&mx>1e-12&&Math.abs(o-s)>1e-6*mx)return!1}return r>=3}'),
 # Path chips
 ('s7', 'e.tag===`extension`&&(0,b.jsx)(`span`,{className:`chip chip-ext`',
        'e.nbPath&&(0,b.jsx)(`span`,{className:`chip chip-path`,title:`NESA Stage 5 Path content (${e.nbPath==`Stn`?`Standard`:e.nbPath==`Ext`?`Extension`:e.nbPath==`Adv`?`Advanced`:e.nbPath})`,children:`Path: ${e.nbPath}`}),e.tag===`extension`&&(0,b.jsx)(`span`,{className:`chip chip-ext`'),
]

def build(src, out, test_out, extra_css):
    s = rd(src)
    for name, f, r in P:
        c = s.count(f)
        if c != 1:
            raise SystemExit(f'patch {name}: find string occurs {c} times in {src}')
        s = s.replace(f, r, 1)
    anchor = '<style>@media (max-width:480px){body .btn{white-space:normal;text-align:center}}</style>'
    assert s.count(anchor) == 1
    s = s.replace(anchor, '<style id="nb-y9adv">\n' + css + extra_css + '\n</style>\n' + anchor, 1)
    open(out, 'w', encoding='utf8').write(s)
    k = 'nbMoreVar(p6);'
    assert s.count(k) == 1
    t = s.replace(k, k + 'window.__P6=p6;window.__CL=CL;window.__HU=hu;window.__R7=r7;window.__I7=i7;window.__KI=KI;window.__NB={nbSurdForm,nbProofMark,nbCourse,nbSetCourse,b5,v6,b6,x6,aye,nbSheet,nbLevels};', 1)
    SKEL_PRE = '<!doctype html><html><head><meta charset=utf8><meta name=viewport content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:env(safe-area-inset-top,0px)}body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style></head><body>\n'
    open(test_out, 'w', encoding='utf8').write(SKEL_PRE + t + '\n</body></html>')
    return len(s.encode('utf8'))

os.makedirs(a.out, exist_ok=True)
for n, ex in (('main', ''), ('v5', css5)):
    size = build(os.path.join(a.orig, n + '.html'), os.path.join(a.out, n + '.html'), os.path.join(a.out, 'test_' + n + '.html'), ex)
    print(f'{n}: {size:,} bytes')
