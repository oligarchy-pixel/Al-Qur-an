const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const dir = __dirname;
  const output = path.resolve(dir, '../../../hasil/Ep35_Dokumen/cover_post_ig_ep35_v6.png');
  const browser = await chromium.launch({
    executablePath: '/opt/pw-browsers/chromium',
    args: ['--disable-gpu']
  });
  const page = await browser.newPage({
    viewport: { width: 2160, height: 2700 },
    deviceScaleFactor: 1
  });
  await page.goto('file://' + path.resolve(dir, 'covers_ep35_ig_v6.html'));
  await page.evaluate(async () => {
    await document.fonts.ready;
    await Promise.all([...document.images].map(img => img.decode()));
  });
  await page.locator('#ig').screenshot({ path: output, animations: 'disabled' });
  await browser.close();
  console.log(output);
})();
