/* =====================================================================
   NUMBAT Y9 ADVANCED — runtime (course switch, typed surds, structured proofs)
   Module-scope helpers. Uses bundle globals: _ (React), b (jsx), hc/gc
   (storage with try/catch), g8 (HTML), h8 (classnames), Ai (router state),
   x6/b6 (topic/skill lookup).
   ===================================================================== */
var NB_CK=`numbat.y9course`,NB_CMEM=null,NB_CSUB=new Set;
function nbCourse(){let v=NB_CMEM;if(v===null){try{v=hc(NB_CK)}catch(e){v=null}NB_CMEM=v===`adv`?`adv`:`std`}return NB_CMEM===`adv`?`adv`:`std`}
function nbSetCourse(c){NB_CMEM=c===`adv`?`adv`:`std`;try{gc(NB_CK,NB_CMEM)}catch(e){}NB_CSUB.forEach(f=>{try{f()}catch(e){}})}
function nbUseCourse(){return(0,_.useSyncExternalStore)(f=>(NB_CSUB.add(f),()=>NB_CSUB.delete(f)),nbCourse,()=>`std`)}
/* Year 9 core topics the NCM 9 Advanced book does not cover: shown after the chapters in the Advanced view */
var NB_ADV_EXTRA=[`y9-compound`,`y9-data-box`,`y9-bivariate`,`y9-nonlinear`];
function nbInCourse(t){if(!t||t.year!==9)return!0;return nbCourse()===`adv`?t.course===`adv`||NB_ADV_EXTRA.includes(t.id):t.course!==`adv`}
/* Student pages remount on a course change so every list re-reads the course. Teacher and parent pages keep their
   state (tab, chosen year, filters): their components subscribe with nbUseCourse() and re-render in place. */
function NbKeyed({children:e}){let c=nbUseCourse(),p=Ai({select:e=>e.location.pathname});return(0,b.jsxs)(_.Fragment,{children:[(0,b.jsx)(NbCourseHint,{}),e]},/^\/(teacher|parent)/.test(p)?`k`:c)}
/* A Year 9 topic page outside the chosen course gets a one-line pointer to the matching chapter in that course
   (NCM 9 Standard and Advanced share chapter numbers 1-13). */
const NB_STD_CH=[`y9-algebra`,`y9-pythagoras`,`y9-numeracy`,`y9-trigonometry`,`y9-indices`,`y9-geometry`,`y9-equations`,`y9-finance`,`y9-data`,`y9-measurement`,`y9-coordinate`,`y9-probability`,`y9-similar`];
function nbOtherCourseTopic(id){const i=NB_STD_CH.indexOf(id);if(i>=0)return`y9a-ch${String(i+1).padStart(2,`0`)}`;if(id===`y9-trig-b`)return`y9a-ch04`;const m=/^y9a-ch(\d\d)$/.exec(id||``);return m?NB_STD_CH[+m[1]-1]??null:null}
function NbCourseHint(){let c=nbUseCourse(),l=Ai({select:e=>e.location}),p=l.pathname,id=(l.search||{}).id;if(p!==`/topic`&&p!==`/test`)return null;let t=x6(id);if(!t||t.year!==9||nbInCourse(t))return null;let o=nbOtherCourseTopic(id),ot=o?x6(o):null,adv=c===`adv`;
 return(0,b.jsxs)(`p`,{className:`nb-course-hint`,role:`note`,children:[`This is a Year 9 ${adv?`Standard`:`Advanced`} topic, and your Year 9 course is set to ${adv?`Advanced`:`Standard`}. `,ot?(0,b.jsx)(ii,{to:`/topic`,search:{id:o},className:`font-bold text-primary`,children:`Go to the matching ${adv?`Advanced chapter: Chapter ${+o.slice(6)}, `:`Standard topic: `}${ot.title}`}):null]})}
