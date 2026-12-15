const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/presentacion.html');await p.waitForTimeout(800);
await p.pdf({path:'Presentacion-Momento-4-Fracking-Design.pdf',width:'420mm',height:'297mm',printBackground:true});await b.close()})();
