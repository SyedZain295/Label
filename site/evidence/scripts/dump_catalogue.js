const {chromium}=require('/home/claude/qa/node/node_modules/playwright-core');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file:///home/claude/'+(process.env.APP||'LabelGuide-v11.html'));
const g=await p.evaluate(()=>G.map(x=>({title:x.t,lang:x.l?'de':'en',jurisdiction:x.j,business:!!x.b,coverage:x.c,url:x.u})));
fs.writeFileSync('/home/claude/qa/final/catalogue_v11.json',JSON.stringify(g,null,1));await b.close();console.log(g.length)})();
