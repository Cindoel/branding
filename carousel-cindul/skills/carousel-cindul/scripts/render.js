// Usage: node render.js slides.html [outdir]
// Renders every element with class "slide" and an id to <outdir>/<id>.png at 1080x1350.
const {chromium} = require('playwright');
const path = require('path');
(async () => {
  const file = path.resolve(process.argv[2] || 'slides.html');
  const out = path.resolve(process.argv[3] || path.dirname(file));
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1080, height: 1350}, deviceScaleFactor: 1});
  await p.goto('file://' + file);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  const ids = await p.$$eval('.slide[id]', els => els.map(e => e.id));
  for (const id of ids) await (await p.$('#' + id)).screenshot({path: path.join(out, id + '.png')});
  console.log('rendered', ids.join(', '));
  await b.close();
})();
