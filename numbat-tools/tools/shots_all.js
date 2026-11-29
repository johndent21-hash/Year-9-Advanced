// Screenshots of key Advanced-course scenarios at several viewports.
// Usage: node tools/shots_all.js build/test_main.html OUTDIR [scenario,...]
const { chromium, devices } = require('playwright'); const path = require('path'); const fs = require('fs');
const VP = { desktop: { viewport: { width: 1280, height: 860 }, deviceScaleFactor: 1 }, w360: { viewport: { width: 360, height: 760 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true }, iphone13: devices['iPhone 13'], s9: devices['Galaxy S9+'] };
const force = (topic, skill, test) => `(()=>{const t=window.__P6.find(t=>t.id==="${topic}");const s=t.skills.find(s=>s.id==="${skill}");const o=s.gen;s.gen=function(L){for(let i=0;i<500;i++){const q=o.call(this,[1,2,3][i%3]);if(${test})return q}return o.call(this,L)}})()`;
const SC = {
  course: [['click', 'text=Year 9 >> nth=0'], ['wait', 500], ['shot']],
  chapter: [['click', 'text=Year 9 >> nth=0'], ['click', 'a[href="/topic?id=y9a-ch02"]'], ['wait', 500], ['shot']],
  lesson: [['click', 'text=Year 9 >> nth=0'], ['click', 'a[href="/topic?id=y9a-ch01"]'], ['click', 'a[href="/lesson?id=y9a-factmonic&tab=learn"]'], ['wait', 700], ['shot']],
  diagram: [['eval', force('y9a-ch02', 'y9a-pyt-hyp', 'q.diagram&&q.answer.form==="surd"')], ['click', 'text=Year 9 >> nth=0'], ['click', 'a[href="/topic?id=y9a-ch02"]'], ['click', 'a[href="/lesson?id=y9a-pyt-hyp&tab=practice"]'], ['click', 'text=Start practice set'], ['wait', 600], ['shot']],
  surd: [['eval', force('y9a-ch02', 'y9a-surdaddsub', 'q.answer.form==="surd"')], ['click', 'text=Year 9 >> nth=0'], ['click', 'a[href="/topic?id=y9a-ch02"]'], ['click', 'a[href="/lesson?id=y9a-surdaddsub&tab=practice"]'], ['click', 'text=Start practice set'], ['wait', 600], ['type', '5√2'], ['wait', 300], ['shot']],
  proof: [['eval', force('y9a-ch13', 'y9a-cong-proof', 'q.answer.kind==="proof"')], ['click', 'text=Year 9 >> nth=0'], ['click', 'a[href="/topic?id=y9a-ch13"]'], ['click', 'a[href="/lesson?id=y9a-cong-proof&tab=practice"]'], ['click', 'text=Start practice set'], ['wait', 600], ['shot']],
  test: [['click', 'text=Year 9 >> nth=0'], ['click', 'a[href="/topic?id=y9a-ch07"]'], ['click', 'a[href="/test?id=y9a-ch07"]'], ['wait', 500], ['shot', 'intro'], ['click', 'text=Start the test'], ['wait', 600], ['shot']],
  teacher: [['click', 'a[href="/teacher"] >> nth=0'], ['wait', 800], ['shot']],
};
(async () => {
  const [file, out, only] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const errs = [];
  for (const [sc, steps] of Object.entries(SC)) {
    if (only && !only.split(',').includes(sc)) continue;
    for (const [vn, vp] of Object.entries(VP)) {
      const ctx = await b.newContext({ ...vp }); const p = await ctx.newPage();
      p.on('pageerror', e => errs.push(`${sc}/${vn}: ${e}`));
      await p.addInitScript(() => { try { localStorage.setItem('numbat.y9course', 'adv') } catch (e) {} });
      await p.goto('file://' + path.resolve(file)); await p.waitForFunction(() => window.__P6, null, { timeout: 30000 }); await p.waitForTimeout(300);
      try {
        for (const [k, v, w] of steps) {
          if (k === 'click') { await p.locator(v).first().click({ timeout: 8000 }); await p.waitForTimeout(400) }
          else if (k === 'wait') await p.waitForTimeout(v);
          else if (k === 'eval') await p.evaluate(v);
          else if (k === 'type') { const inp = p.locator('input.answer-input').first(); await inp.click(); await inp.fill(v) }
          else if (k === 'shot') await p.screenshot({ path: `${out}/${sc}${v ? '-' + v : ''}_${vn}.png`, fullPage: false });
        }
      } catch (e) { errs.push(`${sc}/${vn}: step failed ${String(e).slice(0, 160)}`); await p.screenshot({ path: `${out}/${sc}_${vn}_FAIL.png` }) }
      await ctx.close();
    }
  }
  console.log(JSON.stringify(errs, null, 1)); await b.close()
})();
