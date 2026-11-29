const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text())});
await p.goto('file://'+path.resolve(process.argv[2]));await p.waitForFunction(()=>window.__P6,null,{timeout:30000});
const r=await p.evaluate(()=>{const N=window.__NB;const std=N.v6(9).map(t=>t.id);N.nbSetCourse('adv');const adv=N.v6(9).map(t=>t.id);const b=N.b6('y9-alg-addsub');const res={std,adv,b6adv:b&&b.topic.id,lab:b&&b.skill.lessonNo};N.nbSetCourse('std');res.b6std=N.b6('y9-alg-addsub').topic.id;
const sk=window.__P6.find(t=>t.id==='y9a-ch01').skills;res.sk=sk.map(s=>[s.id,s.ref,s.tag,s.nbPath]);res.q=sk[1].gen(2).prompt.slice(0,80);
const CL=window.__CL;const a={kind:'expr',expr:'2*sqrt(13)',form:'surd'};res.cl=['2√13','√52','2sqrt(13)','7.2111','2√13+0','√4√13','2 √ 13','4√13/2'].map(v=>[v,JSON.stringify(CL(a,v))]);return res});
console.log(JSON.stringify(r,null,1));console.log('errors',errs);await b.close()})();
