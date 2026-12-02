// Exporta cada HTML de src/<fecha> a PNG en su tamaño real.
// Uso: node render.js src/dic png/dic
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const SRC = path.resolve(process.argv[2]), OUT = path.resolve(process.argv[3]);
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  for (const f of fs.readdirSync(SRC).filter(n => n.endsWith('.html')).sort()) {
    const page = await browser.newPage({ viewport: { width: 1080, height: 2000 }, deviceScaleFactor: Number(process.env.ESCALA || 2) });
    await page.goto('file://' + path.join(SRC, f));
    await page.waitForLoadState('networkidle');
    const el = await page.$('.p');
    await el.screenshot({ path: path.join(OUT, f.replace('.html', '.png')), omitBackground: true });
    await page.close();
    console.log('ok', f);
  }
  await browser.close();
})();
