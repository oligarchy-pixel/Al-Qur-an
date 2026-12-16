const { chromium } = require('playwright'); const path = require('path');
(async () => { const out = process.argv[2]; const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--disable-gpu'] });
 const p = await b.newPage({ viewport: { width: 2160, height: 2700 } });
 for (const [html, id, w, h, name] of [['covers_ep43.html','#youtube',1920,1080,'cover_youtube_ep43.png'],['covers_ep43.html','#reel',1080,1920,'cover_reel_ep43.png'],['cover_ig_ep43.html','#ig',2160,2700,'cover_post_ig_ep43.png']]) {
  await p.goto('file://' + path.resolve(__dirname, html)); await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode())); });
  await p.locator(id).screenshot({ path: path.join(out, name) }); console.log(name); }
 await b.close(); })();