function NbCourseSwitch({compact:e}){let c=nbUseCourse();return(0,b.jsxs)(`div`,{className:h8(`nb-course`,e&&`nb-course-sm`),children:[(0,b.jsx)(`span`,{className:`nb-course-label`,id:e?`nb-cs-l2`:`nb-cs-l`,children:`Year 9 course`}),(0,b.jsx)(`div`,{className:`tabs`,role:`radiogroup`,"aria-labelledby":e?`nb-cs-l2`:`nb-cs-l`,children:[[`std`,`Standard`],[`adv`,`Advanced`]].map(([k,l])=>(0,b.jsx)(`button`,{type:`button`,role:`radio`,"aria-checked":c===k,className:c===k?`active`:``,onClick:()=>nbSetCourse(k),children:l},k))}),e?null:(0,b.jsx)(`span`,{className:`nb-course-note`,children:c===`adv`?`New Century Maths 9 Advanced, chapter by chapter. Path lessons count as core.`:`New Century Maths 9 Standard. Advanced-only lessons appear as extension.`})]})}
/* Header/sidebar version: only on Year 9 pages (v5 shows it in the sidebar; hidden on narrow screens via CSS) */
function NbNavCourse(){let l=Ai({select:e=>e.location}),s=l.search||{},p=l.pathname,y=0;try{if(p===`/home`)y=Number(s.year??hc(`numbat.guestYear`));else if(p===`/topic`||p===`/test`)y=x6(s.id)?.year;else if(p===`/lesson`)y=b6(s.id)?.topic.year}catch(e){}return y===9?(0,b.jsx)(`div`,{className:`nb-nav-course`,children:(0,b.jsx)(NbCourseSwitch,{compact:!0})}):null}

/* ---------- Typed surds ---------- */
function nbHasFn(e){return!!e&&typeof e==`object`&&(e.t===`fn`||nbHasFn(e.a)||nbHasFn(e.b))}
function nbRootKeys(e){let x=String(e.expr||``),k=[];(e.form===`surd`||e.form===`entire`||e.form===`radical`||/sqrt/.test(x))&&k.push(d7(`√`,`√`,`square root: type √ then the number, e.g. 3√5`));/cbrt/.test(x)&&k.push(d7(`∛`,`∛`,`cube root, e.g. ∛20`));return k}
function nbSqFree(n){if(!Number.isInteger(n)||n<2)return!1;for(let k=2;k*k<=n;k++)if(n%(k*k)===0)return!1;return!0}
function nbGcd2(a,c){a=Math.abs(a);c=Math.abs(c);for(;c;)[a,c]=[c,a%c];return a}
function nbNumOf(e){for(;e&&e.t===`paren`;)e=e.a;if(!e)return null;if(e.t===`num`)return e.v;if(e.t===`neg`){let v=nbNumOf(e.a);return v===null?null:-v}return null}
/* Simplest-form check for exact (surd) answers */
function nbSurdForm(t,form){if(form===`any`)return{ok:!0};if(form===`entire`){let e=t;for(;e&&e.t===`paren`;)e=e.a;const v=e&&e.t===`fn`&&e.f===`sqrt`?nbNumOf(e.a):null;return v!==null&&Number.isInteger(v)&&v>1?{ok:!0}:{ok:!1,why:`Write it as one square root, e.g. √98, with no number in front.`}}let terms=[],bad=null;
 const flat=(e,sg)=>{if(!e)return;if(e.t===`add`){flat(e.a,sg);flat(e.b,sg)}else if(e.t===`sub`){flat(e.a,sg);flat(e.b,-sg)}else if(e.t===`neg`&&terms.length===0&&(e.a.t===`add`||e.a.t===`sub`)){bad=`Expand (remove) the brackets.`}else terms.push({e,sg})};
 let top=t;for(;top&&top.t===`paren`&&(top.a.t===`add`||top.a.t===`sub`);)top=top.a;flat(top,1);if(bad)return{ok:!1,why:bad};
 const seen=new Set;let rational=0;
 for(const{e}of terms){let num=[],den=[];const fac=(x,inv)=>{if(!x)return;if(x.t===`neg`)return fac(x.a,inv);if(x.t===`mul`){fac(x.a,inv);fac(x.b,inv);return}if(x.t===`div`){fac(x.a,inv);fac(x.b,!inv);return}if(x.t===`paren`&&(x.a.t===`mul`||x.a.t===`div`||x.a.t===`num`||x.a.t===`fn`||x.a.t===`neg`))return fac(x.a,inv);(inv?den:num).push(x)};fac(e,!1);
  let roots=[],nums=[],dnum=[],other=[];
  for(const x of num){if(x.t===`fn`)roots.push(x);else if(x.t===`num`)nums.push(x.v);else if(x.t===`paren`)return{ok:!1,why:`Expand (remove) the brackets.`};else other.push(x)}
  for(const x of den){if(x.t===`fn`)return{ok:!1,why:`Leave the surd on top of the fraction (no surd in the denominator).`};if(x.t===`num`)dnum.push(x.v);else if(x.t===`paren`)return{ok:!1,why:`Simplify the fraction.`};else other.push(x)}
  if(roots.length>1)return{ok:!1,why:`Multiply the surds together into one surd.`};
  if(nums.length>1||dnum.length>1)return{ok:!1,why:`Multiply the numbers together.`};
  let key=`r`;
  if(roots.length){const r=roots[0],v=nbNumOf(r.a);if(v===null)return{ok:!1,why:`Work out the number under the root sign.`};
   if(r.f===`sqrt`){if(!Number.isInteger(v)||v<0)return{ok:!1,why:`The number under √ should be a whole number.`};if(v<2||Number.isInteger(Math.sqrt(v)))return{ok:!1,why:`√${v} is a whole number: write it without the root sign.`};if(!nbSqFree(v))return{ok:!1,why:`Simplify √${v}: take out its largest square factor.`};key=`s`+v}
   else{if(!Number.isInteger(v))return{ok:!1,why:`The number under ∛ should be a whole number.`};const c=Math.round(Math.cbrt(v));if(c*c*c===v)return{ok:!1,why:`∛${v} is a whole number: write it without the root sign.`};key=`c`+v}}
  if(nums.length&&dnum.length&&Number.isInteger(nums[0])&&Number.isInteger(dnum[0])&&nbGcd2(nums[0],dnum[0])>1)return{ok:!1,why:`Simplify the fraction.`};
  if(nums.length&&nums[0]===1&&(roots.length||other.length))return{ok:!1,why:`Leave out the 1 in front.`};
  if(dnum.length&&dnum[0]===1)return{ok:!1,why:`Leave out the ÷ 1.`};
  key+=`|`+other.map(o=>JSON.stringify(o)).sort().join(`,`);
  if(key===`r|`){rational++;if(rational>1)return{ok:!1,why:`Add or subtract the whole numbers.`};continue}
  if(seen.has(key))return{ok:!1,why:`Collect the like surds.`};seen.add(key)}
 return{ok:!0}}
