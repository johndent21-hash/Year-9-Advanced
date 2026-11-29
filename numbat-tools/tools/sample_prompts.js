// Sample plain-text prompts from every Year 9 Advanced-view skill (N per level) for coverage mapping.
// Usage: node tools/sample_prompts.js build/test_main.html OUT.json [N=40]
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [file, out, nStr = '40'] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.resolve(file)); await p.waitForFunction(() => window.__P6);
  const res = await p.evaluate((n) => { const NB = window.__NB; NB.nbSetCourse('adv'); const o = {};
    const strip = h => String(h || '').replace(/<svg[\s\S]*?<\/svg>/g, ' [diagram] ').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
    for (const t of NB.v6(9)) for (const s of t.skills) { if (o[s.id]) continue; const set = new Set();
      for (const L of [1, 2, 3]) for (let i = 0; i < n; i++) { try { const q = s.gen(L); set.add(`L${L} ` + strip(q.prompt) + (q.answer && q.answer.options ? ' || ' + q.answer.options.map(strip).join(' | ') : '')) } catch (e) {} }
      o[s.id] = { topic: t.id, title: s.title, lessonNo: s.lessonNo || null, prompts: [...set] } }
    NB.nbSetCourse('std'); return o }, +nStr);
  fs.writeFileSync(out, JSON.stringify(res, null, 1)); console.log(Object.keys(res).length, 'skills'); await b.close()
})();
