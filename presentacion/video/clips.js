const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs'), path = require('path');
const ROOT = __dirname + '/clips/';
const URL = 'file:///home/user/Amazon-Proyecto/index.html?f=0';

const TAP_CSS = `
.statusbar{display:flex!important;height:54px!important;padding:8px 30px 0 34px!important}
.toast{bottom:104px!important}
.fac,.fac-toggle,.k-sim{display:none!important}
.tap{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(255,153,0,.55);border:3px solid #FF9900;pointer-events:none;z-index:99999;animation:tapa .55s ease-out forwards}
@keyframes tapa{from{transform:scale(.4);opacity:1}to{transform:scale(1.5);opacity:0}}
.btn-primary::after{display:none!important}
`;
const TAP_JS = `document.addEventListener('pointerdown',e=>{const d=document.createElement('div');d.className='tap';d.style.left=e.clientX+'px';d.style.top=e.clientY+'px';document.body.appendChild(d);setTimeout(()=>d.remove(),700)},true);`;

async function recorder(name, vp, dsf, flow) {
  const dir = ROOT + name + '/raw/'; fs.rmSync(ROOT + name, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
  const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', args: ['--no-sandbox'] });
  const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: dsf, hasTouch: false });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(URL); await p.addStyleTag({ content: TAP_CSS }); await p.evaluate(TAP_JS);
  const cdp = await ctx.newCDPSession(p);
  const frames = []; let t0 = null, recording = false;
  cdp.on('Page.screencastFrame', async f => {
    try { await cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }); } catch (e) {}
    if (!recording) return;
    const ts = f.metadata.timestamp; if (t0 === null) t0 = ts;
    const file = dir + String(frames.length).padStart(5, '0') + '.jpg';
    fs.writeFileSync(file, Buffer.from(f.data, 'base64')); frames.push({ file, t: ts - t0 });
  });
  const marks = {}; let mt0 = null;
  const api = {
    p, click: async (s, o = {}) => { await p.click(s, { timeout: 5000 }); if (o.w) await p.waitForTimeout(o.w); },
    wait: ms => p.waitForTimeout(ms),
    mark: n => { marks[n] = mt0 === null ? 0 : (Date.now() - mt0) / 1000; },
    start: async () => { await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 88, maxWidth: Math.round(vp.width * dsf), maxHeight: Math.round(vp.height * dsf), everyNthFrame: 1 }); recording = true; await p.waitForTimeout(250); mt0 = Date.now(); },
    stop: async () => { await p.waitForTimeout(300); recording = false; await cdp.send('Page.stopScreencast'); }
  };
  await flow(api);
  await b.close();
  // lista de concat a 30 fps constante
  const dur = frames.length ? frames[frames.length - 1].t : 0;
  let list = '';
  for (let i = 0; i < frames.length; i++) { const d = i < frames.length - 1 ? frames[i + 1].t - frames[i].t : 0.2; list += `file '${frames[i].file}'\nduration ${Math.max(d, 0.001).toFixed(4)}\n`; }
  list += `file '${frames[frames.length - 1].file}'\n`;
  fs.writeFileSync(ROOT + name + '/list.txt', list);
  fs.writeFileSync(ROOT + name + '/marks.json', JSON.stringify(marks, null, 1));
  console.log(name, 'frames:', frames.length, 'dur:', dur.toFixed(1), 's', 'errores:', errs.length ? errs : 'ninguno');
}

const login = async a => { await a.click('[data-act="goLogin"]', { w: 700 }); await a.click('[data-act="useDemo"]', { w: 600 }); await a.click('#btn-login'); await a.p.waitForSelector('.hub-banner'); await a.wait(900); };

