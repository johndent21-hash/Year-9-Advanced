/* =====================================================================
   Assemble the Advanced course: 13 chapters in book order, then the
   Year 9 core topics the book does not cover, then the review topic.
   ===================================================================== */
const pad2=n=>String(n).padStart(2,`0`);
const SCK=(c)=>{const ids=c.sc.filter(id=>STD[id]);const outs=[...new Set(ids.flatMap(id=>STD[id].outcomes||[]))];return{id:`y9a-sc${pad2(c.n)}`,title:`SkillCheck: ready for Chapter ${c.n}?`,nbNoNum:1,lessonNo:`SkillCheck`,ref:`NCM 9 Adv SkillCheck ${c.n}`,outcomes:outs,summary:`A short readiness quiz (10 questions) on the Year 8 skills this chapter builds on.`,learn:L5(`<p>Before you start Chapter ${c.n}, check you can still do the Year 8 skills it builds on. If a question type trips you up, go back to that Year 8 lesson first.</p>`,ids.map(id=>`Year 8: ${STD[id].title}`)),gen:function(L){const s=STD[F(ids)];return s.gen(Math.min(L,2))},levels:{1:`Year 8 basics`,2:`Year 8 skills at the standard level`,3:`Year 8 skills at the standard level`},nbLevels:[1,1,1,1,1,2,2,2,2,2],nbAdv:1}};
const ADV_TOPICS=[];
for(const c of CHAPTERS.sort((a,b2)=>a.n-b2.n)){const sk=[];c.sc&&sk.push(SCK(c));sk.push(...c.skills);c.pp&&sk.push({...c.pp,nbNoNum:1,lessonNo:`Power plus`,ref:`NCM 9 Adv Power plus ${c.n}`,tag:`extension`,nbAdv:1});
 const t={id:`y9a-ch${pad2(c.n)}`,course:`adv`,year:9,num:c.n,title:c.title,ref:`NCM 9 Adv Chapter ${c.n}`,strand:c.strand,outcomes:c.outcomes,blurb:c.blurb,colour:c.colour,skills:sk,testTime:c.testTime};
 if(c.test&&c.test.length)t.test=c.test;ADV_TOPICS.push(t)}
/* core topics not in the book: numbered after the chapters in the Advanced view */
NB_ADV_EXTRA.forEach((id,i)=>{const t=TOP(id);if(t)t.nbAdvNum=14+i});
if(typeof REVIEW!==`undefined`&&REVIEW)ADV_TOPICS.push({...REVIEW,course:`adv`,year:9,num:14+NB_ADV_EXTRA.length});
T.push(...ADV_TOPICS);
