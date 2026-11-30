const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const root = __dirname;
const out = path.join(root, 'out', 'Ep30_Dokumen');
const covers = path.join(out, 'covers');
fs.mkdirSync(covers, { recursive: true });

const coverTemplate = fs.readFileSync('/home/ubuntu/oligarki/kit/covers/cover_ep.html', 'utf8');
const ep30 = {
  no: '30',
  topik: 'سُورَةُ الْمَائِدَةِ · ٥١، ٨، ٨٧',
  ar: 'الْمَائِدَةُ',
  t1: 'TAUHID & PEMIMPIN',
  t2: 'KEADILAN & HALAL',
  fs: 0.67,
  hook: 'Memilih pemimpin, berlaku adil,<br>menyikapi nikmat tanpa berlebih.',
  stamp: '4 POKOK BAHASAN',
  tag1: ['05', '/scripture'],
  cards: [
    ['TAUHID', 'QS 5:72–73 · QS 4:171', 'إِلَهٌ وَاحِدٌ', '#e9f23a'],
    ['PEMIMPIN', 'QS 5:51 · 5:55–56', 'لَا تَتَّخِذُوا', '#ffffff'],
    ['KEADILAN', 'QS 5:8 · berlaku adil', 'اعْدِلُوا', '#e9f23a'],
    ['NIKMAT HALAL', 'QS 5:87–88 · jangan berlebih', 'لَا تُحَرِّمُوا', '#ffffff']
  ],
  tag2: ['67', '/scripture'],
  bpTitle: 'POKOK EPISODE',
  bpCenter: 'الْمَائِدَةُ',
  bpItems: [
    ['Tauhid & Isa', '٥:٧٢–٧٣'],
    ['Pilihan pemimpin', '٥:٥١، ٥٥–٥٦'],
    ['Keadilan', '٥:٨'],
    ['Nikmat halal', '٥:٨٧–٨٨']
  ]
};

let coverHtml = coverTemplate.replace('const C = {', `const C = {\n '30': ${JSON.stringify(ep30)},`);
coverHtml = coverHtml
  .replaceAll('file:///home/claude/covers/user_photo.jpg', `file://${path.join(root, 'user_photo.jpg')}`)
  .replace('font:800 44px Inter;line-height:1.2', 'font:800 36px Inter;line-height:1.2')
  .replaceAll('border:2px solid #4f7cff', 'border:2px solid #e9f23a')
  .replaceAll('color:#9fb8ff;font-size:18px', 'color:#e9f23a;font-size:18px');
const coverHtmlPath = path.join(out, 'cover_ep30.html');
fs.writeFileSync(coverHtmlPath, coverHtml);

const seriesTemplate = fs.readFileSync('/home/ubuntu/oligarki/kit/covers/seri_latin_peny.html', 'utf8');
let seriesHtml = seriesTemplate
  .replaceAll('file:///home/claude/covers/user_photo.jpg', `file://${path.join(root, 'user_photo.jpg')}`)
  .replace(
    ' <div class="c" style="top:${q.get(\'at\')||775}px;font-family:Amiri;font-size:46px;direction:rtl">بِإِذْنِ اللَّهِ · إِنْ شَاءَ اللَّهُ</div>',
    ' <div class="c" style="top:${q.get(\'at\')||775}px;font-family:Amiri;font-size:46px;direction:rtl">بِإِذْنِ اللَّهِ · إِنْ شَاءَ اللَّهُ</div>\n' +
    ' <div class="c" style="top:862px;font-family:Inter;font-size:29px;font-weight:700;letter-spacing:.08em;text-transform:uppercase">${topik}</div>\n' +
    ' <div class="c" style="top:910px;font-family:Amiri;font-size:39px;direction:rtl">${ar}</div>'
  )
  .replace('top:960px;display:flex;', 'top:1020px;display:flex;');
const seriesHtmlPath = path.join(out, 'seri_ep30.html');
fs.writeFileSync(seriesHtmlPath, seriesHtml);

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--allow-file-access-from-files', '--disable-gpu'] });
  try {
    const renders = [
      { name: 'Ep30_Cover_YouTube_HD.png', w: 1920, h: 1080, dpr: 1, url: `file://${coverHtmlPath}?ep=30&v=yt` },
      { name: 'Ep30_Cover_Reel.png', w: 1080, h: 1920, dpr: 1, url: `file://${coverHtmlPath}?ep=30&v=reel` },
      { name: 'Ep30_Post_Seri_IG_2160x2700.png', w: 1080, h: 1350, dpr: 2, url: `file://${seriesHtmlPath}?ep=30&l1=TAUHID%20%26&l2=KEADILAN&fs=178&at=790&t=PEMIMPIN%20%C2%B7%20NIKMAT%20HALAL&ar=%D8%B3%D9%8F%D9%88%D8%B1%D9%8E%D8%A9%D9%8F%20%D8%A7%D9%84%D9%92%D9%85%D9%8E%D8%A7%D8%A6%D9%90%D8%AF%D9%8E%D8%A9%D9%90` }
    ];
    for (const item of renders) {
      const page = await browser.newPage({ viewport: { width: item.w, height: item.h }, deviceScaleFactor: item.dpr });
      await page.goto(item.url);
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(400);
      await page.screenshot({ path: path.join(covers, item.name) });
      await page.close();
      console.log(`Rendered ${item.name}`);
    }
  } finally {
    await browser.close();
  }
})().catch(err => { console.error(err); process.exit(1); });
