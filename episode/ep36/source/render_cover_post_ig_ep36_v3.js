const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const out = path.resolve(__dirname, '../../../hasil/Ep36_Dokumen');
  const html = path.resolve(__dirname, 'covers_ep36_v3.html');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch({
    executablePath: '/opt/pw-browsers/chromium',
    args: ['--disable-gpu'],
  });
  const page = await browser.newPage({
    viewport: { width: 2160, height: 2700 },
    deviceScaleFactor: 1,
  });
  await page.goto('file://' + html);
  await page.evaluate(async () => {
    await document.fonts.ready;
    await Promise.all([...document.images].map((image) => image.decode()));
  });
  const output = path.join(out, 'cover_post_ig_ep36_v3.png');
  await page.locator('#ig').screenshot({ path: output, animations: 'disabled' });
  await browser.close();
  console.log(output);
})();
