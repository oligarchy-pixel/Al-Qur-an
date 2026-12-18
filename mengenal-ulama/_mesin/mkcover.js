// node mkcover.js <nombor episod> <fail keluaran.png>
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const n=+process.argv[2];const d=JSON.parse(fs.readFileSync(`${__dirname}/eps/ep${String(n).padStart(2,'0')}.json`));
const br=await chromium.launch();const pg=await br.newPage({viewport:{width:2160,height:3840}});pg.on('pageerror',e=>console.log('ERR',e.message));
await pg.goto(`http://127.0.0.1:${process.env.PORT||8765}/sampul.html`);await pg.evaluate(()=>window.ready);
await pg.evaluate(([c,n])=>drawCoverData(c,n),[d.cover,n]);await (await pg.$('canvas')).screenshot({path:process.argv[3]});await br.close();})();
