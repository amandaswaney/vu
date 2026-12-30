// Measures what the design rules can measure: overflow, type size and weight, targets, contrast, focus and motion.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const W = path.join(__dirname, '../web'), T = { html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', webp: 'image/webp', mp3: 'audio/mpeg', woff2: 'font/woff2' };
const srv = http.createServer((q, r) => { const f = path.join(W, q.url.split('?')[0]); fs.readFile(f, (e, b) => { r.writeHead(e ? 404 : 200, { 'content-type': T[f.split('.').pop()] || '' }); r.end(b); }); }).listen(8124);
const scan = () => {
  const out = [], seen = new Set(), rgb = c => (c.match(/[\d.]+/g) || []).map(Number), lum = c => { const f = c.slice(0, 3).map(v => (v /= 255) <= .03928 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * f[0] + .7152 * f[1] + .0722 * f[2]; };
  const add = s => { if (!seen.has(s)) { seen.add(s); out.push(s); } };
  if (document.documentElement.scrollWidth > innerWidth) add('overflow');
  for (const e of document.querySelectorAll('body *')) {
    const b = e.getBoundingClientRect(); if (!b.width || !b.height || getComputedStyle(e).visibility === 'hidden') continue;
    const s = getComputedStyle(e), text = [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim());
    if (text && !e.closest('#tip,svg')) {
      if (parseFloat(s.fontSize) < 14) add('type ' + s.fontSize + ' ' + e.className); if (+s.fontWeight > 600) add('weight ' + s.fontWeight + ' ' + e.className);
      let p = e, bg = null; while (p && !bg) { const c = rgb(getComputedStyle(p).backgroundColor); if (c.length === 3 || c[3] === 1) bg = c; p = p.parentElement; }
      if (bg && !e.closest('.hero')) { const a = lum(rgb(s.color)), z = lum(bg), k = (Math.max(a, z) + .05) / (Math.min(a, z) + .05); if (k < 4.5) add('contrast ' + k.toFixed(2) + ' ' + e.tagName + '.' + e.className + ' ' + e.textContent.trim().slice(0, 20)); }
    }
    if (/^(BUTTON|INPUT|TEXTAREA|A)$/.test(e.tagName)) { if (!e.closest('.g') && !e.matches('.g') && (b.height < 44 || b.width < 44)) add(`target ${b.width | 0}x${b.height | 0} ${e.className}`); if (!(e.textContent.trim() || e.ariaLabel || e.labels?.length)) add('unnamed ' + e.outerHTML.slice(0, 80)); }
  }
  return out;
};
(async () => {
  const br = await chromium.launch(), bad = [];
  await Promise.all([[375, 812], [1280, 800]].map(async ([w, h]) => {
    const c = await br.newContext({ viewport: { width: w, height: h }, reducedMotion: 'reduce' }), p = await c.newPage(); p.on('pageerror', e => bad.push('error ' + e.message));
    const look = async n => { await p.waitForTimeout(250); await p.screenshot({ path: `/tmp/s/a${w}_${n}.png` }); for (const i of await p.evaluate(scan)) bad.push(`${w} ${n}: ${i}`); };
    await p.goto('http://localhost:8124/index.html'); await look('intro');
    await p.waitForTimeout(1200);
    await p.evaluate(() => __t.ACT.unlock());
    for (const t of ['phone', 'building', 'shop', 'wall']) { await p.click(`.nav [data-t="${t}"]`); await look(t); }
    for (const [n, d] of [['settings'], ['curtain'], ['reset'], ['case', { id: await p.evaluate(() => __t.D.cases[0].id) }], ['seller'], ['call', { id: 'c1' }], ['write', { id: 'w1' }], ['orders'], ['listen']]) {
      await p.evaluate(([n, d]) => { document.querySelector('.nav button').focus(); __t.ACT[n](d || {}); }, [n, d]); await look(n);
      for (let k = 0; k < 25; k++) await p.keyboard.press('Tab');
      if (await p.evaluate(() => !!document.activeElement.closest('#app'))) bad.push(`${w} ${n}: focus escapes the open screen`);
      await p.keyboard.press('Escape'); if (await p.evaluate(() => !!__t.V())) bad.push(`${w} ${n}: Escape does not close it`);
    }
    // Answer every order correctly: coins and postcards must arrive
    for (let s = 0; s < 6 && w === 375; s++) { await p.evaluate(() => __t.ACT.orders()); for (let i = 0; i < 6; i++) await p.evaluate(() => { const q = __t.V().q[__t.V().i]; __t.ACT.serve({ i: q.o.findIndex(o => o.w === q.w.w) }); __t.ACT.next(); }); if (!s) await look('orders_end'); }
    if (w === 375) { const n = await p.evaluate(() => { __t.ACT.close(); return __t.S().cards.length; }); console.log('postcards after 6 perfect rounds', n); await p.click('.nav [data-t="shop"]'); await p.evaluate(() => scrollTo(0, 700)); await look('cards'); }
    await c.close();
  }));
  console.log([...new Set(bad)].join('\n') || 'clean'); await br.close(); srv.close();
})();