/* Before marking an exact-answer question: a decimal close to the right value gets a nudge, not a wrong mark */
function nbSurdPre(e,n){let r,t;try{r=KI(e.expr);t=KI(GI(n).replace(/^[a-zA-Z]\s*=\s*/,``))}catch(z){return null}if(nbHasFn(t))return null;let a=JI(t,{}),b2=JI(r,{});return Number.isFinite(a)&&Number.isFinite(b2)&&Math.abs(a-b2)<=.01*Math.max(1,Math.abs(b2))?{correct:!1,invalid:!0,feedback:`That’s a decimal approximation. Give the exact answer using √, e.g. 3√5.`}:null}

/* ---------- Structured proofs ----------
   answer: {kind:'proof', statements:[text], reasons:[text], rows:[{s,r,g}], given, toProve}
   value string: "s,r;s,r;..." (−1 = blank). Rows with the same g may come in any order. */
function nbProofParse(v,n){const toI=z=>{const k=parseInt(z,10);return Number.isInteger(k)&&k>=0?k:-1};let a=String(v??``).trim()===``?[]:String(v).split(`;`).map(x=>{let[p,q]=x.split(`,`);return{s:toI(p),r:toI(q)}});for(;a.length<n;)a.push({s:-1,r:-1});return a.slice(0,n)}
function nbProofMark(e,v){let g=nbProofParse(v,e.rows.length),used=new Set;return g.map((x,i)=>{const grp=e.rows[i].g??i;let ok=!1,okS=!1,okR=!1;e.rows.forEach((m,j)=>{if((m.g??j)!==grp)return;if(!used.has(j)&&m.s===x.s&&m.r===x.r&&!ok){ok=!0;used.add(j)}});if(ok)return{ok:!0,s:!0,r:!0};e.rows.forEach((m,j)=>{if((m.g??j)!==grp)return;if(m.s===x.s){okS=!0;okR=okR||m.r===x.r}});return{ok:!1,s:okS,r:okR&&okS}})}
function nbProofCL(e,n){let g=nbProofParse(n,e.rows.length);if(g.some(x=>x.s<0||x.r<0))return{correct:!1,invalid:!0,feedback:`Choose a statement and a reason for every row.`};let m=nbProofMark(e,n),k=m.filter(x=>x.ok).length;return k===m.length?{correct:!0}:{correct:!1,feedback:`${k} of ${m.length} rows are right. Look again at the rows marked ✗.`}}
function nbProofTable(e,pick){let rows=pick??e.rows;return`<div class="tablewrap"><table class="dtable nb-proof-t"><thead><tr><th>#</th><th>Statement</th><th>Reason</th></tr></thead><tbody>${rows.map((x,i)=>`<tr><td>${i+1}</td><td>${x.s<0?`—`:e.statements[x.s]}</td><td>${x.r<0?`—`:e.reasons[x.r]}</td></tr>`).join(``)}</tbody></table></div>`}
function nbProofGiven(e,v){return nbProofTable(e,nbProofParse(v,e.rows.length))}
function NbProof({q:e,value:t,onChange:n,onEnter:r,state:i,locked:a}){let A=e.answer,rows=nbProofParse(t,A.rows.length),marks=i===`wrong`||i===`right`?nbProofMark(A,t):null,set=(k,f,v)=>{let z=rows.map(x=>({...x}));z[k][f]=v;n(z.every(x=>x.s<0&&x.r<0)?``:z.map(x=>`${x.s},${x.r}`).join(`;`))},sel=(k,f,opts,lab)=>(0,b.jsxs)(`select`,{className:h8(`field nb-proof-sel`,marks&&(marks[k][f]?`is-right`:`is-wrong`)),value:String(rows[k][f]),disabled:a,"aria-label":`Row ${k+1} ${lab}`,onChange:z=>set(k,f,Number(z.target.value)),onKeyDown:z=>{z.key===`Enter`&&z.ctrlKey&&r()},children:[(0,b.jsx)(`option`,{value:`-1`,children:`Choose ${lab}…`}),...opts.map((o,j)=>(0,b.jsx)(`option`,{value:String(j),children:o.replace(/<[^>]+>/g,``)},j))]});
 return(0,b.jsxs)(`div`,{className:`nb-proof grid gap-3`,role:`group`,"aria-label":`Proof: choose a statement and a reason for each row`,children:[A.given&&(0,b.jsxs)(`p`,{className:`nb-proof-gt`,children:[(0,b.jsx)(`strong`,{children:`Given: `}),(0,b.jsx)(g8,{inline:!0,html:A.given})]}),A.toProve&&(0,b.jsxs)(`p`,{className:`nb-proof-gt`,children:[(0,b.jsx)(`strong`,{children:/^Find /.test(A.toProve)?`Aim: `:`To prove: `}),(0,b.jsx)(g8,{inline:!0,html:A.toProve})]}),(0,b.jsx)(`ol`,{className:`nb-proof-rows`,children:A.rows.map((x,k)=>(0,b.jsxs)(`li`,{className:`nb-proof-row`,children:[(0,b.jsx)(`span`,{className:`nb-proof-n`,"aria-hidden":`true`,children:k+1}),(0,b.jsxs)(`div`,{className:`nb-proof-cells`,children:[sel(k,`s`,A.statements,`statement`),sel(k,`r`,A.reasons,`reason`),(rows[k].s>=0||rows[k].r>=0)&&(0,b.jsxs)(`p`,{className:`nb-proof-full`,children:[rows[k].s>=0?A.statements[rows[k].s].replace(/<[^>]+>/g,``):`…`,` `,(0,b.jsx)(`span`,{children:rows[k].r>=0?`(${A.reasons[rows[k].r].replace(/<[^>]+>/g,``)})`:``})]})]}),marks&&(0,b.jsx)(`span`,{className:h8(`nb-proof-mark`,marks[k].ok?`ok`:`no`),"aria-label":marks[k].ok?`Row ${k+1} correct`:`Row ${k+1} not right yet`,children:marks[k].ok?`✓`:`✗`})]},k))}),A.last&&(0,b.jsx)(`p`,{className:`text-sm text-muted-foreground`,children:A.last})]})}
