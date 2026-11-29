const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const root = __dirname;
const preview = path.join(root, 'out', 'preview');
const out = path.join(root, 'previews');
fs.mkdirSync(out, { recursive: true });
const sheets = [
  {
    title: 'EP29 · PEMBUKAAN & ADAB MEMANGGIL',
    frames: [
      [1,3.4,'Episode 29 · Talam dari langit'],[2,15.5,'Surah ke-5'],[3,22,'Madaniyah · 120 ayat'],[4,29,'Al-Ma’idah · talam'],
      [5,44,'Ayat 112–115'],[6,55,'Isti’adhah'],[7,62,'Tilawah QS 5:112'],[8,69,'Panggilan يَا عِيسَى'],
      [9,82,'Panggilan ya Isa · penjelasan audio'],[10,88,'Tidak ditegur · menurut penyampai'],[11,99,'يَا مُحَمَّد · ucapan penyampai'],[12,111,'QS An-Nur 24:63 · terjemahan']
    ]
  },
  {
    title: 'EP29 · ADAB, PERMINTAAN & DOA',
    frames: [
      [13,122,'Larangan panggilan langsung · audio'],[14,132,'Seruan يَا أَيُّهَا النَّبِيُّ / الرَّسُولُ'],[15,147,'Contoh seruan kepada nabi lain'],[16,152,'Rangkuman panggilan'],
      [17,160,'Kembali ke QS 5:112'],[18,169,'Permintaan dari langit'],[19,184,'اتَّقُوا اللَّهَ'],[20,200.5,'Tilawah QS 5:113'],
      [21,214,'Makan · hati tenteram · kesaksian'],[22,229.1,'Doa QS 5:114'],[23,250.5,'Hari raya · tanda · rezeki'],[24,283.8,'QS 5:115 · peringatan']
    ]
  },
  {
    title: 'EP29 · KISAH TALAM, RIWAYAT & PENUTUP',
    frames: [
      [25,299,'Talam di antara dua awan'],[26,308,'Talam turun · tanpa figur'],[27,326,'Doa syukur dalam riwayat'],[28,339,'Penutup dibuka · hidangan disebut'],
      [29,350,'بِسْمِ اللَّهِ خَيْرُ الرَّازِقِينَ'],[30,365,'Yang meminta, dialah yang makan'],[31,381,'Sakit · miskin'],[32,390,'Kesembuhan dalam penuturan'],
      [33,410,'40 hari · menurut sebagian riwayat'],[34,439,'Tirmidzi 3061 · terjemahan saja'],[35,483.5,'Satu tab pustaka kitab · cek sumber'],[36,550,'Outro · foto penyampai']
    ]
  }
];
function fileFor(t) { return `f_${Number(t).toFixed(2).padStart(7,'0')}.jpg`; }
function htmlFor(sheet) {
  const cards = sheet.frames.map(([id,t,caption]) => {
    const framePath = path.join(preview,fileFor(t));
    const src = `data:image/jpeg;base64,${fs.readFileSync(framePath).toString('base64')}`;
    return `<article class="card"><img src="${src}" alt="Frame ${id}"><div class="meta"><b>${String(id).padStart(2,'0')}</b><span>${Number(t).toFixed(1)} dtk</span><strong>${caption}</strong></div></article>`;
  }).join('');
  return `<!doctype html><html><head><meta charset="utf-8"><style>
  *{box-sizing:border-box}body{margin:0;background:#03050b;color:#fff;font-family:Inter,Arial,sans-serif}
  main{width:1920px;padding:26px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:start}
  header{grid-column:1/-1;padding:0 4px 10px;border-bottom:3px solid #e9f23a;display:flex;justify-content:space-between;align-items:end}
  h1{margin:0;font-size:30px;letter-spacing:.04em}header span{font:600 17px 'DejaVu Sans Mono';color:#e9f23a}
  .card{overflow:hidden;border:2px solid #e9f23a;border-radius:12px;background:#0b1022;box-shadow:0 10px 26px rgba(0,0,0,.32)}
  img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:#03050b}
  .meta{display:grid;grid-template-columns:48px 105px 1fr;gap:9px;align-items:center;padding:10px 12px;min-height:48px}
  .meta b{font-size:19px;color:#e9f23a}.meta span{font:600 14px 'DejaVu Sans Mono';color:#fff}.meta strong{font-size:16px;font-weight:700;line-height:1.15}
  </style></head><body><main><header><h1>${sheet.title}</h1><span>58 ADEGAN · HOLD FRAME · 16:9</span></header>${cards}</main></body></html>`;
}
(async()=>{
  const browser=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',args:['--disable-gpu']});
  for(let i=0;i<sheets.length;i++){
    const page=await browser.newPage({viewport:{width:1920,height:1900},deviceScaleFactor:1});
    await page.setContent(htmlFor(sheets[i]),{waitUntil:'load'});
    await page.waitForFunction(()=>[...document.images].every(im=>im.complete&&im.naturalWidth>0));
    const target=path.join(out,`storyboard_ep29_sheet_0${i+1}.png`);
    await page.locator('main').screenshot({path:target});
    console.log(target);
    await page.close();
  }
  await browser.close();
})();
