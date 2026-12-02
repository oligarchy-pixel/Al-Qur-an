const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const root = __dirname;
const out = path.join(root, 'out', 'Ep32_Dokumen');
const covers = path.join(out, 'covers');
fs.mkdirSync(covers, { recursive: true });
const coverTemplatePath = '/home/ubuntu/oligarki/kit/covers/cover_ep.html';
const coverTemplate = fs.readFileSync(coverTemplatePath, 'utf8');
const ep32 = {
  no: '32',
  topik: 'سُورَةُ الْأَنْعَامِ · ٥٩',
  ar: 'الْغَيْبُ',
  t1: '5 PERKARA',
  t2: 'GAIB',
  fs: 0.78,
  hook: 'Apa yang tersembunyi dalam rahim?<br>Lima perkara gaib — hanya Allah tahu.',
  stamp: 'QS AL-AN‘ĀM 6:59',
  tag1: ['48', '/infographic'],
  cards: [
    ['AMANAH', 'Anak perempuan · didik dan sayangi', 'بَنَاتٌ', '#e9f23a'],
    ['KEJUJURAN', 'Tetap benar meski bermusuhan', 'صِدْقُ الْحَدِيثِ', '#ffffff'],
    ['LIMA PERKARA', 'Kandungan · esok · hujan · wafat · kiamat', 'مَفَاتِحُ الْغَيْبِ', '#e9f23a'],
    ['JAUHI PERAMAL', 'Muslim 2230 · larangan bertanya', 'عَرَّافٌ', '#ffffff']
  ],
  tag2: ['55', '/search'],
  bpTitle: 'POKOK BAHASAN',
  bpCenter: 'الْغَيْبُ',
  bpItems: [
    ['QS 6:137', 'قتل الأولاد'],
    ['QS 16:58–59', 'الْبَنَاتُ'],
    ['QS 6:59', 'مَفَاتِحُ الْغَيْبِ'],
    ['Muslim 2230', 'عَرَّافٌ']
  ]
};

let coverHtml = coverTemplate.replace('const C = {', `const C = {\n '32': ${JSON.stringify(ep32)},`);
coverHtml = coverHtml
  .replaceAll('file:///home/claude/covers/user_photo.jpg', `file://${path.join(root, 'user_photo.jpg')}`)
  .replace('font:800 44px Inter;line-height:1.2', 'font:800 36px Inter;line-height:1.2')
  .replace('font:800 50px Inter;line-height:1.2', 'font:800 42px Inter;line-height:1.2')
  .replaceAll('--bp:#0b3d91', '--bp:#000000')
  .replaceAll('--red:#d7322b', '--red:#e9f23a')
  .replaceAll('--green:#2fae5b', '--green:#ffffff')
  .replaceAll('background-image:linear-gradient(rgba(255,255,255,.1) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.1) 1px,transparent 1px);background-size:40px 40px', 'background-image:none;background-size:40px 40px')
  .replaceAll('border:2px solid #4f7cff', 'border:2px solid #e9f23a')
  .replaceAll('background:rgba(10,14,30,.9)', 'background:#000')
  .replaceAll('color:#9fb8ff;font-size:18px', 'color:#e9f23a;font-size:18px')
  .replaceAll('background:#c33', 'background:#e9f23a')
  .replaceAll('background:#d7322b;color:#fff', 'background:#e9f23a;color:#000')
  .replaceAll("'#d7322b'", "'#e9f23a'")
  .replaceAll("'#2fae5b'", "'#ffffff'");
const coverHtmlPath = path.join(out, 'cover_ep32.html');
fs.writeFileSync(coverHtmlPath, coverHtml);