/* Algebraic fraction in lowest terms: answer equivalent (checked first) and, as a single fraction,
   its numerator/denominator degrees are no higher than the simplified answer's (e.nd, e.dd). */
function nbPolyDeg(e){let m;try{m=rL(e)}catch(z){return null}if(!m)return null;let d=0;m.forEach(({m:mm})=>{let s=0;for(const k2 of Object.keys(mm))s+=mm[k2];d=Math.max(d,s)});return d}
function nbRatForm(t,A){let e=t;for(;e&&e.t===`paren`;)e=e.a;let neg=!1;for(;e&&(e.t===`neg`||e.t===`paren`);){if(e.t===`neg`)neg=!neg;e=e.a}let num=e,den=null;if(e&&e.t===`div`){num=e.a;den=e.b}const dn=nbPolyDeg(num),dd=den?nbPolyDeg(den):0;if(dn===null||dd===null)return{ok:!1,why:`Write your answer as one fraction: (top)/(bottom).`};if(dd>(A.dd??0)||dn>(A.nd??0))return{ok:!1,why:`Cancel the common factors.`};if(A.dd&&!den)return{ok:!1,why:`Write your answer as one fraction.`};return{ok:!0}}

/* radical form: uses a root sign and no fractional powers */
function nbRadForm(t){const fp=e=>!!e&&typeof e==`object`&&(e.t===`pow`&&(()=>{let v;try{v=JI(e.b,{})}catch(z){v=NaN}return!Number.isInteger(v)})()||fp(e.a)||fp(e.b));return nbHasFn(t)&&!fp(t)?{ok:!0}:{ok:!1,why:`Write it with a root sign (√ or ∛), not a fractional index.`}}

