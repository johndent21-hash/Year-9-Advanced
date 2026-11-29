// Regression: run every Year 7–9 skill at every level (N draws) and every topic test; compare topic lists.
// Usage: node tools/regress.js build/test_main.html verify/p6_orig.json [N=40]
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [file, origPath, nStr = '40'] = process.argv.slice(2); const n = +nStr;
  const b = await chromium.launch(); const p = await b.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(file)); await p.waitForFunction(() => window.__P6, null, { timeout: 30000 });
  const res = await p.evaluate((n) => {
    const P6 = window.__P6, NB = window.__NB, out = { genErrors: [], testErrors: [], counts: {}, topics: [] };
    for (const t of P6) {
      out.topics.push({ id: t.id, year: t.year, course: t.course || null, title: t.title, skills: t.skills.map(s => s.id) });
      if (t.year < 7) continue;
      for (const s of t.skills) for (const L of [1, 2, 3]) {
        window.__HU(L * 31 + s.id.length);
        for (let i = 0; i < n; i++) { try { const q = s.gen(L); if (!q || !q.prompt || !q.answer || !Array.isArray(q.steps)) { out.genErrors.push([t.id, s.id, L, 'bad shape']); break } } catch (e) { out.genErrors.push([t.id, s.id, L, String(e)]); break } }
        out.counts.levels = (out.counts.levels || 0) + 1;
      }
      try { const set = NB.aye(t); if (!set.length) out.testErrors.push([t.id, 'empty']); if (t.test && t.test.some(x => !t.skills.find(s => s.id === x.skill))) out.testErrors.push([t.id, 'test skill not in topic']); out.counts.tests = (out.counts.tests || 0) + 1 } catch (e) { out.testErrors.push([t.id, String(e)]) }
    }
    // course views
    NB.nbSetCourse('std'); out.std9 = NB.v6(9).map(t => t.id); NB.nbSetCourse('adv'); out.adv9 = NB.v6(9).map(t => t.id); NB.nbSetCourse('std');
    return out
  }, n);
  const orig = JSON.parse(fs.readFileSync(origPath));
  const now = res.topics.filter(t => t.course !== 'adv');
  const diff = [];
  const byId = Object.fromEntries(now.map(t => [t.id, t]));
  for (const t of orig) { const u = byId[t.id]; if (!u) { diff.push('missing ' + t.id); continue } const a = t.skills.map(s => s.id).join(','), c = u.skills.join(','); if (a !== c) diff.push('skills differ ' + t.id); if (u.title !== t.title) diff.push('title differs ' + t.id) }
  if (now.length !== orig.length) diff.push(`topic count ${now.length} vs ${orig.length}`);
  console.log(JSON.stringify({ levelsRun: res.counts.levels, testsBuilt: res.counts.tests, genErrors: res.genErrors.slice(0, 20), nGenErrors: res.genErrors.length, testErrors: res.testErrors, std9: res.std9, adv9: res.adv9, listDiffs: diff, pageErrors: errs.slice(0, 5) }, null, 1));
  await b.close()
})();
