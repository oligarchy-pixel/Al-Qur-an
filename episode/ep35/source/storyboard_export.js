#!/usr/bin/env node
// Export storyboard 101 beat Ep35 and three targeted 3x4 contact sheets.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const ROOT = __dirname;
const EP = path.resolve(ROOT, '..');
const PRE = path.join(EP, 'previews');
const FRAMES = path.join(PRE, 'storyboard_frames_ep35_v2');
const STORYBOARD = path.join(EP, 'storyboard_ep35_v2.md');
const TOTAL = 597.211429;
const rawText = fs.readFileSync(path.join(ROOT, 'ep35.js'), 'utf8');
const match = rawText.match(/const RAW=(\[[\s\S]*?\]);\nconst B=/);
if (!match) throw new Error('RAW beat map not found in ep35.js');
const beats = JSON.parse(match[1]);
if (beats.length !== 101) throw new Error(`Expected 101 beats, got ${beats.length}`);
if (beats.some(b => !Array.isArray(b.codes) || b.codes.length !== 3)) throw new Error('Setiap beat harus memuat tepat tiga kode visual.');
const uniqueCodes = [...new Set(beats.flatMap(b => b.codes))].sort();
const shapeNames = {
  balance: 'Timbangan simbolik dua sisi', scales: 'Neraca garis minimal', measure: 'Garis ukur dan hitung',
  tongue: 'Gelombang ucapan', akhlaq: 'Lingkaran dan simpul radial', book: 'Buku terbuka',
  threshold: 'Dua sisi ambang', branch: 'Percabangan', decision: 'Percabangan pilihan', ledger: 'Buku catatan',
  coins: 'Benda dan nilai', path: 'Jalur keputusan', links: 'Simpul hubungan', speech: 'Garis ujaran',
  door: 'Siluet struktur kosong', shield: 'Perlindungan abstrak', orbit: 'Orbit ringkas', rays: 'Garis radial',
  seal: 'Lingkar pengesahan', bracket: 'Perbandingan berpasangan', wave: 'Gelombang', question: 'Tanda tanya abstrak',
  lock: 'Harta tertahan', tent: 'Kemah kosong bergaris', heart: 'Lingkaran cinta', cards: 'Kartu poin',
  duel: 'Garis duel abstrak', division: 'Bagan pembagian', soil: 'Titik tanah abstrak', scatter: 'Partikel abstrak',
  bar: 'Diagram batang', check: 'Daftar cek', iceberg: 'Lapisan gunung es', versus: 'Perbandingan dua sisi',
  flowchart: 'Bagan alur', timeline: 'Garis waktu', quote: 'Kartu kutipan', links: 'Simpul hubungan',
  split: 'Panel perbandingan', question: 'Tanda tanya abstrak'
};
const sampleSheets = [
  { name: 'storyboard_ep35_v2_sheet_01.png', title: 'EP35 · RANGKAIAN PERANG BADAR · DUEL & DOA', items: [
    [98.9, 'Jumlah pasukan kaum Muslimin'], [132.3, 'Perlengkapan Quraisy'], [145.9, 'Dua kelompok bertemu'],
    [156.6, 'Tiga orang maju satu per satu'], [170.0, 'Nama dalam kisah sebagai teks'], [188.8, 'Tiga orang Ansar'],
    [219.0, 'Pasangan dalam duel'], [233.6, 'Duel dimulai · garis abstrak'], [245.8, 'Ubaydah terluka'],
    [268.5, 'Panah · tombak · pedang'], [282.9, 'Kemah kosong · tanpa figur'], [315.5, 'Segenggam tanah · bentuk abstrak']
  ]},
  { name: 'storyboard_ep35_v2_sheet_02.png', title: 'EP35 · KARTU AYAT & TAB “◆ PUSTAKA KITAB”', items: [
    [39.3, 'QS Al-Anfal 8:1 · kartu krem'], [43.5, 'Teks ayat Arab · kecocokan'], [49.0, 'Jeda baca ayat'],
    [444.1, 'Pengantar pembahasan hadis'], [451.5, 'Satu tab sumber'], [453.8, 'Pencarian terisi'],
    [454.3, 'Rak dan daftar hasil'], [456.6, 'Hasil terkait Badar'], [458.6, 'Rincian sumber'],
    [460.4, 'Tur kamera · poin ringkasan'], [463.0, 'Keterangan dan kutipan'], [467.0, 'Transisi selesai dari tab sumber']
  ]},
  { name: 'storyboard_ep35_v2_sheet_03.png', title: 'EP35 · PEMBUKA, CINTA AHLI BADAR & PENUTUP', items: [
    [0.2, 'Pembuka · foto penyampai kecil'], [468.8, 'Ucapan tentang peserta Badar'], [473.7, 'Cinta kepada ahli Badar'],
    [486.7, 'Mengingat kisah Badar'], [497.8, 'Cinta dan amal'], [516.0, 'Hadis: seseorang bersama yang dicintai'],
    [530.7, 'Peringatan takabur dan riya'], [542.1, 'Rujukan QS Al-Anfal 8:17'], [549.6, 'Makna ayat · tanpa figur'],
    [558.5, 'In sya Allah'], [575.5, 'Doa penutup'], [593.0, 'Salam · foto dan CTA']
  ]}
];
const captureT = t => { const i=beats.findIndex(b=>Math.abs(b.t-t)<1e-6); if(i<0)return t; const end=beats[i+1]?.t??TOTAL; return Math.min(t+1.25,end-.2); };
const frameName = t => `f_${captureT(t).toFixed(2).padStart(7,'0')}.jpg`;
const fmt = s => { const mm = Math.floor(s / 60), ss = s - mm * 60; return `${String(mm).padStart(2,'0')}:${ss.toFixed(1).padStart(4,'0')}`; };
const esc = s => String(s ?? '').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('|','\\|').replaceAll('\n',' ');
function storyboardMarkdown() {
  const rows = beats.map((b,i) => {
    const end = beats[i+1]?.t ?? TOTAL;
    const mode = b.mode || 'visual';
    const content = [b.copy, b.sub].filter(Boolean).join(' / ') || (mode === 'verse' ? b.ar : mode === 'source' ? 'Tab pustaka; label layar persis: ◆ pustaka kitab' : '');
    const tokens = Array.isArray(b.items) && b.items.length ? b.items.join(' · ') : (mode === 'verse' ? b.ref : '—');
    const visualParts = [b.shape, ...(b.supportShapes || [])].filter(Boolean).map(s => shapeNames[s] || s);
    const visual = mode === 'verse' ? 'Kartu ayat krem, teks Arab RTL' : mode === 'source' ? 'Satu tab gading-kuning dengan tur kamera' : mode === 'intro' ? 'Foto penyampai kecil, judul dan tiga kartu' : mode === 'outro' ? 'Foto penyampai kecil; salam akhir dan CTA' : visualParts.join(' + ') || 'Tipografi dan diagram 2D';
    return `| ${fmt(b.t)}–${fmt(end)} | **${esc(b.head)}** | ${esc(content)} | ${esc(tokens)} | ${esc(b.codes.join(' · '))} | ${esc(visual)} |`;
  }).join('\n');
  const frameRows = beats.map((b,i) => `### ${String(i+1).padStart(3,'0')} · ${fmt(b.t)} · ${b.head}\n\n![Frame tahan baca ${i+1} — ${b.head}](previews/storyboard_frames_ep35_v2/${frameName(b.t)})`).join('\n\n');
  return `# Storyboard Ep35 v2 — Perang Badar · Surah Al-Anfal\n\nMP3 asli berdurasi **09:57,211** dipertahankan utuh, termasuk jeda; tidak dipotong atau ditulis ulang. Visual 2D simbolik berlatar hitam dengan tipografi putih, aksen kuning **#e9f23a**, dan kartu krem untuk ayat. Tidak ada gambaran Allah, Nabi, sahabat, malaikat, atau individu lain. Satu tab sumber memakai label layar **“◆ pustaka kitab”** tanpa nama perpustakaan atau derajat hadis. Total **101 beat** dengan **${uniqueCodes.length} kode visual unik**; setiap beat memiliki tiga kode relevan di dalam satu badge HUD. Adegan visual biasa juga mendapat dua motif SVG pendamping berukuran kecil di sisi kiri dan kanan.\n\n## Contact sheet terarah 3×4\n\n![Ep35 storyboard — rangkaian Badar, duel, dan doa](previews/${sampleSheets[0].name})\n\n![Ep35 storyboard — ayat dan satu tab pustaka](previews/${sampleSheets[1].name})\n\n![Ep35 storyboard — pembuka, cinta, dan penutup](previews/${sampleSheets[2].name})\n\n## Beat dan kode visual\n\n| Waktu | Judul | Salinan/catatan | Kata atau kartu | Kode per beat | Motif 2D |\n|---|---|---|---|---|---|\n${rows}\n\n## Frame tahan baca per adegan\n\n${frameRows}\n`;
}
function sheetHtml(sheet, ix) {
  const tiles = sheet.items.map(([t, label]) => {
    const ft=captureT(t); const f = `storyboard_frames_ep35_v2/f_${ft.toFixed(2).padStart(7,'0')}.jpg`;
    return `<article class="tile"><img src="${f}" alt="${label}"><div class="meta"><span class="time">${fmt(ft)}</span><span>${label}</span></div></article>`;
  }).join('\n');
  return `<!doctype html><html lang="id"><meta charset="utf-8"><style>
*{box-sizing:border-box}body{margin:0;background:#000;color:#fff;font-family:Inter,Arial,sans-serif;padding:34px 44px 42px;width:1920px}
header{display:flex;justify-content:space-between;align-items:end;border-bottom:2px solid #e9f23a;padding:0 0 18px;margin-bottom:22px}h1{font-size:30px;letter-spacing:.11em;margin:0;font-weight:800}.tag{font:600 16px 'DejaVu Sans Mono';letter-spacing:.08em;color:#e9f23a}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.tile{min-width:0;background:#000;border-bottom:2px solid #e9f23a}.tile img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}.meta{display:flex;align-items:center;gap:14px;padding:10px 11px 12px;font-size:18px;font-weight:650;min-height:47px}.time{font:600 16px 'DejaVu Sans Mono';color:#e9f23a;white-space:nowrap}.foot{margin-top:20px;color:#fff;font:14px 'DejaVu Sans Mono';letter-spacing:.08em}
</style><body><header><h1>${sheet.title}</h1><div class="tag">KAJIAN AL-QUR’AN · EPISODE 35 · SHEET ${String(ix+1).padStart(2,'0')}</div></header><main class="grid">${tiles}</main><div class="foot">VISUAL SIMBOLIK · AUDIO ASLI · TANPA TOKOH DIGAMBAR</div></body></html>`;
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
  const frameTimes = [...new Set([...beats.map(b=>captureT(b.t)), ...sampleSheets.flatMap(s=>s.items.map(([t])=>captureT(t)))])].sort((a,b)=>a-b);
  for (const ft of frameTimes) {
    await page.evaluate(t => setTime(t), ft);
    const file = path.join(FRAMES, `f_${ft.toFixed(2).padStart(7,'0')}.jpg`);
    await page.screenshot({ path: file, type: 'jpeg', quality: 88 });
  }
  for (let i=0;i<sampleSheets.length;i++) {
    const sheet = sampleSheets[i];
    const htmlPath = path.join(PRE, `storyboard_ep35_v2_sheet_${String(i+1).padStart(2,'0')}.html`);
    const pngPath = path.join(PRE, sheet.name);
    fs.writeFileSync(htmlPath, sheetHtml(sheet, i));
    const sp = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
    await sp.goto('file://' + htmlPath);
    await sp.waitForFunction(() => [...document.images].every(img => img.complete && img.naturalWidth > 0));
    await sp.screenshot({ path: pngPath, fullPage: true, type: 'png' });
    await sp.close();
  }
  fs.writeFileSync(STORYBOARD, storyboardMarkdown());
  await browser.close();
  if (errors.length) { console.error(errors.join('\n')); process.exit(2); }
  console.log(`Storyboard v2: ${beats.length} beats; ${uniqueCodes.length} code labels; ${beats.length} reading-hold frames; sheets: ${sampleSheets.length} × 3×4; browser errors: 0`);
})().catch(e => { console.error(e); process.exit(2); });
