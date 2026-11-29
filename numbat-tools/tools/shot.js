// Usage: node tools/shot.js build/test_main.html OUTPREFIX [course=adv] [width=1280] [steps...]
// steps: "click:SELECTOR" | "wait:MS" | "shot:NAME" | "eval:JS"
const { chromium, devices } = require('playwright'); const path = require('path');
(async () => {
  const [file, pre, course = 'adv', width = '1280', ...steps] = process.argv.slice(2);
  const b = await chromium.launch();
  const dev = devices[width]; const ctx = await b.newContext(dev ? { ...dev } : { viewport: { width: +width, height: 900 }, deviceScaleFactor: 1 });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
  await p.addInitScript(c => { try { localStorage.setItem('numbat.y9course', c) } catch (e) {} }, course);
  await p.goto('file://' + path.resolve(file)); await p.waitForFunction(() => window.__P6, null, { timeout: 30000 }); await p.waitForTimeout(400);
  for (const s of steps) {
    const [k, ...r] = s.split(':'); const v = r.join(':');
    if (k === 'click') { await p.locator(v).first().click(); await p.waitForTimeout(500) }
    else if (k === 'wait') await p.waitForTimeout(+v);
    else if (k === 'eval') await p.evaluate(v);
    else if (k === 'shot') await p.screenshot({ path: `${pre}_${v}.png`, fullPage: false });
    else if (k === 'full') await p.screenshot({ path: `${pre}_${v}.png`, fullPage: true });
  }
  console.log('errors', errs); await b.close()
})();