(async () => {
  const which = process.argv[2] || 'all';
  /* ---------- A: compra y elección del locker ---------- */
  if (which === 'all' || which === 'A') await recorder('A', { width: 402, height: 874 }, 2, async a => {
    await a.start(); a.mark('welcome'); await a.wait(1400);
    a.mark('login'); await login(a); a.mark('home'); await a.wait(600);
    await a.click('.tab[data-to="search"]', { w: 1100 }); await a.click('.cat[data-cat="Tecnología"]', { w: 1300 }); await a.click('.hdr [data-act="back"]', { w: 500 }); await a.click('.tab[data-to="home"]', { w: 700 });
    a.mark('product'); await a.click('.pcard[data-id="p1"]', { w: 1300 }); await a.click('.swatch[data-c="Azul"]', { w: 900 });
    await a.click('[data-act="addToCart"]', { w: 1300 }); a.mark('cart');
    await a.click('[data-act="toCheckout"]', { w: 1300 }); a.mark('checkout');
    await a.click('.btn[data-act="toDelivery"]', { w: 1300 }); a.mark('delivery');
    await a.click('.opt[data-id="locker"]', { w: 1300 });
    await a.click('[data-act="confirmDelivery"]', { w: 1900 }); a.mark('lockerlist');
    await a.click('.locbar', { w: 1300 }); a.mark('zone'); await a.p.fill('#zone-q', 'bel'); await a.wait(700); await a.click('.zrow[data-n="Belgrano"]', { w: 1500 });
    a.mark('belgrano'); await a.click('[data-act="setView"][data-v="map"]', { w: 1500 }); a.mark('map');
    await a.click('.pin', { w: 1400 }); a.mark('pin');
    await a.click('[data-act="setView"][data-v="list"]', { w: 900 });
    await a.click('.locbar', { w: 700 }); await a.click('.zrow[data-n="Recoleta"]', { w: 1000 });
    await a.click('.lcard[data-id="ing"]', { w: 1500 }); a.mark('detail');
    await a.click('[data-act="selectLocker"]', { w: 1400 }); a.mark('confirm');
    await a.click('[data-act="confirmLocker"]', { w: 1500 }); a.mark('review');
    await a.p.evaluate(() => { CORE.state.auto = false; });
    await a.click('#btn-place', { w: 600 }); await a.p.waitForSelector('text=¡Compra confirmada!'); await a.wait(2600); a.mark('done');
    await a.stop();
  });

  /* ---------- B: seguimiento con el camión ---------- */
  if (which === 'all' || which === 'B') await recorder('B', { width: 402, height: 874 }, 2, async a => {
    await login(a);
    await a.click('.pcard[data-id="p1"]'); await a.click('[data-act="addToCart"]'); await a.click('[data-act="toCheckout"]'); await a.click('.btn[data-act="toDelivery"]');
    await a.click('.opt[data-id="locker"]'); await a.click('[data-act="confirmDelivery"]'); await a.wait(1100);
    await a.click('.lcard[data-id="ing"]'); await a.click('[data-act="selectLocker"]'); await a.click('[data-act="confirmLocker"]');
    await a.p.evaluate(() => { CORE.state.auto = true; });
    await a.click('#btn-place'); await a.p.waitForSelector('text=¡Compra confirmada!'); await a.wait(400);
    await a.click('.footer-cta [data-act="tab"][data-to="orders"]', { w: 600 });
    await a.p.evaluate(() => { CORE.state.auto = false; });
    await a.start(); a.mark('orders'); await a.wait(1500);
    await a.click('.oc-top', { w: 1200 }); a.mark('tracking');
    const toMap = () => a.p.evaluate(() => { const e = document.querySelector('#tmap'); if (e) document.querySelector('#content').scrollTo({ top: e.offsetTop - 120, behavior: 'smooth' }); });
    await toMap(); await a.wait(2200); a.mark('confirmed');
    await a.p.evaluate(() => FAC.act('jump', { to: 'preparing' })); await toMap(); await a.wait(2200); a.mark('preparing');
    await a.p.evaluate(() => { CORE.state.auto = true; FAC.act('jump', { to: 'transit' }); }); await toMap(); a.mark('transit');
    await a.wait(16500); a.mark('stop');
    await a.p.evaluate(() => { CORE.state.auto = false; FAC.act('jump', { to: 'atLocker' }); }); await toMap(); await a.wait(2300); a.mark('atLocker');
    await a.p.evaluate(() => { document.querySelector('#push').className = 'push'; FAC.act('jump', { to: 'ready' }); }); await a.wait(2800); a.mark('push');
    await a.click('.push-card', { w: 2600 }); a.mark('notice');
    await a.click('.footer-cta [data-act="showCode"]', { w: 3000 }); a.mark('code');
    await a.click('[data-act="instructions"]', { w: 1800 }); a.mark('howto');
    await a.stop();
  });

  /* ---------- C: retiro en la pantalla del locker ---------- */
  const kioskSetup = async a => {
    await login(a); await a.p.evaluate(() => { CORE.state.auto = false; });
    await a.click('[data-f="ready"]').catch(() => a.p.evaluate(() => FAC.act('ready')));
    await a.p.evaluate(() => { FAC.act('ready'); });
  };
  if (which === 'all' || which === 'C') await recorder('C', { width: 1240, height: 930 }, 1.5, async a => {
    await a.p.evaluate(() => { document.body.classList.remove('fac-open'); });
    await login(a); await a.p.evaluate(() => { CORE.state.auto = false; FAC.act('ready'); });
    await a.click('.tab[data-to="orders"]', { w: 500 }); await a.click('.oc-top', { w: 500 }); await a.click('.hero-card [data-act="showCode"]', { w: 500 });
    await a.click('.footer-cta [data-act="toScan"]', { w: 600 });
    await a.p.addStyleTag({ content: '.fac,.fac-toggle,.k-sim{display:none!important} .confetti{display:none!important}' });
    await a.start(); a.mark('scan'); await a.wait(1800);
    await a.click('[data-act="openKiosk"]', { w: 1800 }); a.mark('kiosk');
    await a.click('#kiosk [data-k="start"]', { w: 1500 }); a.mark('method');
    await a.click('#kiosk [data-k="toQr"]', { w: 1900 }); a.mark('qr');
    await a.p.evaluate(() => document.querySelector('#kiosk [data-k="simQr"]').click()); await a.wait(1700); a.mark('verifying');
    await a.p.waitForSelector('#kiosk .k-slot'); await a.wait(3200); a.mark('open');
    await a.p.evaluate(() => document.querySelector('#kiosk [data-k="simDoor"]').click()); await a.wait(2600); a.mark('thanks');
    await a.p.evaluate(() => { document.querySelector('#kiosk [data-k="exit"]').click(); }); await a.wait(2800); a.mark('done');
    await a.stop();
  });

  /* ---------- D: errores en el locker ---------- */
  if (which === 'all' || which === 'D') await recorder('D', { width: 1240, height: 930 }, 1.5, async a => {
    await login(a); await a.p.evaluate(() => { CORE.state.auto = false; FAC.act('ready'); });
    await a.click('.tab[data-to="orders"]', { w: 500 }); await a.click('.oc-top', { w: 500 }); await a.click('.hero-card [data-act="showCode"]', { w: 500 });
    await a.click('.footer-cta [data-act="toScan"]', { w: 600 });
    await a.p.addStyleTag({ content: '.fac,.fac-toggle,.k-sim{display:none!important}' });
    await a.click('[data-act="openKiosk"]', { w: 500 });
    await a.start(); a.mark('kiosk'); await a.wait(1200);
    await a.click('#kiosk [data-k="start"]', { w: 1000 }); await a.click('#kiosk [data-k="toPin"]', { w: 900 }); a.mark('pin');
    for (const d of '111111') await a.click('#kiosk [data-k="num"][data-n="' + d + '"]', { w: 260 });
    await a.wait(500); await a.click('#kiosk [data-k="confirm"]', { w: 2600 }); a.mark('bad');
    await a.click('#kiosk [data-k="help"]', { w: 2600 }); a.mark('help');
    await a.stop();
  });

  /* ---------- E: errores en el locker (solo la pantalla táctil) ---------- */
  if (which === 'all' || which === 'E') await recorder('E', { width: 700, height: 940 }, 2, async a => {
    await login(a); await a.p.evaluate(() => { CORE.state.auto = false; FAC.act('ready'); });
    await a.p.addStyleTag({ content: '.k-sim{display:none!important} #kiosk{background:#0b1017!important}' });
    await a.p.evaluate(() => KIOSK.open()); await a.wait(400);
    const k = s => a.click('#kiosk [data-k="' + s + '"]');
    const digits = async str => { for (const d of str) await a.click('#kiosk [data-k="num"][data-n="' + d + '"]', { w: 230 }); };
    await a.start(); a.mark('kiosk'); await a.wait(1300);
    await k('start'); await a.wait(900); await k('toPin'); await a.wait(700); a.mark('pin');
    await digits('1234'); await a.wait(500);
    await k('del'); await k('del'); await k('del'); await k('del'); await a.wait(300);
    await digits('111111'); await a.wait(400); await k('confirm'); await a.wait(2800); a.mark('bad');
    await k('toPin'); await a.wait(400); await digits('222222'); await k('confirm'); await a.wait(1900);
    await k('toPin'); await a.wait(400); await digits('333333'); await k('confirm'); await a.p.waitForSelector('#klock'); await a.wait(3200); a.mark('locked');
    await a.p.evaluate(() => { KIOSK.close(); KIOSK.open(); }); await a.wait(1200); a.mark('home2');
    await k('start'); await a.wait(800); await k('toPin'); await a.wait(500); await digits('123456'); await k('confirm');
    await a.p.waitForSelector('#kiosk .k-slot'); await a.wait(2000); a.mark('open');
    await k('stuck'); await a.wait(2800); a.mark('stuck');
    await k('help'); await a.wait(3200); a.mark('help');
    await a.stop();
  });
})().catch(e => { console.error(e); process.exit(1); });
