/* =====================================================================
   Year 9 Advanced review: one mixed-practice skill per chapter and a
   cumulative test for yearly exam revision (2–3 items per chapter, easy to hard).
   ===================================================================== */
{const byN={};for(const c of CHAPTERS)byN[c.n]=c;
 const mixSkills=[],test=[];
 const PICK={1:[[`y9a-alg-expand`,2],[`y9a-factmonic`,2],[`y9a-factfrac`,3]],2:[[`y9a-pyt-hyp`,2],[`y9a-surdaddsub`,2],[`y9a-surdmuldiv`,3]],3:[[`y9a-recurring`,3],[`y9-num-profit`,2]],4:[[`y9-trg-side`,2],[`y9-trg-angle`,2],[`y9-trgb-prob`,3]],5:[[`y9a-ind-neg`,2],[`y9a-fracind2`,1],[`y9-num-sci`,2]],6:[[`y9a-polygon`,2],[`y9a-transform`,2]],7:[[`y9a-eqfrac`,2],[`y9a-quadeq`,3],[`y9a-subject`,2]],8:[[`y9-fin-overtime`,2],[`y9-fin-payg`,2]],9:[[`y9-dat-centre`,2],[`y9-dat-compare`,2]],10:[[`y9-mea-circles`,2],[`y9-mea-sacyl`,2],[`y9a-pyramid`,2]],11:[[`y9a-cg-distance`,2],[`y9-cg-equation`,2],[`y9a-quadgraph`,3]],12:[[`y9a-prob-venn`,2],[`y9a-prob-tree`,3]],13:[[`y9a-cong-test`,2],[`y9a-sim-sides`,2],[`y9a-sim-area`,2]]};
 for(let n=1;n<=13;n++){const c=byN[n];if(!c)continue;const ex=c.skills.filter(s=>s.lessonNo&&/^\d/.test(s.lessonNo));const id=`y9a-mix${String(n).padStart(2,`0`)}`;
  mixSkills.push({id,title:`Chapter ${n} mix: ${c.title}`,nbNoNum:1,lessonNo:`Review`,ref:`NCM 9 Adv Chapter ${n}`,outcomes:c.outcomes,summary:`Mixed practice from every exercise in Chapter ${n}, for revision.`,learn:L5(`<p>A mixed set of questions from all of Chapter ${n} (${c.title}). Use it to revise before a test: if a question type trips you up, go back to that lesson.</p>`,ex.map(s=>`${s.lessonNo} ${s.title}`)),gen:function(L){return F(ex).gen(L)},levels:{1:`Foundation questions from the chapter`,2:`Standard questions from the chapter`,3:`Challenge questions from the chapter`},nbAdv:1});
  for(const[sid,lv]of PICK[n]||[]){const s=ex.find(z=>z.id===sid);if(s)test.push({skill:id,level:lv,gen:function(L){return s.gen(L)}})}}
 /* easy to hard: order the test by level, keeping chapter order within a level */
 test.sort((p,q)=>p.level-q.level);
 REVIEW={id:`y9a-review`,title:`Year 9 Advanced review`,ref:`NCM 9 Advanced: yearly review`,strand:`All strands`,outcomes:[...new Set(CHAPTERS.flatMap(c=>c.outcomes))],blurb:`Mixed revision from all 13 chapters, and a cumulative test for the yearly exam.`,colour:45,skills:mixSkills,test,testTime:90}}
