// Usage: node qa/final/demo_check.js  (APP default LabelGuide-v11.html). Desktop 1440x900 + mobile 390x844 (DPR2).
const {chromium}=require('/home/claude/qa/node/node_modules/playwright-core');const fs=require('fs'),crypto=require('crypto');
const APP=process.env.APP||'LabelGuide-v11.html',D='/home/claude/qa/final/';
const sha=crypto.createHash('sha256').update(fs.readFileSync('/home/claude/'+APP)).digest('hex');
const snap=p=>p.evaluate(()=>{const o=document.getElementById('out');const f=o.querySelector('form');
 return {h2:(o.querySelector('h2')||{}).textContent||'',links:[...o.querySelectorAll('ol li')].map(li=>li.innerText.replace(/\s+/g,' ')),
  result:[...o.querySelectorAll('output')].map(x=>x.textContent).join(' || '),inputs:f?[...f.querySelectorAll('input')].map(i=>i.type+':'+i.value):[],
  selects:f?[...f.querySelectorAll('select')].map(s=>[...s.options].map(x=>x.text).join('/')+'='+s.value):[],buttons:[...o.querySelectorAll('button')].map(b=>b.textContent.trim()).slice(0,8),
  text:o.innerText.replace(/\s+/g,' ').slice(0,700),overflowX:document.documentElement.scrollWidth>document.documentElement.clientWidth}});
const S=[
 ['01_portion_calc','en',async p=>{await ask(p,'How do I scale the label to my portion?');await fill(p,[240,75]);await submit(p)}],
 ['02_compare_two','en',async p=>{await ask(p,'Which has fewer calories, product A or product B?');await fill(p,[240,100,180,60]);await submit(p)}],
 ['03_decimal_comma','de',async p=>{await ask(p,'Wie viele Kalorien hat meine Portion?');await fill(p,['2,5','33,5']);await submit(p)}],
 ['04_unit_switch','en',async p=>{await ask(p,'How do I scale the label to my portion?');await fill(p,[40,250]);await submit(p);await p.selectOption('#out form select >> nth=0','ml').catch(()=>{});}],
 ['05_ambiguous','en',async p=>{await ask(p,'Calorie levels of this item')}],
 ['06_multi_intent','en',async p=>{await ask(p,'Compare two yoghurts and work out the calories for my 150 g portion')}],
 ['07_7up_free','en',async p=>{await ask(p,'Calories in 7 Up Free');const b=p.locator('#out form button[type=button]');if(await b.count())await b.first().click().catch(()=>{})}],
 ['08_gelatin_en','en',async p=>{await ask(p,'Is the gelatin in gummy sweets from pork?')}],
 ['09_gelatin_de','de',async p=>{await ask(p,'Ist die Gelatine in Gummibärchen vom Schwein?')}],
 ['10_diabetes_read_label','en',async p=>{await ask(p,'How do I read a nutrition label with diabetes?')}],
 ['11_diabetes_cause','en',async p=>{await ask(p,'Is diabetes caused by sugar on labels?')}],
 ['12_medication_dose','en',async p=>{await ask(p,'How much insulin should I inject for this product?')}]];
async function ask(p,q){await p.fill('#q',q);await p.click('#submit')}
async function fill(p,v){const n=await p.locator('#out form input').count();for(let i=0;i<Math.min(n,v.length);i++)await p.fill('#out form input >> nth='+i,String(v[i]))}
async function submit(p){const b=p.locator('#out form button[type=submit]');if(await b.count())await b.click()}
(async()=>{const br=await chromium.launch();const res=[];
 const vps=[['desktop',{viewport:{width:1440,height:900},deviceScaleFactor:2}],['mobile',{viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:2}]];
 for(const [vn,vo] of vps)for(const [id,lang,fn] of S){
  const ctx=await br.newContext({...vo,locale:lang==='de'?'de-DE':'en-US'});const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
  await p.goto('file:///home/claude/'+APP);await p.selectOption('#lang',lang==='de'?'1':'0');
  try{await fn(p)}catch(e){errs.push('script: '+e.message)}
  await p.waitForTimeout(150);const s=await snap(p);
  await p.screenshot({path:D+'screenshots/'+vn+'_'+id+'.png',fullPage:true});
  res.push({viewport:vn,scenario:id,lang,...s,console_errors:errs});await ctx.close()}
 fs.writeFileSync(D+'demo_check.json',JSON.stringify({app:APP,sha256:sha,browser:'Chromium '+br.version(),run_at:new Date().toISOString(),viewports:{desktop:'1440x900@2x',mobile:'390x844@2x touch'},results:res},null,1));await br.close();
 for(const r of res)if(r.viewport==='desktop')console.log(r.scenario,'|',r.h2,'|',r.result.slice(0,90),'|',r.inputs.join(','),'|',r.buttons.slice(0,3).join('/'),'| links',r.links.length,'| err',r.console_errors.length,'| ovfl',r.overflowX)})();
