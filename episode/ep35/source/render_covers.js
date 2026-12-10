const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const out = path.resolve(__dirname, '../../../hasil/Ep35_Dokumen');
  const html = path.resolve(__dirname, 'covers_ep35.html');
  const browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium', args: ['--disable-gpu'] });
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await page.goto('file://' + html);
  await page.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode())); });
  for (const item of [
    { id: '#youtube', width: 1920, height: 1080, name: 'cover_youtube_ep35.png' },
    { id: '#reel', width: 1080, height: 1920, name: 'cover_reel_ep35.png' },
    { id: '#ig', width: 2160, height: 2700, name: 'cover_post_ig_ep35.png' },
  ]) {
    await page.setViewportSize({ width: item.width, height: item.height });
    await page.locator(item.id).screenshot({ path: path.join(out, item.name), animations: 'disabled' });
  }
  await browser.close();
})();
