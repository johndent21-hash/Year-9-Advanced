# Numbat Y9 Advanced build — working notes (read me after any context reset)

## Paths
- Work dir: /home/user/work ; orig artifacts: orig/main.html, orig/v5.html (unwrapped), orig/main.js (module JS), orig/layer.js (readable layer excerpt)
- Artifacts: main https://claude.ai/artifact/NHrcC9eBrYkDQ8f8CXFiYU (shared, live!) ; v5 https://claude.ai/artifact/GwUeiye8oD7Yj6v7MvTbbR (private)
- Service skeleton prefix/suffix stripped by script in session (see tools/unwrap.py if written). Unwrapped main starts `<title>Numbat Maths 1–9</title>`, v5 starts `<style id="numbat-v5">`.
- main vs v5: identical JS except home-page copy (w_e "Try it now"/"Have a go", T_e cards, E_e headings). Patches must apply to both.
- PDFs text: work/pdf/ChapterN.txt (layout), cN.txt (raw collapsed). NESA: work/nesa/s5.json (41 focus areas, dot points), tools/nesa_extract.py
- Test harness: tools/mktest.py (inserts window.__P6=p6;window.__CL=CL; after nbMoreVar(p6);), tools/dump.js (dumps p6 meta)
- numbat-tools branch claude/wonderful-turing-rfjwfx does NOT exist -> build fresh tooling, commit to Year-9-Advanced numbat-tools/ on branch claude/year-9-advanced-numbat-wshbru

## Decisions
- User chose TEXTBOOK SCOPE: omitted Path dot points -> "Year 10" in coverage table.
- EQU-P-01 label confirmed: Path: Adv ("solves monic quadratic equations, linear inequalities and cubic equations ax^3=k").
- Book chapter titles: 1 Products and factors; 2 Surds and Pythagoras' theorem; 3 Numeracy and calculation; 4 Trigonometry; 5 Indices; 6 Geometry and networks; 7 Equations; 8 Earning money; 9 Analysing data; 10 Surface area and volume; 11 Coordinate geometry and graphs; 12 Probability; 13 Congruent and similar figures
- Topics 14-18: 14 y9-trig-b covered by book (4.08-4.10). 15 compound, 16 box/SD, 17 bivariate, 18 nonlinear(exponentials) NOT covered -> show after chapters in Adv view.
- Path labels: Adv: ALG-P-01/02, IND-P-01/02, EQU-P-01/02, NLI-P-01, LIN-P-01, PRO-P-01, FNC, LOG, TRG-P-02; Stn+Adv: VOL-P-01, ARE-P-01, DAT-P-01, RAT-P-01/02, TRG-P-01; Adv+Ext: POL-P-01; Ext only: GEO-P-01/02, CIR-P-01; Stn only: NET-P-01

## Omitted Path dot points (-> Year 10)
EQU-P-01 inequalities(3); EQU-P-02 completing square, quad formula, method choice, verify, discriminant, formula quadratics, word problems, reducible, simultaneous(5); IND-P-02 rationalising; LIN-P-01 general form, intercepts any form, point-gradient, 2-point, parallel/perp, symmetry of graphs; NLI-P-01 k(x-b)^2+c, exponentials ka^x+c, hyperbolas, circle (x-a)^2, completing square circle, identify graphs, intersections, cubic/power curves; RAT-P-01 inverse variation; VOL-P-01 spheres/hemispheres; GEO-P-01 volume ratio a^3:b^3; DAT-P-01 statistical inquiry; NET-P-01 Eulerian trails (partial).

## Progress log
- (update as chapters complete)

## App internals (bundle names) — integration points
- Pipeline string (once): `nbRebuild(p6);nbFixEx();nbStage5(p6);nbTextbook(p6);nbMoreVar(p6);var y6=new Map;for(let e of[...p6,...l6])for(let t of e.skills)y6.set(t.id,{skill:t,topic:e});function b6(e){return y6.get(e)}`
- v6(e) year topics: used by k6 (home tile), Aye (year page), $be (parent), vxe (teacher class report), yxe (task setting, optgroups m6.map), Cxe (student page in teacher view)
- p6 loops: stats at ~3048449 `o=p6.filter(t=>t.skills.every(...mastered))`, `s=p6.filter(t=>t.skills.some(...))`
- b6 users: Dve insights, C5 item titles (recent), _ye games sets, jbe lesson route. x6 topic lookup (+l6 science).
- nbMoreVar wraps EVERY skill per topic occurrence (s.gen=...), builds blueprint test getter for topics w/o test (t.nbBp). Edge-regen + "Answer:" step.
- Test: topic.test = [{skill:id, level, gen?}] (UU helper). aye(topic) builds test set; Dxe intro page (text "N questions in the same order as the textbook’s chapter test.")
- Card number: Bye(e)= ref matches a7=/^NCM (\d+) Ex / -> strip; else lessonNo ?? index+1. Chips s7: ref, refA, tag extension/extra.
- $7 = answer input component (mc branch after 3 useEffects in `if(...,g.kind===\`mc\`){`); Yye(answer,year,prompt) = keypad layout per kind (expr symbols [...letters,m7,p7,h7,g7,_7,v7,y7]); d7(label,insert,title) key maker.
- CL(answer,string) marker; expr: KI parse (tokenizer ide: single-letter vars! 'sqrt' = s*q*r*t — NOT a real sqrt), JI eval, YI vars, ZI numeric equivalence, forms lL/ode/uL/...; TL/r7/i7 answer display.
- Practice Obe: state Te idle/wrong/right; 2 tries; i7(q) "The answer is"; steps shown as Worked solution (n7).
- Year page Aye: year tabs m6.map; topics nbSortT(v6(l)) -> jye tile, number nbTopicNum(e) (e.num first).
- Layout S6({children:e}) header (x_e Maths|Science tabs, Class games, worksheet, Parents, Topics). v5 sidebar = this header restyled.
- Worksheets: per-skill NbSkillPrint on lesson page (works for any skill); /worksheet page Hxe from qM book sets (games makers) -> needs ncm9a book for Adv multi-set worksheets.
- qM books: ncm7, ncm8, ncm9s; chapters with sets {id, exercise, lessons:[skillIds], makers}. QM(topicId) finds chapter via chapter.topics.
- Storage helpers: hc(key) get, gc(key,val) set (null removes), _c/vc JSON. Sample class: H8 = Y7 topic ids.
- React: `_` = React ns ((0,_.useState)), `b` = jsx runtime (b.jsx/b.jsxs), `ii` = Link, h8 = classnames, g8 = HTML renderer component, _8 = diagram renderer (svg,note).

