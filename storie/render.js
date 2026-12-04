/* Esporta le storie in PNG 1080x1920.  Uso: node storie/render.js [cartella-uscita] */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const ASSET = path.join(__dirname, '..', 'sorgenti', 'asset');
const out = process.argv[2] || path.join(__dirname, 'out');
(async () => {
  const paths = fs.readFileSync(path.join(ASSET, 'logo_paths.txt'), 'utf8');
  const svg = `<svg viewBox="0 0 338 351">${paths}</svg>`;
  const html = fs.readFileSync(path.join(__dirname, 'storie.html'), 'utf8')
    .replace('__MANROPE__', fs.readFileSync(path.join(ASSET, 'manrope.txt'), 'utf8').trim())
    .replace('__DMSERIF_I__', fs.readFileSync(path.join(ASSET, 'dmserif_italic.txt'), 'utf8').trim())
    .split('__LOGO_PATHS__').join(paths).split('__LOGO_SVG__').join(svg);
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.setContent(html, { waitUntil: 'load' });
  await page.waitForFunction(() => window.READY === true);
  if (errs.length) throw new Error(errs.join(' | '));
  const ids = await page.evaluate(() => window.ids);
  for (const id of ids) {
    await page.evaluate(id => window.show(id), id);
    await page.screenshot({ path: path.join(out, `${id}.png`) });
    const over = await page.evaluate(id => { const sf = document.querySelector(`#${id} .safe`); if (!sf) return 0; return Math.max(0, ...[...sf.children].map(c => c.getBoundingClientRect().bottom)) - 1600; }, id);
    if (over > 0) console.log(`ATTENZIONE ${id}: ${Math.round(over)}px oltre l'area sicura`);
  }
  // controllo: niente testo fuori dall'area sicura
  console.log(ids.length, 'immagini in', out);
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
