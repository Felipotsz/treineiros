// Gera assets/og.png a partir de tools/og/og.html. Uso: node tools/og/gerar.js [http://localhost:8123/]
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const base = process.argv[2] || 'http://localhost:8123/';
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.goto(base + 'tools/og/og.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: path.join(__dirname, '..', '..', 'assets', 'og.png') }); await b.close();
})();
