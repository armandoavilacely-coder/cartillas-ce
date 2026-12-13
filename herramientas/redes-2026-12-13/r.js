const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const n of ['doc','pgn']){await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.waitForTimeout(600);await p.screenshot({path:n+'.png'});}
await b.close()})();
