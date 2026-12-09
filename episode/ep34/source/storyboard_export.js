#!/usr/bin/env node
// Reproducible storyboard export for Ep34: 82 timed beats and three 3x4 contact sheets.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const ROOT = __dirname;
const PRE = path.join(ROOT, 'previews');
const FRAMES = path.join(PRE, 'storyboard_frames');
const TOTAL = 599.902041;
const rawText = fs.readFileSync(path.join(ROOT, 'ep34.js'), 'utf8');
const match = rawText.match(/const RAW=\[([\s\S]*?)\n\];/);
if (!match) throw new Error('RAW beat map not found in ep34.js');
const beats = Function(`return [${match[1]}]`)();
if (beats.length !== 82) throw new Error(`Expected 82 beats, got ${beats.length}`);
const shapeNames = {
  balance: 'Timbangan simbolik dua sisi', scales: 'Neraca garis minimal', measure: 'Garis ukur dan tanda hitung',
  tongue: 'Gelombang ucapan', akhlaq: 'Lingkaran akhlak dan simpul radial', book: 'Buku terbuka',
  threshold: 'Dua sisi ambang', branch: 'Percabangan pilihan', ledger: 'Buku catatan/neraca',
  coins: 'Benda dan nilai yang ditahan/dibagikan', path: 'Jalur keputusan', links: 'Simpul hubungan',
  speech: 'Garis ujaran', door: 'Pintu simbolik', shield: 'Perlindungan', orbit: 'Orbit ringkas',
  rays: 'Garis radial', seal: 'Lingkar maaf', bracket: 'Perbandingan berpasangan', wave: 'Gelombang penutup',
  question: 'Tanda tanya abstrak', lock: 'Harta tertahan'
};
const sampleSheets = [
  { name: 'storyboard_ep34_sheet_01.png', title: 'EP34 · TIMBANGAN, ZIKIR & PENDAPAT', items: [
    [2.8, 'Pembuka · Timbangan amal'], [20.2, 'Bacaan QS 7:8–9'], [35.5, 'Amal berat dan hasil timbangan'],
    [58.8, 'Zikir yang ringan di lisan'], [79.4, 'Akhlak yang baik'], [87.5, 'Pertanyaan tentang al-A‘rāf'],
    [94.7, 'Pendapat tentang timbangan seimbang'], [101.0, 'Kisah yang dinisbatkan dalam ceramah'],
    [130.4, 'Kisah tentang utang'], [157.4, 'Amal dan ancaman'], [182.7, 'Riwayat 40 salat'], [208.2, 'Salawat dalam ceramah']
  ]},
  { name: 'storyboard_ep34_sheet_02.png', title: 'EP34 · AMAL, SEDEKAH & AKHLAK SOSIAL', items: [
    [221.5, 'Bakhil sebagai pengantar'], [246.0, 'Saudara yang memerlukan bantuan'], [259.8, 'Tujuan sumbangan'],
    [272.8, 'Manfaat bersama'], [298.1, 'Harta menjadi manfaat'], [309.1, 'Hadis silaturahmi'],
    [334.2, 'Larangan namimah'], [349.0, 'Rangkuman beberapa pendapat'], [358.2, 'Tawaduk para sahabat'],
    [378.5, 'Pertolongan dalam beribadah'], [392.2, 'Aib dan ampunan'], [429.0, 'Syafaat dalam penuturan ceramah']
  ]},
  { name: 'storyboard_ep34_sheet_03.png', title: 'EP34 · QS 7:199, MAAF & PENUTUP', items: [
    [439.7, 'Pustaka kitab · tampilan penuh'], [442.5, 'Pustaka kitab · tur kamera'], [449.2, 'Pustaka kitab · rincian dan label'],
    [454.2, 'Bacaan QS 7:199'], [461.9, 'Ambil kemaafan'], [479.5, 'Pemaaf dan ibadah'],
    [494.5, 'Ajak kepada yang makruf'], [510.2, 'Nasihat tanpa dendam'], [529.5, 'Berpaling dari orang jahil'],
    [544.5, 'Penjelasan tentang jahil'], [570.7, 'Doa untuk sesama'], [598.0, 'Salam penutup · foto dan CTA']
  ]}
];
const fmt = s => { const mm = Math.floor(s / 60), ss = s - mm * 60; return `${String(mm).padStart(2,'0')}:${ss.toFixed(1).padStart(4,'0')}`; };
const esc = s => String(s ?? '').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('|','\\|').replaceAll('\n',' ');
function storyboardMarkdown() {
  const rows = beats.map((b,i) => {
    const end = beats[i+1]?.t ?? TOTAL;
    const mode = b.mode || 'visual';
    const content = [b.copy, b.sub].filter(Boolean).join(' / ') || (mode === 'verse' ? b.ar : mode === 'source' ? 'Tab pustaka; satu label layar: ◆ pustaka kitab' : '');
    const tokens = b.items?.length ? b.items.join(' · ') : (mode === 'verse' ? b.ref : '—');
    const visual = b.shape ? (shapeNames[b.shape] || b.shape) : (mode === 'verse' ? 'Kartu ayat krem, teks Arab RTL' : mode === 'source' ? 'Tab sumber krem dengan tur kamera' : mode.startsWith('outro') ? 'Foto penyampai kecil; CTA; salam terverifikasi' : 'Foto/teks serial minimal');
    return `| ${fmt(b.t)}–${fmt(end)} | **${esc(b.head)}** | ${esc(content)} | ${esc(tokens)} | ${esc(visual)} |`;
  }).join('\n');
  return `# Storyboard Ep34 — Timbangan Amal\n\nAudio kajian berdurasi 09:59.9 dipertahankan utuh. Storyboard mengikuti urutan pembahasan pada contoh yang diunggah, dengan format serial biasa 16:9, latar hitam, tipografi putih, aksen kuning, dan kartu krem untuk ayat. Visual memakai simbol 2D; tokoh agama dan perkara gaib tidak direkonstruksi. Lafaz doa yang ditandai kurang pasti tidak ditampilkan.\n\n## Lembar storyboard 3×4\n\n![Ep34 storyboard — timbangan, zikir, dan pendapat](previews/${sampleSheets[0].name})\n\n![Ep34 storyboard — amal, sedekah, dan akhlak sosial](previews/${sampleSheets[1].name})\n\n![Ep34 storyboard — QS 7:199, maaf, dan penutup](previews/${sampleSheets[2].name})\n\n## Daftar 82 beat\n\n| Waktu | Judul di layar | Salinan visual/catatan | Kata atau kartu | Motif utama |\n|---|---|---|---|---|\n${rows}\n`;
}
function sheetHtml(sheet, ix) {
  const tiles = sheet.items.map(([t, label], i) => {
    const f = `storyboard_frames/f_${t.toFixed(2).padStart(7,'0')}.jpg`;
    return `<article class="tile"><img src="${f}" alt="${label}"><div class="meta"><span class="time">${fmt(t)}</span><span>${label}</span></div></article>`;
  }).join('\n');
  return `<!doctype html><html lang="id"><meta charset="utf-8"><style>
*{box-sizing:border-box}body{margin:0;background:#000;color:#fff;font-family:Inter,Arial,sans-serif;padding:34px 44px 42px;width:1920px}
header{display:flex;justify-content:space-between;align-items:end;border-bottom:2px solid #e9f23a;padding:0 0 18px;margin-bottom:22px}h1{font-size:30px;letter-spacing:.11em;margin:0;font-weight:800}.tag{font:600 16px 'DejaVu Sans Mono';letter-spacing:.08em;color:#e9f23a}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.tile{min-width:0;background:#080808;border-bottom:2px solid #252525}.tile img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}.meta{display:flex;align-items:center;gap:14px;padding:10px 11px 12px;font-size:18px;font-weight:650;min-height:47px}.time{font:600 16px 'DejaVu Sans Mono';color:#e9f23a;white-space:nowrap}.foot{margin-top:20px;color:#aaa;font:14px 'DejaVu Sans Mono';letter-spacing:.08em}
</style><body><header><h1>${sheet.title}</h1><div class="tag">KAJIAN AL-QUR’AN · EPISODE 34 · SHEET ${String(ix+1).padStart(2,'0')}</div></header><main class="grid">${tiles}</main><div class="foot">VISUAL SIMBOLIK · AUDIO ASLI · QS AL-A‘RĀF</div></body></html>`;
}
(async () => {
  fs.mkdirSync(FRAMES, { recursive: true });
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--disable-gpu'] });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  await page.goto('file://' + path.join(ROOT, 'index.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(180);
  for (const sheet of sampleSheets) for (const [t] of sheet.items) {
    await page.evaluate(t => setTime(t), t);
    const file = path.join(FRAMES, `f_${t.toFixed(2).padStart(7,'0')}.jpg`);
    await page.screenshot({ path: file, type: 'jpeg', quality: 88 });
  }
  for (let i=0;i<sampleSheets.length;i++) {
    const sheet = sampleSheets[i];
    const htmlPath = path.join(PRE, `storyboard_sheet_${String(i+1).padStart(2,'0')}.html`);
    const pngPath = path.join(PRE, sheet.name);
    fs.writeFileSync(htmlPath, sheetHtml(sheet, i));
    const sp = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
    await sp.goto('file://' + htmlPath);
    await sp.waitForFunction(() => [...document.images].every(img => img.complete && img.naturalWidth > 0));
    await sp.screenshot({ path: pngPath, fullPage: true, type: 'png' });
    await sp.close();
  }
  fs.writeFileSync(path.join(ROOT, 'storyboard.md'), storyboardMarkdown());
  await browser.close();
  if (errors.length) { console.error(errors.join('\n')); process.exit(2); }
  console.log(`Storyboard: ${beats.length} beats; contact sheets: ${sampleSheets.length} × 3×4; browser errors: 0`);
})().catch(e => { console.error(e); process.exit(2); });
