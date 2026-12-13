const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/ebook.html');await p.waitForTimeout(600);await p.screenshot({path:'ebook.png'});await b.close()})();
