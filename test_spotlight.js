const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + process.cwd() + '/index.html');
  await page.mouse.move(500, 500);
  await page.screenshot({ path: 'spotlight.png' });
  await browser.close();
})();
