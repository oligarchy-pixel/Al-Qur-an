const {chromium}=require('playwright');
(async()=>{const qs=process.argv.slice(2);
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',proxy:{server:process.env.HTTPS_PROXY}});
const p=await b.newPage();
for(const q of qs){await p.goto('https://shamela.ws/search?q='+encodeURIComponent(q),{waitUntil:'networkidle',timeout:60000}).catch(()=>{});await p.waitForTimeout(1500);
const t=await p.evaluate(()=>document.body.innerText);console.log('#### '+q+'\n'+t.replace(/\n\s*\n/g,'\n').slice(0,2600));}
await b.close();})();
