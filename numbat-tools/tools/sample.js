// Usage: node tools/sample.js build/test_main.html skillId[,skillId...] [n per level]
const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('PAGEERR',String(e)));
await p.goto('file://'+path.resolve(process.argv[2]));await p.waitForFunction(()=>window.__P6,null,{timeout:30000});
const ids=process.argv[3].split(','),n=+(process.argv[4]||6);
const out=await p.evaluate(([ids,n])=>{const strip=h=>String(h||'').replace(/<sup>(.*?)<\/sup>/g,'^$1').replace(/<div class="big">/g,' ⟨').replace(/<\/div>/g,'⟩ ').replace(/<svg[\s\S]*?<\/svg>/g,'[SVG]').replace(/<[^>]+>/g,'').replace(/\s+/g,' ').trim();
const all={};for(const t of window.__P6)for(const s of t.skills)all[s.id]=all[s.id]||s;const r=[];
for(const id of ids){const s=all[id];if(!s){r.push('MISSING '+id);continue}r.push(`### ${id} | ${s.title} | levels ${JSON.stringify(s.levels)}`);
 for(const L of [1,2,3]){window.__HU(1000+L);for(let i=0;i<n;i++){let q;try{q=s.gen(L)}catch(e){r.push(`  L${L} ERROR ${e}`);continue}const a=q.answer;const ans=a.kind==='mc'?'MC['+a.options.map((o,j)=>(j===a.correct?'*':'')+strip(o)).join(' | ')+']':a.kind==='expr'?a.expr+' ('+a.form+')':a.kind==='frac'?a.n+'/'+a.d:a.kind==='num'?a.value+(a.dp!=null?' dp'+a.dp:''):JSON.stringify(a);r.push(`  L${L}: ${strip(q.prompt).slice(0,220)}${q.diagram?' [DIAGRAM]':''} => ${ans}`)}}}
return r.join('\n')},[ids,n]);console.log(out);await b.close()})();
