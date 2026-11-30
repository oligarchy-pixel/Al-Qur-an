const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const root = __dirname;
const preview = path.join(root, 'out', 'preview_ep30_storyboard');
const out = path.join(root, 'previews');
fs.mkdirSync(out, { recursive: true });
const sheets = [
  {
    title: 'EP30 · TAUHID & TAFSIR AYAT',
    frames: [
      [1,1.0,'Pembukaan · polaroid penyampai'],[2,29.0,'QS 5:72 · teks ayat'],[3,34.2,'Terjemahan lisan · QS 5:72'],[4,47.0,'QS 5:73 · teks Arab'],
      [5,56.8,'Penjelasan tentang Isa'],[6,69.2,'QS 4:171 · teks ayat'],[7,72.1,'Penjelasan lisan · bukan lafaz ayat'],[8,86.4,'Terjemahan QS 4:171'],
      [9,106.0,'Penuturan penyampai · QS 5:116'],[10,116.5,'QS 5:72 · seruan ibadah'],[11,129.0,'QS Yunus 10:106 · penjelasan lisan'],[12,166.0,'Transisi tauhid ke kepemimpinan']
    ]
  },
  {
    title: 'EP30 · PEMILIHAN PEMIMPIN',
    frames: [
      [13,174.0,'Bab 02 · pemilihan pemimpin'],[14,199.0,'Isti‘adhah · sebelum QS 5:51'],[15,209.0,'QS 5:51 · teks Arab'],[16,212.0,'Terjemahan lisan QS 5:51'],
      [17,224.0,'Penerapan lisan · konteks ayat'],[18,247.4,'Jenjang pemimpin · kampung hingga negara'],[19,257.0,'Meneliti calon yang dipilih'],[20,284.0,'Skenario calon beragama Islam'],
      [21,297.8,'Contoh lisan · empat calon'],[22,305.0,'Musyawarah · suara tidak terpecah'],[23,334.7,'QS 5:55 · teks Arab'],[24,358.5,'QS 5:56 · teks Arab']
    ]
  },
  {
    title: 'EP30 · KEADILAN, NIKMAT HALAL & PENUTUP',
    frames: [
      [25,406.0,'QS 5:8 · teks Arab lengkap'],[26,416.8,'Ketidaksenangan tidak membenarkan zalim'],[27,447.0,'Layanan KTP · 2–3 hari menjadi 1–2 bulan'],[28,452.5,'Contoh subsidi beras'],
      [29,475.0,'Contoh perbaikan jalan'],[30,485.0,'Nasihat · jangan berbuat zalim'],[31,503.0,'Tab pencarian · pemindaian sumber'],[32,516.0,'Rincian sumber · tujuh poin'],
      [33,545.0,'Penuturan · makanan enak dan sederhana'],[34,560.5,'QS 5:87 · teks Arab'],[35,580.0,'QS 5:88 · rezeki halal dan baik'],[36,596.7,'Outro · foto PENYAMPAI dan subscribe']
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
  *{box-sizing:border-box}body{margin:0;background:#000;color:#fff;font-family:Inter,Arial,sans-serif}
  main{width:1920px;padding:26px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;align-items:start}
  header{grid-column:1/-1;padding:0 4px 10px;border-bottom:3px solid #e9f23a;display:flex;justify-content:space-between;align-items:end}
  h1{margin:0;font-size:30px;letter-spacing:.04em}header span{font:600 17px 'DejaVu Sans Mono';color:#e9f23a}
  .card{overflow:hidden;border:2px solid #e9f23a;border-radius:10px;background:#000}
  img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:#000}
  .meta{display:grid;grid-template-columns:48px 105px 1fr;gap:9px;align-items:center;padding:10px 12px;min-height:50px}
  .meta b{font-size:19px;color:#e9f23a}.meta span{font:600 14px 'DejaVu Sans Mono';color:#fff}.meta strong{font-size:16px;font-weight:700;line-height:1.15}
  </style></head><body><main><header><h1>${sheet.title}</h1><span>95 BEAT · FRAME HOLD · 16:9</span></header>${cards}</main></body></html>`;
}
(async()=>{
  const browser=await chromium.launch({executablePath:'/opt/pw-browsers/chromium',args:['--disable-gpu']});
  for(let i=0;i<sheets.length;i++){
    const page=await browser.newPage({viewport:{width:1920,height:1900},deviceScaleFactor:1});
    await page.setContent(htmlFor(sheets[i]),{waitUntil:'load'});
    await page.waitForFunction(()=>[...document.images].every(im=>im.complete&&im.naturalWidth>0));
    const target=path.join(out,`storyboard_ep30_sheet_0${i+1}.png`);
    await page.locator('main').screenshot({path:target});
    console.log(target);
    await page.close();
  }
  await browser.close();
})();
