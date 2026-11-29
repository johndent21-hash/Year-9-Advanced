// Dump topic/skill metadata from a test copy.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const file = process.argv[2], out = process.argv[3];
  const b = await chromium.launch();
  const p = await b.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(file));
  await p.waitForFunction(() => window.__P6, null, { timeout: 30000 });
  const data = await p.evaluate(() => window.__P6.map(t => ({
    id: t.id, year: t.year, num: t.num, title: t.title, ref: t.ref, refA: t.refA, strand: t.strand, outcomes: t.outcomes, blurb: t.blurb,
    test: t.test ? (Array.isArray(t.test) ? 'array' : Object.keys(t.test)) : null,
    skills: t.skills.map(s => ({ id: s.id, title: s.title, ref: s.ref, refA: s.refA, lessonNo: s.lessonNo, tag: s.tag, outcomes: s.outcomes, levels: s.levels, hasLearn: !!s.learn, nKP: s.learn && s.learn.keyPoints ? s.learn.keyPoints.length : 0 }))
  })));
  require('fs').writeFileSync(out, JSON.stringify(data, null, 1));
  console.log('topics', data.length, 'errors', errs.slice(0, 5));
  await b.close();
})();
