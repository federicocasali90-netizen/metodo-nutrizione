/* Registra vsl.html fotogramma per fotogramma e monta il video con ffmpeg.
 *
 * Uso:
 *   node render.js --cues out/cues.json --audio out/voce.wav --out out/vsl.mp4
 *   node render.js --cues out/cues.json --preview 3,12.5,40 --dir out/anteprime
 * Opzioni: --fps 30  --workers 3  --nosubs  --fake (tempi stimati da script.json, senza voce)
 *   Ads:   --page ads/ads.html --ad lead1-passaparola --format 9x16|4x5
 */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { spawn, execFileSync } = require('child_process');

const HERE = __dirname;
const ASSET = path.join(HERE, '..', 'sorgenti', 'asset');
const args = process.argv.slice(2);
const opt = (k, d) => { const i = args.indexOf('--' + k); return i < 0 ? d : (args[i + 1] && !args[i + 1].startsWith('--') ? args[i + 1] : true); };

function fakeCues() {
  const s = JSON.parse(fs.readFileSync(path.join(HERE, 'script.json'), 'utf8'));
  let t = 1.2; const cues = [];
  s.segments.forEach((seg, si) => {
    if (si) t += 0.65;
    seg.sentences.forEach((x, k) => { if (k) t += 0.3; const d = x.text.split(' ').length / 2.7; cues.push({ seg: seg.id, i: k, text: x.text, start: +t.toFixed(3), end: +(t + d).toFixed(3) }); t += d; });
  });
  return { duration: +(t + 3.2).toFixed(3), cues };
}

const FORMATS = { '16x9': { w: 1920, h: 1080 }, '9x16': { w: 1080, h: 1920, safe: 250 }, '4x5': { w: 1080, h: 1350, safe: 175 } };

function buildHtml(cues, page, fmt, ad) {
  const logo = fs.readFileSync(path.join(ASSET, 'logo_paths.txt'), 'utf8').split('<path').filter(s => s.trim()).map(p => `<g class="leaf"><path ${p.trim()}</g>`).join('');
  const svg = `<svg viewBox="0 0 338 351">${logo}</svg>`;
  const paths = fs.readFileSync(path.join(ASSET, 'logo_paths.txt'), 'utf8');
  return fs.readFileSync(path.join(HERE, page), 'utf8')
    .split('__W__').join(String(fmt.w)).split('__H__').join(String(fmt.h))
    .split('__SAFE__').join(String(fmt.safe || 0)).split('__WMTOP__').join(String(Math.round(fmt.h / 2 - 467)))
    .split('__AD__').join(ad || '').split('__LOGO_PATHS__').join(paths)
    .replace('__MANROPE__', fs.readFileSync(path.join(ASSET, 'manrope.txt'), 'utf8').trim())
    .replace('__DMSERIF_I__', fs.readFileSync(path.join(ASSET, 'dmserif_italic.txt'), 'utf8').trim())
    .split('__LOGO_SVG__').join(svg)
    .replace('__CUES__', JSON.stringify(cues));
}

async function openPage(browser, html, nosubs, fmt) {
  const page = await browser.newPage({ viewport: { width: fmt.w, height: fmt.h }, deviceScaleFactor: 1 });
  const errs = [];
  page.on('pageerror', e => errs.push(e.message));
  await page.setContent(html, { waitUntil: 'load' });
  await page.waitForFunction(() => window.READY === true);
  if (errs.length) throw new Error('Errore nella pagina: ' + errs.join(' | '));
  if (nosubs) await page.evaluate(() => document.getElementById('stage').classList.add('nosubs'));
  return page;
}

(async () => {
  const cues = opt('fake') ? fakeCues() : JSON.parse(fs.readFileSync(opt('cues'), 'utf8'));
  const fmt = FORMATS[opt('format', '16x9')];
  if (!fmt) throw new Error('formato sconosciuto');
  const html = buildHtml(cues, opt('page', 'vsl.html'), fmt, opt('ad', ''));
  const fps = +opt('fps', 30);
  const browser = await chromium.launch();

  if (opt('preview')) {
    const dir = opt('dir', path.join(HERE, 'out', 'anteprime'));
    fs.mkdirSync(dir, { recursive: true });
    const page = await openPage(browser, html, opt('nosubs'), fmt);
    for (const t of String(opt('preview')).split(',').map(Number)) {
      await page.evaluate(t => window.seek(t), t);
      await page.screenshot({ path: path.join(dir, `t${t.toFixed(1).padStart(5, '0')}.png`) });
    }
    console.log('durata', cues.duration, 's · anteprime in', dir);
    await browser.close();
    return;
  }

  const out = opt('out', path.join(HERE, 'out', 'vsl.mp4'));
  const total = Math.ceil(cues.duration * fps);
  const workers = +opt('workers', 3);
  const tmp = fs.mkdtempSync(path.join(path.dirname(out), '.parti-'));
  const per = Math.ceil(total / workers);
  const t0 = Date.now(); let done = 0;

  await Promise.all(Array.from({ length: workers }, async (_, w) => {
    const a = w * per, b = Math.min(total, a + per);
    if (a >= b) return;
    const page = await openPage(browser, html, opt('nosubs'), fmt);
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', String(fps), path.join(tmp, `p${w}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
    const closed = new Promise((res, rej) => ff.on('close', c => c ? rej(new Error('ffmpeg ' + c)) : res()));
    for (let f = a; f < b; f++) {
      await page.evaluate(t => window.seek(t), f / fps);
      const buf = await page.screenshot({ type: 'jpeg', quality: 94 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (++done % 150 === 0) console.log(`${done}/${total} fotogrammi · ${((Date.now() - t0) / 1000).toFixed(0)}s`);
    }
    ff.stdin.end();
    await closed;
    await page.close();
  }));
  await browser.close();

  const list = path.join(tmp, 'lista.txt');
  fs.writeFileSync(list, Array.from({ length: workers }, (_, w) => `file 'p${w}.mp4'`).filter((_, w) => fs.existsSync(path.join(tmp, `p${w}.mp4`))).join('\n'));
  const video = path.join(tmp, 'video.mp4');
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', video]);
  const audio = opt('audio');
  if (audio && audio !== true) {
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', video, '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
      '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '48000', '-movflags', '+faststart', '-shortest', out]);
  } else {
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', video, '-c', 'copy', '-movflags', '+faststart', out]);
  }
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(`creato ${out} · ${total} fotogrammi in ${((Date.now() - t0) / 1000).toFixed(0)}s`);
})().catch(e => { console.error(e); process.exit(1); });
