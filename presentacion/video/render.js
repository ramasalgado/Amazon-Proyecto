const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs');
const FPS = 30;
const args = process.argv.slice(2);
(async () => {
  const mode = args[0];
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', args: ['--no-sandbox', '--allow-file-access-from-files', '--disable-web-security'] });
  const newPage = async () => { const p = await (await b.newContext({ viewport: { width: 1920, height: 1080 } })).newPage(); p.on('pageerror', e => console.log('PAGEERROR', e.message)); await p.goto('file://' + __dirname + '/render.html'); await p.waitForFunction('window.READY'); return p; };
  if (mode === 'test') {
    const out = __dirname + '/test/'; fs.mkdirSync(out, { recursive: true });
    const p = await newPage(); const D = await p.evaluate('S.map(s=>[s.start,s.d])');
    const fr = parseFloat(args[1] || 0.7);
    for (let i = 0; i < D.length; i++) { const t = D[i][0] + D[i][1] * fr; await p.evaluate(t => window.seek(t), t); await p.screenshot({ path: out + String(i + 1).padStart(2, '0') + '.jpg', type: 'jpeg', quality: 90 }); }
    console.log('test listo'); await b.close(); return;
  }
  if (mode === 'at') { const p = await newPage(); const out = __dirname + '/test/'; fs.mkdirSync(out, { recursive: true }); for (const t of args.slice(1).map(parseFloat)) { await p.evaluate(t => window.seek(t), t); await p.screenshot({ path: out + 't' + t.toFixed(1) + '.jpg', type: 'jpeg', quality: 90 }); } await b.close(); return; }
  // render completo: render.js full WORKERS
  const W = parseInt(args[1] || 4); const out = __dirname + '/frames/'; fs.mkdirSync(out, { recursive: true });
  const probe = await newPage(); const TOTAL = await probe.evaluate('window.TOTAL'); const N = Math.round(TOTAL * FPS); await probe.close();
  console.log('total', TOTAL, 's', N, 'cuadros');
  let done = 0; const t0 = Date.now();
  await Promise.all(Array.from({ length: W }, async (_, w) => {
    const p = await newPage();
    for (let f = w; f < N; f += W) {
      const file = out + String(f + 1).padStart(6, '0') + '.jpg'; if (fs.existsSync(file)) { done++; continue; }
      await p.evaluate(t => window.seek(t), f / FPS);
      await p.screenshot({ path: file, type: 'jpeg', quality: 92 });
      if (++done % 300 === 0) console.log(done + '/' + N, ((Date.now() - t0) / 1000).toFixed(0) + 's');
    }
  }));
  console.log('listo'); await b.close();
})().catch(e => { console.error(e); process.exit(1); });
