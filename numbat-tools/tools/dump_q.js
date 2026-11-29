// Generate questions for skills and run marker acceptance tests in the page.
// Usage: node tools/dump_q.js build/test_main.html OUT.json [ids|adv|chNN] [N=300]
// Output: JSON {skill: {level: [ {prompt, plain, answer, steps, meta, diagram, note, suffix, prefix, accept:[[str,res]], reject:[[str,res]]} ]}}
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [file, out, sel = 'adv', nStr = '300'] = process.argv.slice(2); const n = +nStr;
  const b = await chromium.launch(); const p = await b.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + path.resolve(file)); await p.waitForFunction(() => window.__P6, null, { timeout: 30000 });
  const res = await p.evaluate(([sel, n]) => {
    const P6 = window.__P6, CL = window.__CL, HU = window.__HU, R7 = window.__R7;
    const plain = h => String(h ?? '').replace(/<svg[\s\S]*?<\/svg>/g, ' ').replace(/<sup class="root-idx">3<\/sup><span class="rs">√<\/span>/g, '∛').replace(/<sup>(.*?)<\/sup>/g, '^$1').replace(/<span class="fn">([\s\S]*?)<\/span><span class="fd">([\s\S]*?)<\/span>/g, '[$1]/[$2]').replace(/<[^>]+>/g, '').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
    let skills = [];
    const adv = P6.filter(t => t.course === 'adv');
    if (sel === 'adv') { const seen = new Set(); for (const t of adv) for (const s of t.skills) if (s.nbAdv && !seen.has(s.id)) { seen.add(s.id); skills.push(s) } }
    else if (/^ch\d+$/.test(sel)) { const t = adv.find(t => t.id === 'y9a-' + sel); skills = t ? t.skills.slice() : [] }
    else { const all = {}; for (const t of [...adv, ...P6]) for (const s of t.skills) all[s.id] = all[s.id] || s; skills = sel.split(',').map(id => all[id]).filter(Boolean) }
    const swapFactors = s => { const m = s.match(/^(-?\d*)((?:\([^()]*\)(?:\^\d+)?)+)$/); if (!m) return null; const parts = m[2].match(/\([^()]*\)(?:\^\d+)?/g); if (parts.length < 2) return null; return m[1] + parts.slice().reverse().join('') };
    const accepts = (q) => { const a = q.answer, r = []; switch (a.kind) {
      case 'num': { const v = a.dp != null ? (Math.sign(a.value) || 1) * Number(Math.round(Number(Math.abs(a.value) + 'e' + a.dp)) + 'e-' + a.dp) : a.value; const fmtv = x => { let t = String(Number(x.toPrecision(12))); if (/e/.test(t)) t = Number(x.toPrecision(12)).toFixed(20).replace(/0+$/, '').replace(/\.$/, ''); return t }; r.push(a.dp != null ? v.toFixed(a.dp) : fmtv(v)); if (v < 0) r.push('−' + (a.dp != null ? Math.abs(v).toFixed(a.dp) : String(Math.abs(v)))); break }
      case 'frac': { const g = (x, y) => { x = Math.abs(x); y = Math.abs(y); for (; y;)[x, y] = [y, x % y]; return x }; const k = g(a.n, a.d) || 1, nn = a.n / k, dd = a.d / k; if (a.mixed && Math.abs(nn) > dd && dd !== 1) r.push(`${nn < 0 ? '-' : ''}${Math.floor(Math.abs(nn) / dd)} ${Math.abs(nn) % dd}/${dd}`); else r.push(dd === 1 ? String(nn) : `${nn}/${dd}`); break }
      case 'expr': { r.push(a.expr, a.expr.replace(/\s+/g, ''), a.expr.replace(/-/g, '−').replace(/\*/g, '×')); if (a.showText) r.push(a.showText); if (a.form === 'factorised') { const s2 = swapFactors(a.expr.replace(/\s+/g, '')); if (s2) r.push(s2) } break }
      case 'nums': r.push(a.values.join(', '), a.values.slice().reverse().join(', ')); break;
      case 'point': r.push(`(${a.x}, ${a.y})`); break;
      case 'mc': r.push(String(a.correct)); break;
      case 'text': r.push(a.accept[0]); break;
      case 'proof': r.push(a.rows.map(x => `${x.s},${x.r}`).join(';')); break;
      case 'ratio': r.push(a.parts.join(' : ')); break;
      default: if (a.example) r.push(a.example) } return r };
    const rejects = (q) => { const a = q.answer, r = []; switch (a.kind) {
      case 'num': r.push(String(a.value + (Math.abs(a.value) < 1 ? 0.5 : 1)), String(-a.value || 1)); break;
      case 'frac': r.push(`${a.n + 1}/${a.d}`); break;
      case 'expr': { const m = a.expr.match(/\d+/); if (m) r.push(a.expr.replace(m[0], String(+m[0] + 1))); r.push(a.expr + ' + 1'); if (q.meta && q.meta.bad) r.push(...q.meta.bad); break }
      case 'mc': for (let i = 0; i < a.options.length; i++) if (i !== a.correct) r.push(String(i)); break;
      case 'nums': r.push(a.values.map(v => v + 1).join(', ')); break;
      case 'point': r.push(`(${a.y + 1}, ${a.x})`); break;
      case 'proof': { const rows = a.rows.map(x => [x.s, x.r]); if (rows.length) { rows[rows.length - 1][1] = (rows[rows.length - 1][1] + 1) % a.reasons.length; r.push(rows.map(x => x.join(',')).join(';')) } break }
    } return r };
    const OUT = {};
    for (const s of skills) { OUT[s.id] = { title: s.title, ref: s.ref, levels: {} };
      for (const L of [1, 2, 3]) { const arr = []; HU(7919 * L + s.id.length * 101);
        for (let i = 0; i < n; i++) { let q; try { q = s.gen(L) } catch (e) { arr.push({ error: String(e) }); continue }
          const acc = accepts(q).map(v => [v, CL(q.answer, v)]), rej = rejects(q).map(v => [v, CL(q.answer, v)]);
          let shown = ''; try { shown = R7(q.answer) } catch (e) { shown = 'R7ERR ' + e }
          arr.push({ prompt: q.prompt, plain: plain(q.prompt), answer: q.answer, steps: q.steps, plainSteps: (q.steps || []).map(plain), hint: q.hint, meta: q.meta, diagram: q.diagram || null, note: q.note || null, suffix: q.suffix || null, prefix: q.prefix || null, calc: q.calc || null, accept: acc, reject: rej, shown: plain(shown) }) }
        OUT[s.id].levels[L] = arr } }
    return OUT }, [sel, n]);
  fs.writeFileSync(out, JSON.stringify(res)); console.log('skills', Object.keys(res).length, 'pageerrors', errs.slice(0, 3)); await b.close()
})();
