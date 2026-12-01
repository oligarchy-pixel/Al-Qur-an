const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const root = __dirname;
const out = path.join(root, 'out', 'Ep31_Dokumen');
const covers = path.join(out, 'covers');
fs.mkdirSync(covers, { recursive: true });
const coverTemplate = fs.readFileSync('/home/ubuntu/oligarki/kit/covers/cover_ep.html', 'utf8');
const ep31 = {
  no: '31',
  topik: 'سُورَةُ الْأَنْعَامِ · ١٣٦',
  ar: 'الْأَنْعَامُ',
  t1: 'BAGIAN HASIL',
  t2: 'TANAMAN & TERNAK',
  fs: 0.58,
  reelTitleScale: 0.9,
  reelTitleTop: 390,
  hook: 'Satu ayat tentang hasil ladang dan ternak,<br>serta bagian yang mereka tetapkan.',
  stamp: '4 POKOK BAHASAN',
  tag1: ['07', '/scripture'],
  cards: [
    ['AYAT', 'QS 6:136 · tanaman & ternak', 'الْحَرْثِ وَالْأَنْعَامِ', '#e9f23a'],
    ['CONTOH', 'Bagian · hasil · sedekah', 'نَصِيبًا', '#ffffff'],
    ['EKONOMI', 'Pilihan saat keadaan berubah', 'الِاقْتِصَادُ', '#e9f23a'],
    ['PENDIDIKAN', 'Sekolah umum · agama', 'التَّعْلِيمُ', '#ffffff']
  ],
  tag2: ['08', '/citation'],
  bpTitle: 'POKOK EPISODE',
  bpCenter: 'الْأَنْعَامُ',
  bpItems: [
    ['Ayat utama', '٦:١٣٦'],
    ['Pembagian hasil', 'الْحَرْثُ وَالْأَنْعَامُ'],
    ['Ekonomi & pendidikan', 'مِثَالٌ وَتَذْكِيرٌ'],
    ['Doa & penutup', 'بِإِذْنِ اللَّهِ']
  ]
};

let coverHtml = coverTemplate.replace('const C = {', `const C = {\n '31': ${JSON.stringify(ep31)},`);
coverHtml = coverHtml
  .replaceAll('file:///home/claude/covers/user_photo.jpg', `file://${path.join(root, 'user_photo.jpg')}`)
  .replace('font:800 44px Inter;line-height:1.2', 'font:800 36px Inter;line-height:1.2')
  .replaceAll('border:2px solid #4f7cff', 'border:2px solid #e9f23a')
  .replaceAll('color:#9fb8ff;font-size:18px', 'color:#e9f23a;font-size:18px')
  .replaceAll('--bp:#0b3d91', '--bp:#000000')
  .replaceAll('--red:#d7322b', '--red:#e9f23a')
  .replaceAll('--green:#2fae5b', '--green:#ffffff')
  .replaceAll('background-image:linear-gradient(rgba(255,255,255,.1) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.1) 1px,transparent 1px);background-size:40px 40px', 'background-image:none;background-size:40px 40px')
  .replaceAll('background:rgba(10,14,30,.9)', 'background:#000')
  .replaceAll('background:#c33', 'background:#e9f23a')
  .replaceAll('background:#d7322b;color:#fff', 'background:#e9f23a;color:#000')
  .replaceAll("'#d7322b'", "'#e9f23a'")
  .replaceAll("'#2fae5b'", "'#ffffff'");
const coverHtmlPath = path.join(out, 'cover_ep31.html');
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
const seriesHtmlPath = path.join(out, 'seri_ep31.html');
fs.writeFileSync(seriesHtmlPath, seriesHtml);

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--allow-file-access-from-files', '--disable-gpu'] });
  try {
    const renders = [
      { name: 'Ep31_Cover_YouTube_HD.png', w: 1920, h: 1080, dpr: 1, url: `${pathToFileURL(coverHtmlPath).href}?ep=31&v=yt` },
      { name: 'Ep31_Cover_Reel.png', w: 1080, h: 1920, dpr: 1, url: `${pathToFileURL(coverHtmlPath).href}?ep=31&v=reel` },
      { name: 'Ep31_Post_Seri_IG_2160x2700.png', w: 1080, h: 1350, dpr: 2, url: `${pathToFileURL(seriesHtmlPath).href}?ep=31&l1=BAGIAN%20HASIL%20TANAMAN&l2=%26%20TERNAK&fs=150&at=790&t=SURAH%20AL-AN%E2%80%98%C4%80M%20%C2%B7%20QS%206%3A136&ar=%D8%B3%D9%8F%D9%88%D8%B1%D9%8E%D8%A9%D9%8F%20%D8%A7%D9%84%D9%92%D8%A3%D9%8E%D9%86%D9%92%D8%B9%D9%8E%D8%A7%D9%85%D9%90%20%C2%B7%20%D9%A1%D9%A3%D9%A6` }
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
  } finally { await browser.close(); }
  execFileSync('ffmpeg', ['-v','error','-y','-i',path.join(covers,'Ep31_Cover_YouTube_HD.png'),'-vf','scale=1280:720:flags=lanczos','-frames:v','1',path.join(covers,'Ep31_Thumbnail_1280x720.png')]);
  console.log('Rendered Ep31_Thumbnail_1280x720.png');
})().catch(err => { console.error(err); process.exit(1); });