const userPhotoUrl = `file://${path.join(root, 'user_photo.jpg')}`;
const seriesHtml = `<!doctype html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
@font-face{font-family:Bebas;src:url('file:///home/claude/fonts/dl/BebasNeue-Regular.ttf')}
@font-face{font-family:Amiri;src:url('file:///home/claude/fonts/Amiri-Regular.ttf')}
@font-face{font-family:Amiri;font-weight:700;src:url('file:///home/claude/fonts/Amiri-Bold.ttf')}
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1350px;overflow:hidden;background:#000;color:#fff;font-family:Inter,Arial,sans-serif}
main{position:relative;width:1080px;height:1350px;background:#000;text-align:center;overflow:hidden}
.frame{position:absolute;inset:42px;border:2px solid #e9f23a;opacity:.9}
.kicker{position:absolute;top:250px;left:0;width:100%;font:700 27px Inter,Arial,sans-serif;letter-spacing:.24em;color:#fff}
.episode{position:absolute;top:315px;left:0;width:100%;font:700 43px Amiri,serif;color:#e9f23a}
.title{position:absolute;top:410px;left:55px;right:55px;font:150px/.88 Bebas,Arial,sans-serif;letter-spacing:.015em}
.title .first{color:#fff}.title .second{color:#e9f23a}
.bismillah{position:absolute;top:750px;left:0;width:100%;font:46px Amiri,serif;direction:rtl;color:#fff}
.topic{position:absolute;top:835px;left:0;width:100%;font:700 28px Inter,Arial,sans-serif;letter-spacing:.11em;color:#fff}
.arabic{position:absolute;top:885px;left:0;width:100%;font:44px Amiri,serif;direction:rtl;color:#e9f23a}
.presenter{position:absolute;top:1030px;left:0;width:100%;display:flex;justify-content:center;align-items:center;gap:24px}
.avatar{width:98px;height:98px;border:3px solid #e9f23a;border-radius:50%;background:url('${userPhotoUrl}') 50% 40%/112% auto no-repeat;flex:none}
.label{text-align:left}.label .small{font:700 22px Amiri,serif;letter-spacing:.18em;color:#e9f23a}.label .handle{font:800 32px Inter,Arial,sans-serif;color:#fff}
.footer{position:absolute;bottom:86px;left:0;width:100%;font:700 20px Inter,Arial,sans-serif;letter-spacing:.22em;color:#fff}
.rule{position:absolute;left:270px;right:270px;height:3px;background:#e9f23a;top:390px}
</style></head><body><main><div class="frame"></div>
<div class="kicker">SERI MENGENAL AL-QUR’AN</div>
<div class="episode">Ep 32</div>
<div class="rule"></div>
<div class="title"><span class="first">5 KUNCI</span><br><span class="second">PERKARA GAIB</span></div>
<div class="bismillah">بِإِذْنِ اللَّهِ · إِنْ شَاءَ اللَّهُ</div>
<div class="topic">SURAH AL-AN‘ĀM · QS 6:59</div>
<div class="arabic">مَفَاتِحُ الْغَيْبِ خَمْسٌ</div>
<div class="presenter"><div class="avatar"></div><div class="label"><div class="small">PENYAMPAI</div><div class="handle">@alurziyadahku</div></div></div>
<div class="footer">ANAK PEREMPUAN · ILMU GAIB · MENJAUHI PERAMAL</div>
</main></body></html>`;
const seriesHtmlPath = path.join(out, 'seri_ep32.html');
fs.writeFileSync(seriesHtmlPath, seriesHtml);

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--allow-file-access-from-files', '--disable-gpu'] });
  try {
    const seriesQuery = new URLSearchParams({ ep: '32' }).toString();
    const renders = [
      { name: 'Ep32_Cover_YouTube_HD.png', w: 1920, h: 1080, dpr: 1, url: `${pathToFileURL(coverHtmlPath).href}?ep=32&v=yt` },
      { name: 'Ep32_Cover_Reel_HD.png', w: 1080, h: 1920, dpr: 1, url: `${pathToFileURL(coverHtmlPath).href}?ep=32&v=reel` },
      { name: 'Ep32_Post_Seri_IG_2160x2700.png', w: 1080, h: 1350, dpr: 2, url: `${pathToFileURL(seriesHtmlPath).href}?${seriesQuery}` }
    ];
    for (const item of renders) {
      const page = await browser.newPage({ viewport: { width: item.w, height: item.h }, deviceScaleFactor: item.dpr });
      await page.goto(item.url);
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(350);
      await page.screenshot({ path: path.join(covers, item.name) });
      await page.close();
      console.log(`Rendered ${item.name}`);
    }
  } finally { await browser.close(); }
  execFileSync('ffmpeg', ['-v','error','-y','-i',path.join(covers,'Ep32_Cover_YouTube_HD.png'),'-vf','scale=1280:720:flags=lanczos','-frames:v','1',path.join(covers,'Ep32_Thumbnail_1280x720.png')]);
  console.log('Rendered Ep32_Thumbnail_1280x720.png');
})().catch(err => { console.error(err); process.exit(1); });
