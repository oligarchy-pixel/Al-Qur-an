const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
 p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('CON', m.text()); });
 await p.goto('file://' + path.resolve(__dirname, 'index.html')); await p.waitForTimeout(500);
 for (const t of [1, 50, 150, 300, 450, 590]) { await p.evaluate(t => setTime(t), t).catch(e => console.log('ERR@' + t, e.message)); }
 await b.close(); })();
