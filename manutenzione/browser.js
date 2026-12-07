// Test del sito nel browser per la manutenzione: node manutenzione/browser.js <url>
// Stampa una riga JSON con, per ogni misura di schermo: errori in console, scroll orizzontale,
// pulsante principale visibile nella prima schermata, logo 3D partito.
const { chromium } = require('playwright');
(async () => {
  const url = process.argv[2];
  const b = await chromium.launch();
  const out = [];
  for (const [w, h, mobile] of [[375, 667, true], [841, 1000, false], [1440, 900, false]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, isMobile: mobile, hasTouch: mobile });
    const errori = [];
    p.on('pageerror', e => errori.push(String(e).slice(0, 200)));
    p.on('console', m => { if (m.type() === 'error' && !/netlify|favicon/i.test(m.text())) errori.push(m.text().slice(0, 200)); });
    await p.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
    await p.waitForTimeout(2500);
    const r = await p.evaluate(() => {
      const cta = document.querySelector('.hero .btn, .hero a[href="#analisi"]');
      const box = cta && cta.getBoundingClientRect();
      return {
        overflow: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
        cta_visibile: !!box && box.bottom <= window.innerHeight && box.top >= 0,
        canvas: !!document.querySelector('canvas'),
      };
    });
    out.push({ w, h, errori, ...r });
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})().catch(e => { console.error(e); process.exit(1); });
