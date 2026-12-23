// Usage: node render.js carousel.html <outdir> <jumlah_slide>
// Screenshot halaman lebar (n x 1080) lalu potong per slide 1080x1350 -> slide-1.png ... + full.png
const {chromium} = require('playwright');
const path = require('path');
(async () => {
  const file = path.resolve(process.argv[2] || 'carousel.html');
  const out = path.resolve(process.argv[3] || path.dirname(file));
  const n = parseInt(process.argv[4] || '6');
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1080 * n, height: 1350}, deviceScaleFactor: 1});
  await p.goto('file://' + file);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(800);
  await p.screenshot({path: path.join(out, 'full.png')});
  for (let i = 0; i < n; i++)
    await p.screenshot({path: path.join(out, `slide-${i + 1}.png`), clip: {x: i * 1080, y: 0, width: 1080, height: 1350}});
  console.log('rendered', n, 'slides ->', out);
  await b.close();
})();
