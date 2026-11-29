// Dump the Year 9 Advanced course structure (chapters, skills, exercise numbers, paths, outcomes) to JSON.
// Usage: node tools/dump_adv_map.js build/test_main.html OUT.json
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [file, out] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.resolve(file)); await p.waitForFunction(() => window.__P6);
  const res = await p.evaluate(() => window.__P6.filter(t => t.year === 9).map(t => ({ id: t.id, course: t.course || null, num: t.num ?? null, title: t.title, ref: t.ref || null, outcomes: t.outcomes || [], testTime: t.testTime || null, test: (t.test || []).length,
    skills: t.skills.map(s => ({ id: s.id, title: s.title, lessonNo: s.lessonNo || null, ref: s.ref || null, path: s.nbPath || null, outcomes: s.outcomes || [], adv: !!s.nbAdv, tag: s.tag || null })) })));
  fs.writeFileSync(out, JSON.stringify(res, null, 1)); console.log(res.length, 'topics'); await b.close()
})();