## Workflow per chapter (established on Ch1)
1. `python3 tools/stems.py N` (question types per exercise); `python3 tools/ex.py N EX` for detail; render page images with pdftoppm if fractions unclear (pdf page = printed page − 1).
2. `node tools/sample.js build/test_main.html ids 4` to see Std skill coverage.
3. Write src/adv/1N_chNN.js: generators C<N>.*, meta {op,q,...} (verify ops: tools/verify.py + tools/verify_ops/*.py), CHAPTERS.push({...test,testTime,sc,pp}).
   - REUSE(stdId, ex) when Std covers all types; ADVS({id:'y9a-…',ex,gen:mixG(stdGen(id),[[L,p,g]])}) for variants; UPD(y9aId,{gen,learn,levels}) to improve existing y9a skills in place.
   - Inside nbY9Adv, `T` = topics array (use TB() for bracketed negatives). Use binH/binP to keep term order.
4. `python3 tools/build.py && node tools/dump_q.js build/test_main.html verify/chNN.json chNN 300 && python3 tools/verify.py verify/chNN.json --report verify/report_chNN.md` → must be all zeros.
## Progress log
- Ch1 DONE (17 skills incl SkillCheck+PP; 15300 q; 0 mismatches/marker/MC/steps issues). Test 18 items, 50 min.
- Ch2 DONE (11 skills; 9900 q; all zero). Typed surds (SURD/form surd, entire) live. y9a-surdsimp/addsub/muldiv rebuilt (typed).
- Ch3 DONE (8 skills; 7200 q; all zero). MCH = MC dedup by HTML (dot notation).
- Ch4 DONE (all REUSE + SC + PP04; 10800 q; zero).
- Ch5 DONE (13 skills; 11700 q; zero). Marker fix ZI tiny values (patch 'zi'). REUSE copies clean hyphen-minus in steps. Forms: indexForm, radical.
- Ch6 DONE (10 skills; 9000 q; zero). Proof UI verified desktop+phone (fixed empty-parse bug; full-text captions; Aim label). Test copies now wrapped with service skeleton (viewport meta).
- Ch7 DONE (11 skills; 9900; zero). pi parsing fix in app (patch ide). Ch8 DONE (REUSE all + PP08; 6300; zero).
- Ch9 DONE (8 skills; 7200; zero; NOTE y9-dat-bias Std low variety 6-11 per level: written scenario bank — report).
- Ch10 DONE (12 skills; 10800; zero; y9a-pyramid rebuilt with diagrams; NOTE Std y9-mea-precision L1 variety 18).
- Ch11 DONE (15 skills; 13500; zero; quadgraph & circle rebuilt with plotted graphs).
- Ch12 DONE (7 skills; 6300; zero). Venn set-notation variant; 12.05 combined tree card.
- Ch13 DONE (10800; zero). Review topic y9a-review (13 mixes, 32-item test, 90 min) DONE (11700; zero).
- Screens main: course/chapter/lesson/diagram/surd/proof/test/teacher reviewed. Next: v5 shots, teacher side, publish, Drive v2, repo sync.
- Final fixes: parallel arrows (PAR helper) on Ch6/Ch13 diagrams; teacher task select lists both Y9 courses (nbTaskYears);
  teacher/parent pages re-render in place on course change (NbKeyed no remount on /teacher*, /parent; nbUseCourse in vxe/Cxe/$be/yxe);
  printed worksheets handle proofs (nbProofPrint, NB_PP_CSS); NbCourseHint on Y9 topic pages outside the chosen course.
- Final verification: all 14 sets zero mismatches (verify/all.log); regression 1701 levels, 57 tests, no list diffs.
- PUBLISHED: main v45 (1795951934-1560), v5 v7 (1795951925-6f35); capabilities downloads kept; live re-read + loaded OK.
- Drive: Yr7-9_Numbat_Maths_Textbook_Exercise_Coverage_v2 (1xdZ7c8lwabq4b74M_vh8u0st4UBxoPS96COh6vGMOjo) in Numbat Maths folder;
  tabs Summary (formulas), Coverage (Adv rows D337:F453), NESA (355 dot points; tools/nesa_map.py).
- NOT DONE (optional): ncm9a class-games book -> /worksheet multi-set page, exit tickets, class games have no Advanced chapters.
- Pre-existing (not fixed): teacher-page header overflows at <=365px in main and v5 (Topics button clipped).
