// node render.js frames <mula> <akhir> <folder>   |   node render.js times <t1,t2,...> x <folder>
// Pembolehubah: EP=<nombor episod>, PAGE=engine.html, PORT=8765
const {chromium}=require('playwright');const fs=require('fs');
const [,,mode,a,b,outdir]=process.argv;const port=process.env.PORT||8765;
(async()=>{
 const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
 pg.on('pageerror',e=>console.log('ERR',e.message));
 await pg.goto(`http://127.0.0.1:${port}/${process.env.PAGE||'engine.html'}`);
 await pg.evaluate(()=>window.ready);
 if(process.env.EP)await pg.evaluate(n=>window.loadEp(n),+process.env.EP);
 fs.mkdirSync(outdir,{recursive:true});const c=await pg.$('canvas');
 if(mode==='times'){for(const t of a.split(',')){await pg.evaluate(t=>render(+t),t);await c.screenshot({path:`${outdir}/t${t}.png`});}}
 else{for(let f=+a;f<+b;f++){const fp=`${outdir}/f${String(f).padStart(5,'0')}.jpg`;if(fs.existsSync(fp)&&fs.statSync(fp).size>1000)continue;
   await pg.evaluate(t=>render(t),f/30);await c.screenshot({path:fp,type:'jpeg',quality:93});}}
 await br.close();
})();
