const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const root = __dirname;
const out = path.join(root, 'out', 'Ep29_Dokumen');
fs.mkdirSync(out, { recursive: true });

const coverTemplate = fs.readFileSync('/home/ubuntu/oligarki/kit/covers/cover_ep.html', 'utf8');
const ep29 = {
  no: '29',
  topik: 'سُورَةُ الْمَائِدَةِ · ١١٢–١١٥',
  ar: 'مَائِدَةً مِنَ السَّمَاءِ',
  t1: 'KISAH TALAM',
  t2: 'DARI LANGIT',
  fs: 0.82,
  hook: 'Mengapa talam dari langit menjadi ujian?',
  stamp: 'AYAT 112–115',
  tag1: ['02', '/scripture'],
  cards: [
    ['SURAH AL-MA’IDAH', 'surah ke-5 · Madaniyah · 120 ayat', 'الْمَائِدَةُ', '#e9f23a'],
    ['KISAH TALAM', 'QS 5:112–115 · riwayat tafsir', 'مَائِدَةً مِنَ السَّمَاءِ', '#ffffff'],
    ['RIWAYAT', 'Ibn Katsir: gharīb jiddan', 'غَرِيبٌ جِدًّا', '#e9f23a'],
    ['ADAB MEMANGGIL', 'QS An-Nur 24:63 · dua tafsiran', 'يَا أَيُّهَا الرَّسُولُ', '#ffffff']
  ],
  tag2: ['19', '/search'],
  bpTitle: 'RINGKASAN EPISODE',
  bpCenter: 'الْمَائِدَةُ',
  bpItems: [
    ['Ayat utama', '٥:١١٢–١١٥'],
    ['Riwayat hadis', '٣٠٦١'],
    ['Tafsir Ibn Katsir', 'غَرِيبٌ جِدًّا'],
    ['Adab panggilan', '٢٤:٦٣']
  ]
};

let coverHtml = coverTemplate.replace('const C = {', `const C = {\n '29': ${JSON.stringify(ep29)},`);
coverHtml = coverHtml
  .replaceAll('file:///home/claude/covers/user_photo.jpg', `file://${path.join(root, 'user_photo.jpg')}`)
  .replace('font:800 44px Inter;line-height:1.2', 'font:800 36px Inter;line-height:1.2')
  .replaceAll('border:2px solid #4f7cff', 'border:2px solid #e9f23a')
  .replaceAll('color:#9fb8ff;font-size:18px', 'color:#e9f23a;font-size:18px');
fs.writeFileSync(path.join(root, 'cover_ep29.html'), coverHtml);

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
fs.writeFileSync(path.join(root, 'seri_ep29.html'), seriesHtml);

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--allow-file-access-from-files', '--disable-gpu'] });
  try {
    for (const [v, w, h, file] of [
      ['yt', 1920, 1080, 'Ep29_Cover_YouTube_HD_v2.png']
    ]) {
      const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
      await page.goto(`file://${path.join(root, 'cover_ep29.html')}?ep=29&v=${v}`);
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(450);
      await page.screenshot({ path: path.join(out, file) });
      await page.close();
    }
  } finally {
    await browser.close();
  }
  console.log('Selesai membuat cover YouTube Ep29 v2.');
})();
