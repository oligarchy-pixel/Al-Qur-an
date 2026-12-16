const { chromium } = require('playwright'); const path=require('path'),fs=require('fs');
(async()=>{const br=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',args:['--disable-gpu']});const pg=await br.newPage();
await pg.goto('file://'+path.resolve(__dirname,'index.html'));await pg.waitForTimeout(400);
const B=await pg.evaluate(()=>B.map(b=>({t:b.t,m:b.m,head:b.head||'',copy:b.copy||b.text||b.q||b.title||b.lbl||b.name||'',codes:b.codes})));
const f=t=>{const m=Math.floor(t/60),s=(t-m*60).toFixed(1).padStart(4,'0');return String(m).padStart(2,'0')+':'+s};
const codes=new Set(B.flatMap(b=>b.codes));
let md=`# Storyboard Ep41 · Surah Ar-Ra‘d · Adab Mendengar Guruh & Penghuni Surga ‘Adn\n\nTOTAL 561.35 s · ${B.length} beat · ${codes.size} kode visual unik · 1 tab ◆ pustaka kitab · bar bab: PEMBUKA, AYAT 13, ADAB GURUH, KISAH PETIR, JANJI & SILATURAHIM, TAKUT & HISAB, SABAR · SALAT · INFAK, SURGA & DOA\n\n| # | Waktu | Mode | Judul / isi | Kode |\n|---|---|---|---|---|\n`;
B.forEach((b,i)=>{md+=`| ${i+1} | ${f(b.t)} | ${b.m} | ${(b.head+(b.copy?' · '+b.copy.replace(/[\[\]]/g,''):'')).replace(/\|/g,'/')} | ${b.codes.join(' ')} |\n`});
fs.writeFileSync('storyboard.md',md);console.log(B.length,codes.size);await br.close();})();
