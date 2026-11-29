/* =====================================================================
   Multivariate polynomials for algebra display and answers.
   A polynomial is a Map: key "x2y1" -> {c, m:{x:2,y:1}}
   ===================================================================== */
const MPk=m=>Object.keys(m).filter(v=>m[v]).sort().map(v=>v+m[v]).join(``);
const MP=(terms)=>{const r=new Map;for(const[c,m]of terms){if(!c)continue;const mm={};for(const v of Object.keys(m||{}))if(m[v])mm[v]=m[v];const k2=MPk(mm),o=r.get(k2),nc=(o?o.c:0)+c;nc?r.set(k2,{c:nc,m:mm}):r.delete(k2)}return r};
const MPadd=(p,q,s=1)=>MP([...[...p.values()].map(t=>[t.c,t.m]),...[...q.values()].map(t=>[s*t.c,t.m])]);
const MPmul=(p,q)=>{const out=[];for(const a of p.values())for(const c of q.values()){const m={...a.m};for(const v of Object.keys(c.m))m[v]=(m[v]||0)+c.m[v];out.push([a.c*c.c,m])}return MP(out)};
const MPsc=(p,k2)=>MP([...p.values()].map(t=>[k2*t.c,t.m]));
const MPpow=(p,n)=>{let r=MP([[1,{}]]);for(let i=0;i<n;i++)r=MPmul(r,p);return r};
const MPdeg=m=>Object.values(m).reduce((a,b2)=>a+b2,0);
/* order: higher total degree first; then by variables alphabetically with higher powers first */
const MPord=(p,vo)=>[...p.values()].sort((a,c)=>{const d=MPdeg(c.m)-MPdeg(a.m);if(d)return d;const vs=vo||[...new Set([...Object.keys(a.m),...Object.keys(c.m)])].sort();for(const v of vs){const e2=(c.m[v]||0)-(a.m[v]||0);if(e2)return e2}return 0});
const MPmonoH=(m)=>Object.keys(m).sort().map(v=>it(v)+(m[v]>1?sup(m[v]):``)).join(``);
const MPmonoP=(m)=>Object.keys(m).sort().map(v=>v+(m[v]>1?`^`+m[v]:``)).join(``);
const MPh=(p,vo)=>{const ts=MPord(p,vo);if(!ts.length)return`0`;return ts.map((t,i)=>{const a=Math.abs(t.c),mo=MPmonoH(t.m);return(t.c<0?(i?` − `:`−`):(i?` + `:``))+(mo?(a===1?``:w(a))+mo:w(a))}).join(``)};
const MPp=(p,vo)=>{const ts=MPord(p,vo);if(!ts.length)return`0`;return ts.map((t,i)=>{const a=Math.abs(t.c),mo=MPmonoP(t.m);return(t.c<0?(i?` - `:`-`):(i?` + `:``))+(mo?(a===1?``:String(a))+mo:String(a))}).join(``)};
/* linear term list helper: lin([[3,'x'],[-2,'y'],[5,'']]) */
const LIN=ts=>MP(ts.map(([c,v])=>[c,v?{[v]:1}:{}]));
const V1=()=>F([`x`,`y`,`m`,`a`,`k`,`p`,`t`,`n`,`w`,`h`,`d`,`b`,`u`,`e`,`g`,`r`,`c`,`q`]);
const V2=()=>{const s=R([`a`,`b`,`c`,`d`,`h`,`k`,`m`,`n`,`p`,`q`,`r`,`t`,`u`,`w`,`x`,`y`,`z`],2).sort();return s};
const bracketH=p=>`(${MPh(p)})`,bracketP=p=>`(${MPp(p)})`;
/* binomial (a·v + b) display, order of terms as given: [ [c,v], [c,v] ] */
const binH=(ts)=>{let s=``;ts.forEach(([c,v],i)=>{const a=Math.abs(c);s+=(c<0?(i?` − `:`−`):(i?` + `:``))+(v?(a===1?``:w(a))+it(v):w(a))});return`(${s})`};
const binP=(ts)=>{let s=``;ts.forEach(([c,v],i)=>{const a=Math.abs(c);s+=(c<0?(i?` - `:`-`):(i?` + `:``))+(v?(a===1?``:String(a))+v:String(a))});return`(${s})`};
const binMP=ts=>LIN(ts);
