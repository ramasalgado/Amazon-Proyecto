const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/presentacion.html');
const o=await p.evaluate(()=>[...document.querySelectorAll('.pg')].map((e,i)=>{const lim=e.getBoundingClientRect().bottom-60;let m=0;e.querySelectorAll('.card,.dark,table,.flow,.foot,.sw,.cap').forEach(x=>m=Math.max(m,x.getBoundingClientRect().bottom));return [i+1,Math.round(lim-m)]}));
console.log(JSON.stringify(o));
await p.pdf({path:'Presentacion-Momento-4-Fracking-Design.pdf',width:'420mm',height:'297mm',printBackground:true});await b.close()})();