/* Task setting: Year 9 lists both courses as separate groups (current course first), so a teacher can set either. */
function nbTaskYears(ys){const out=[];for(const y of ys){if(y!==9){out.push({key:String(y),label:`Year ${y}`,topics:v6(y)});continue}
 const std=p6.filter(t=>t.year===9&&t.course!==`adv`),adv=nbSortT(p6.filter(t=>t.year===9&&(t.course===`adv`||NB_ADV_EXTRA.includes(t.id))));
 const g=[{key:`9a`,label:`Year 9 Advanced`,topics:adv},{key:`9s`,label:`Year 9 Standard`,topics:std}];if(nbCourse()!==`adv`)g.reverse();out.push(...g)}return out}
/* Printed proofs (worksheets): question shows Given / To prove, a blank table and the choice bank; key shows the model proof. */
const NB_PP_CSS=`.nb-pp-wrap{clear:both;margin-top:1.5mm}.nb-pp-wrap p{margin:.6mm 0}.nb-pp{width:100%;border-collapse:collapse;margin:1.5mm 0 2mm}.nb-pp th,.nb-pp td{border:.3mm solid #999;padding:1mm 2mm;text-align:left;font-size:9.5pt;vertical-align:top}.nb-pp.blank td{height:9mm}.nb-pp td:first-child,.nb-pp th:first-child{width:6mm;text-align:center}.nb-pp td:nth-child(3),.nb-pp th:nth-child(3){width:42%}.nb-pp-bank{display:grid;grid-template-columns:1fr 1fr;gap:4mm;font-size:8.5pt;break-inside:avoid}.nb-pp-bank ol{margin:.5mm 0 0;padding-left:5mm}.nb-pp-bank li{border:0;padding:0}`;
function nbProofPrint(a,key){const aim=/^Find/.test(a.toProve||``)?`Aim`:`To prove`,head=`<p><b>Given:</b> ${a.given}</p><p><b>${aim}:</b> ${a.toProve}</p>`;
 if(key)return`<div class="nb-pp-wrap"><table class="nb-pp"><thead><tr><th>#</th><th>Statement</th><th>Reason</th></tr></thead><tbody>${a.rows.map((x,i)=>`<tr><td>${i+1}</td><td>${a.statements[x.s]}</td><td>${a.reasons[x.r]}</td></tr>`).join(``)}</tbody></table></div>`;
 return`<div class="nb-pp-wrap">${head}<table class="nb-pp blank"><thead><tr><th>#</th><th>Statement</th><th>Reason</th></tr></thead><tbody>${a.rows.map((x,i)=>`<tr><td>${i+1}</td><td></td><td></td></tr>`).join(``)}</tbody></table><div class="nb-pp-bank"><div><b>Statements to choose from</b><ol type="a">${a.statements.map(s=>`<li>${s}</li>`).join(``)}</ol></div><div><b>Reasons to choose from</b><ol type="i">${a.reasons.map(s=>`<li>${s}</li>`).join(``)}</ol></div></div></div>`}
