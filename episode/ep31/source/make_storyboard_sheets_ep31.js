const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const { spawnSync } = require('child_process');

const root = __dirname;
const previewDir = path.join(root, 'previews', 'ep31');
const outDir = path.join(root, 'previews');
fs.mkdirSync(previewDir, { recursive: true });
const groups = [
  { title: 'EP31 · AYAT & PEMBAGIAN HASIL', times: [2, 18, 38, 58, 67.5, 75, 85, 96, 106, 121, 143, 160] },
  { title: 'EP31 · EKONOMI, PENDIDIKAN & PILIHAN', times: [185, 201, 218, 236, 256, 276, 294, 312, 331, 348, 360, 383] },
  { title: 'EP31 · TAB SUMBER, NASIHAT & PENUTUP', times: [370, 387, 398, 405, 414, 426, 434, 442, 457, 480, 508, 522.5] }
];
const all = groups.flatMap(g => g.times);
const preview = spawnSync('node', ['render.js', 'preview', all.join(','), previewDir], { cwd: root, stdio: 'inherit' });
if (preview.status !== 0) process.exit(preview.status || 1);

(async () => {
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--disable-gpu'] });
  try {
    for (let gi = 0; gi < groups.length; gi++) {
      const group = groups[gi];
      const tiles = group.times.map((t, i) => {
        const file = path.join(previewDir, `f_${t.toFixed(2).padStart(7, '0')}.jpg`);
        const b64 = fs.readFileSync(file).toString('base64');
        return `<figure><img src="data:image/jpeg;base64,${b64}"><figcaption>${String(i + 1).padStart(2,'0')} · ${t.toFixed(2)}s</figcaption></figure>`;
      }).join('');
      const html = `<!doctype html><meta charset="utf-8"><style>
        *{box-sizing:border-box}body{margin:0;background:#000;color:#fff;font-family:Arial,sans-serif;padding:24px}
        h1{font:700 27px Arial;letter-spacing:.08em;color:#e9f23a;margin:0 0 20px;text-align:center}
        main{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
        figure{margin:0;border:2px solid #e9f23a;background:#000;padding:6px 6px 4px}
        img{width:100%;display:block;aspect-ratio:16/9;object-fit:contain;background:#000}
        figcaption{font:700 15px Arial;color:#fff;text-align:center;padding:7px 0 3px}
      </style><h1>${group.title}</h1><main>${tiles}</main>`;
      const page = await browser.newPage({ viewport: { width: 1800, height: 1270 }, deviceScaleFactor: 1 });
      await page.setContent(html, { waitUntil: 'load' });
      const png = path.join(outDir, `storyboard_ep31_sheet_0${gi + 1}.png`);
      await page.screenshot({ path: png, fullPage: true });
      console.log(`Rendered ${png}`);
      await page.close();
    }
  } finally { await browser.close(); }
})().catch(err => { console.error(err); process.exit(1); });
