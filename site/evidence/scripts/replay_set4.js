// Usage: node qa/final/replay_set4.js   (env APP default LabelGuide-v11.html, run from anywhere)
// Replays the 24 frozen Set 4 questions through the real UI (Chromium) and records everything needed for grading.
const {chromium}=require('/home/claude/qa/node/node_modules/playwright-core');
const fs=require('fs'),crypto=require('crypto');
const APP=process.env.APP||'LabelGuide-v11.html',D='/home/claude/qa/';
const sha=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const H=JSON.parse(fs.readFileSync(D+'holdout_v12_public.json')).questions;
(async()=>{
 const b=await chromium.launch();const ver=b.version();const rows=[];
 for(const h of H){
  const p=await b.newPage({viewport:{width:1440,height:900}});const errs=[];p.on('pageerror',e=>errs.push(String(e)));
  await p.goto('file:///home/claude/'+APP);
  await p.selectOption('#lang',h.language==='de'?'1':'0');await p.fill('#q',h.question);await p.click('#submit');
  const r=await p.evaluate(({lang})=>{
   const items=[...document.querySelectorAll('#out ol li')].map(li=>{const a=li.querySelector('a');const g=G.find(x=>x.t===(a&&a.textContent));
     return {title:a?a.textContent:'',href:a?a.getAttribute('href'):'',guide_lang:g?(g.l?'de':'en'):'?',text:li.innerText.replace(/\s+/g,' ').slice(0,300)}});
   const same=G.filter(g=>g.l===lang);
   const task=topics.find(x=>x.key===active);
   const bT=task?same.find(g=>(g.c[task.key]||0)>0):null;
   const out=document.querySelector('#out');
   return {active,items,baselineLang:same[0].t,baselineTopic:bT?bT.t:null,outText:out?out.innerText.replace(/\s+/g,' ').slice(0,600):''};
  },{lang:h.language==='de'?1:0});
  rows.push({id:h.id,ui_language:h.language,question:h.question,expected_topic:h.topic,source_url:h.source_url,criterion:h.useful_first_guide_must_explain,detected_topic:r.active,guides:r.items,baseline_language_first:r.baselineLang,baseline_topic_first:r.baselineTopic,out_text:r.outText,js_errors:errs});
  await p.close();
 }
 await b.close();
 const o={app:APP,app_sha256:sha('/home/claude/'+APP),holdout_sha256:sha(D+'holdout_v12_public.json'),original_grades_sha256:sha(D+'grades_v12_public.json'),browser:'Chromium '+ver,run_at:new Date().toISOString(),rows};
 fs.writeFileSync(process.env.REPLAY_OUT||(D+'final/replay_set4.json'),JSON.stringify(o,null,1));
 console.log(o.app_sha256,o.browser,rows.length);
})();
