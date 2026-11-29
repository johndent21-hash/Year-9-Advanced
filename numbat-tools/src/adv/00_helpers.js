/* =====================================================================
   NCM 9 ADVANCED COURSE LAYER — shared helpers
   Runs inside nbY9Adv(T), after nbTextbook and before nbMoreVar.
   Bundle globals used: F pick, N int, P nonzero int, I coin, L shuffle,
   R sample, w number format, O fraction HTML, A sqrt HTML, k italic.
   ===================================================================== */
const CHAPTERS=[];let REVIEW=null;
const STD={};for(const t of T)for(const s of t.skills)STD[s.id]=s;
const TOP=id=>T.find(t=>t.id===id);
const rnd=(v,d=0)=>(Math.sign(v)||1)*Number(Math.round(Number(Math.abs(v)+`e`+d))+`e-`+d);
const onEdge=(v,d)=>{const x=Math.abs(v)*10**d;return Math.abs(x-Math.floor(x)-.5)<1e-7};
const fx=(v,d)=>w(rnd(v,d),d);
const fm=v=>w(Math.abs(v)<1e-12?0:Number(Number(v).toPrecision(12)));
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);for(;b;)[a,b]=[b,a%b];return a};
const lcm=(a,b)=>Math.abs(a*b)/gcd(a,b);
const NUM=(v,dp)=>dp==null?{kind:`num`,value:v}:{kind:`num`,value:v,dp};
const TOLA=(v,tol)=>({kind:`num`,value:v,tol});
const FR=(n,d,o)=>({kind:`frac`,n,d,simplest:!0,allowDecimal:!0,...(o||{})});
const EX=(e,f,o)=>({kind:`expr`,expr:e,form:f||`any`,...(o||{})});
const NUMS=(v,dp)=>dp==null?{kind:`nums`,values:v}:{kind:`nums`,values:v,dp};
const PT=(x,y)=>({kind:`point`,x,y});
const TXT=a=>({kind:`text`,accept:a});
/* exact surd answer: expr uses sqrt(...); html/text used for the displayed answer */
const SURD=(expr,html,text)=>({kind:`expr`,expr,form:`surd`,show:html,showText:text});
const fr=(n,d)=>O(n,d);
const sq=n=>A(n);
const cbH=n=>`<span class="sqrt"><sup class="root-idx">3</sup><span class="rs">√</span><span class="rad">${typeof n==`number`?w(n):n}</span></span>`;
const it=v=>`<i>${v}</i>`;
const sup=t=>`<sup>${t}</sup>`;
const big=t=>`<div class="big">${t}</div>`;
const TB=v=>v<0?`(${w(v)})`:w(v);
const pick=F,rint=N,coin=I,shuf=L,samp=R;
const nonzero=(a,b)=>{for(;;){const v=N(a,b);if(v)return v}};
const NAMES=[`Mia`,`Liam`,`Ava`,`Noah`,`Isla`,`Jack`,`Zara`,`Kai`,`Ruby`,`Lachlan`,`Priya`,`Ethan`,`Mei`,`Tama`,`Sienna`,`Arjun`,`Aaliyah`,`Leo`,`Jarrah`,`Chloe`,`Hamish`,`Layla`];
const nm=()=>F(NAMES);
const plain=h=>String(h).replace(/<sup>(.*?)<\/sup>/g,`^$1`).replace(/<[^>]+>/g,``).replace(/\s+/g,` `).trim();
/* multiple choice: correct + distractors; options must be distinct by text and (where given) by value */
const MC=(c,wr,val)=>{const key=x=>val?String(rnd(val(x),9)):plain(x);const seen=new Set([key(c)]),o=[c];for(const x of wr){if(o.length>=5)break;const kk=key(x);if(x==null||seen.has(kk))continue;seen.add(kk);o.push(x)}const s=L(o);return{kind:`mc`,options:s,correct:s.indexOf(c)}};
/* MC deduplicated by exact HTML (for options that differ only in markup, e.g. dot notation) */
const MCH=(c,wr)=>{const o=[c];for(const x of wr){if(o.length>=5)break;if(x==null||o.includes(x))continue;o.push(x)}const s=L(o);return{kind:`mc`,options:s,correct:s.indexOf(c)}};
/* fixed-order MC (e.g. A/B/C/D statements or ordered choices) */
const MCF=(opts,ci)=>({kind:`mc`,options:opts,correct:ci});
/* signed term helpers for algebra display (HTML) */
const sgnT=(c,first)=>c<0?(first?`−`:` − `):(first?``:` + `);
const coefH=(c,v,first)=>{const a=Math.abs(c);return sgnT(c,first)+(v?(a===1?``:w(a))+v:w(a))};
/* polynomial in one variable, coefficients highest power first: HTML and plain */
const polyH=(cs,v=`x`)=>{const n=cs.length-1;let s=``;cs.forEach((c,i)=>{if(!c)return;const p=n-i,vv=p===0?``:it(v)+(p>1?sup(p):``);s+=coefH(c,vv,s===``)});return s||`0`};
const polyP=(cs,v=`x`)=>{const n=cs.length-1;let s=``;cs.forEach((c,i)=>{if(!c)return;const p=n-i,a=Math.abs(c),vv=p===0?``:v+(p>1?`^`+p:``),body=p===0?String(a):(a===1?``:String(a))+vv;s+=s===``?(c<0?`-`+body:body):(c<0?` - `:` + `)+body});return s||`0`};
const pmul=(A2,B2)=>{const r=Array(A2.length+B2.length-1).fill(0);A2.forEach((a,i)=>B2.forEach((b2,j)=>{r[i+j]+=a*b2}));return r};
const padd=(A2,B2)=>{const n=Math.max(A2.length,B2.length),a=[...Array(n-A2.length).fill(0),...A2],c=[...Array(n-B2.length).fill(0),...B2];return a.map((x,i)=>x+c[i])};
const pscale=(A2,k2)=>A2.map(x=>x*k2);
/* (mx + c) display */
const linH=(m,c,v=`x`)=>{let s=m===0?``:(m===1?``:m===-1?`−`:w(m))+it(v);if(c)s+=s?(c<0?` − `+w(-c):` + `+w(c)):w(c);return s||`0`};
const linP=(m,c,v=`x`)=>{let s=m===0?``:(m===1?``:m===-1?`-`:String(m))+v;if(c)s+=s?(c<0?` - `+(-c):` + `+c):String(c);return s||`0`};
const br=s=>`(${s})`;
/* surd a√b display */
const simpSurd=n=>{let a=1,b2=n;for(let k2=Math.floor(Math.sqrt(n));k2>1;k2--)if(n%(k2*k2)===0){a=k2;b2=n/(k2*k2);break}return[a,b2]};
const surdH=(a,b2)=>b2===1?w(a):(a===1?``:a===-1?`−`:w(a))+sq(b2);
const surdT=(a,b2)=>b2===1?String(a):(a===1?``:a===-1?`−`:String(a).replace(`-`,`−`))+`√`+b2;
const surdE=(a,b2)=>b2===1?String(a):(a===1?``:a===-1?`-`:`${a}*`)+`sqrt(${b2})`;
const isSq=n=>Number.isInteger(Math.sqrt(n));
const SQFREE=[2,3,5,6,7,10,11,13,14,15,17,19,21,22,23,26,29,30,31,33,34,35,37,38,39];
/* ---------- SVG ---------- */
const f1=v=>(Math.round(v*10)/10).toFixed(1).replace(/\.0$/,``);
const svg=(W,H,body,lab,mw)=>`<svg class="dg" viewBox="0 0 ${W} ${H}" style="max-width:${mw||W+20}px" role="img" aria-label="${String(lab).replace(/"/g,`'`)}" xmlns="http://www.w3.org/2000/svg">${body}</svg>`;
const LN=(a,b2,c,d,cl)=>`<line class="${cl||`ln`}" x1="${f1(a)}" y1="${f1(b2)}" x2="${f1(c)}" y2="${f1(d)}"/>`;
const TX=(x0,y0,t,an,cl)=>`<text class="${cl||``}" x="${f1(x0)}" y="${f1(y0)}" text-anchor="${an||`middle`}" dominant-baseline="central">${t}</text>`;
const PG=(pts,cl)=>`<polygon class="${cl||`sh`}" points="${pts.map(p=>f1(p[0])+`,`+f1(p[1])).join(` `)}"/>`;
const PL=(pts,cl)=>`<polyline class="${cl||`ln`}" points="${pts.map(p=>f1(p[0])+`,`+f1(p[1])).join(` `)}"/>`;
const CIRC=(cx,cy,r,cl)=>`<circle class="${cl||`ln`}" cx="${f1(cx)}" cy="${f1(cy)}" r="${f1(r)}"/>`;
const DOT=(x0,y0,r=3.5)=>`<circle class="pt" cx="${f1(x0)}" cy="${f1(y0)}" r="${r}"/>`;
const sub2=(p,q)=>[p[0]-q[0],p[1]-q[1]],len2=v=>Math.hypot(v[0],v[1]);
const unit=v=>{const l=len2(v)||1;return[v[0]/l,v[1]/l]};
const mid=(p,q)=>[(p[0]+q[0])/2,(p[1]+q[1])/2];
/* right-angle marker at vertex V between rays to P and Q */
const RA=(V,P2,Q,s=12)=>{const u=unit(sub2(P2,V)),v=unit(sub2(Q,V));return PL([[V[0]+u[0]*s,V[1]+u[1]*s],[V[0]+u[0]*s+v[0]*s,V[1]+u[1]*s+v[1]*s],[V[0]+v[0]*s,V[1]+v[1]*s]],`rm`)};
/* angle arc at V from ray VP to ray VQ (smaller angle); n arcs for equal-angle marks */
const ARC=(V,P2,Q,r=22,n=1)=>{let s=``;for(let i=0;i<n;i++){const rr=r+i*5,u=unit(sub2(P2,V)),v=unit(sub2(Q,V)),a=[V[0]+u[0]*rr,V[1]+u[1]*rr],c=[V[0]+v[0]*rr,V[1]+v[1]*rr],cr=u[0]*v[1]-u[1]*v[0];s+=`<path class="arc" d="M${f1(a[0])} ${f1(a[1])} A${rr} ${rr} 0 0 ${cr>0?1:0} ${f1(c[0])} ${f1(c[1])}"/>`}return s};
/* equal-side tick marks (n ticks) at the middle of PQ */
/* parallel-line arrow marks: n chevrons pointing from P2 towards Q, centred at fraction `at` */
const PAR=(P2,Q,n=1,at=.5)=>{const u=unit(sub2(Q,P2)),c0=[P2[0]+(Q[0]-P2[0])*at,P2[1]+(Q[1]-P2[1])*at];let s=``;for(let i=0;i<n;i++){const o=(i-(n-1)/2)*6,m=[c0[0]+u[0]*(o+3),c0[1]+u[1]*(o+3)];s+=PL([[m[0]-u[0]*7-u[1]*5,m[1]-u[1]*7+u[0]*5],[m[0],m[1]],[m[0]-u[0]*7+u[1]*5,m[1]-u[1]*7-u[0]*5]],`ln`)}return s};
const TICK=(P2,Q,n=1)=>{const m=mid(P2,Q),u=unit(sub2(Q,P2)),nv=[-u[1],u[0]];let s=``;for(let i=0;i<n;i++){const o=(i-(n-1)/2)*5,c=[m[0]+u[0]*o,m[1]+u[1]*o];s+=LN(c[0]-nv[0]*6,c[1]-nv[1]*6,c[0]+nv[0]*6,c[1]+nv[1]*6,`tk`)}return s};
/* label placed outside a polygon edge (centroid C), offset d */
const EDGE=(P2,Q,C,t,d=14,cl=`small`)=>{const m=mid(P2,Q),u=unit(sub2(Q,P2));let nv=[-u[1],u[0]];if((C[0]-m[0])*nv[0]+(C[1]-m[1])*nv[1]>0)nv=[-nv[0],-nv[1]];return TX(m[0]+nv[0]*d,m[1]+nv[1]*d,t,`middle`,cl)};
const VLAB=(V,C,t,d=14)=>{const u=unit(sub2(V,C));return TX(V[0]+u[0]*d,V[1]+u[1]*d,t,`middle`,`it`)};
const cent=ps=>[ps.reduce((a,p)=>a+p[0],0)/ps.length,ps.reduce((a,p)=>a+p[1],0)/ps.length];
const NTS=`Diagram not drawn to scale.`;
/* fit points into a W×H box with margin m (keeps aspect, flips y if flip) */
const fit=(ps,W,H,m=30,flip=!0)=>{const xs=ps.map(p=>p[0]),ys=ps.map(p=>p[1]),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys),s=Math.min((W-2*m)/((x1-x0)||1),(H-2*m)/((y1-y0)||1)),ox=(W-(x1-x0)*s)/2,oy=(H-(y1-y0)*s)/2;return ps.map(p=>[ox+(p[0]-x0)*s,flip?H-oy-(p[1]-y0)*s:oy+(p[1]-y0)*s])};
/* ---------- Skill builders ---------- */
const PATHS={'MA5-ALG-P-01':`Adv`,'MA5-ALG-P-02':`Adv`,'MA5-IND-P-01':`Adv`,'MA5-IND-P-02':`Adv`,'MA5-EQU-P-01':`Adv`,'MA5-EQU-P-02':`Adv`,'MA5-NLI-P-01':`Adv`,'MA5-LIN-P-01':`Adv`,'MA5-PRO-P-01':`Adv`,'MA5-FNC-P-01':`Adv`,'MA5-LOG-P-01':`Adv`,'MA5-TRG-P-02':`Adv`,'MA5-VOL-P-01':`Stn+Adv`,'MA5-ARE-P-01':`Stn+Adv`,'MA5-DAT-P-01':`Stn+Adv`,'MA5-RAT-P-01':`Stn+Adv`,'MA5-RAT-P-02':`Stn+Adv`,'MA5-TRG-P-01':`Stn+Adv`,'MA5-POL-P-01':`Adv+Ext`,'MA5-GEO-P-01':`Ext`,'MA5-GEO-P-02':`Ext`,'MA5-CIR-P-01':`Ext`,'MA5-NET-P-01':`Stn`};
const pathOf=outs=>{const ps=[...new Set((outs||[]).map(o=>PATHS[o]).filter(Boolean))];return ps.length?ps.join(`, `):void 0};
/* Advanced view: Ext-only outcomes stay extension; everything else in the book is core */
const extOnly=outs=>{const ps=(outs||[]).map(o=>PATHS[o]);return ps.length>0&&ps.every(p=>p===`Ext`)};
const L5=(intro,kp,vocab)=>vocab?{intro,keyPoints:kp,vocab}:{intro,keyPoints:kp};
/* new Advanced skill */
const ADVS=(o)=>({id:o.id,title:o.title,ref:`NCM 9 Adv Ex ${o.ex}`,lessonNo:o.ex,outcomes:o.outcomes,summary:o.summary,learn:o.learn,gen:o.gen,levels:o.levels,nbPath:pathOf(o.outcomes),...(extOnly(o.outcomes)?{tag:`extension`}:{}),nbAdv:1,...(o.extra||{})});
/* exercise that really matches an existing skill: same id (shared progress), Advanced label, generator delegates at call time */
const cleanMinus=h=>typeof h===`string`?h.replace(/(^|[\s(=])-(?=\d)/g,`$1−`):h;
const REUSE=(id,ex,o)=>{const s=STD[id];if(!s)throw Error(`nbY9Adv: missing skill `+id);const c={...s,ref:`NCM 9 Adv Ex ${ex}`,lessonNo:ex,refA:void 0,nbStdRef:s.ref,nbAdv:1,__nbDg:void 0,gen:function(){const q=s.gen.apply(this,arguments);if(q&&Array.isArray(q.steps))q.steps=q.steps.map(cleanMinus);if(q&&q.hint)q.hint=cleanMinus(q.hint);if(q&&typeof q.prompt===`string`&&!/<svg/.test(q.prompt))q.prompt=cleanMinus(q.prompt);return q},...(o||{})};c.nbPath=pathOf(c.outcomes);if(extOnly(c.outcomes))c.tag=`extension`;else delete c.tag;return c};
/* generator mixing: with probability p use g2 at level L, otherwise g1 */
const mixG=(g1,adds)=>function(L){for(const[lv,p,g]of adds)if((lv===L||lv===0)&&I(p))return g(L);return g1(L)};
const stdGen=id=>{const s=STD[id];if(!s)throw Error(`nbY9Adv: missing skill `+id);return function(L){return s.gen(L)}};
/* ---------- Structured proofs ----------
   rows: [{st, re, g?}] statement & reason text (model proof, in order); rows sharing g may be in any order.
   extraSt / extraRe: distractors. Returns an answer object for kind 'proof'. */
const PROOF=(rows,extraSt,extraRe,given,toProve,last)=>{const sts=shuf([...new Set([...rows.map(r=>r.st),...extraSt.filter(x=>!rows.some(r=>r.st===x))])]);const res=shuf([...new Set([...rows.map(r=>r.re),...extraRe.filter(x=>!rows.some(r=>r.re===x))])]);return{kind:`proof`,statements:sts,reasons:res,rows:rows.map((r,i)=>({s:sts.indexOf(r.st),r:res.indexOf(r.re),g:r.g??(100+i)})),given,toProve,last}};
const proofSteps=rows=>rows.map((r,i)=>`${i+1}. ${r.st} &nbsp;<span class="text-muted-foreground">(${r.re})</span>`);
const GREASONS=[`angle sum of a triangle is 180°`,`angles on a straight line add to 180°`,`vertically opposite angles are equal`,`angles at a point add to 360°`,`base angles of an isosceles triangle are equal`,`exterior angle of a triangle equals the sum of the two interior opposite angles`,`alternate angles on parallel lines are equal`,`corresponding angles on parallel lines are equal`,`co-interior angles on parallel lines add to 180°`,`opposite angles of a parallelogram are equal`,`angle sum of a quadrilateral is 360°`,`given`];
