// usage: node contrast.js <path-to-axe.min.js> [widths]  – axe color-contrast check on every page
const { chromium } = require('playwright'); const fs = require('fs');
const axe = fs.readFileSync(process.argv[2], 'utf8');
const pages = Object.keys(require('./pages.json')).map(s => s === 'home' ? '/' : `/${s}/`);
(async () => {
  const b = await chromium.launch({ proxy: { server: process.env.HTTPS_PROXY }, args: ['--ignore-certificate-errors'] });
  const agg = {};
  for (const w of (process.argv[3] || '1440,390').split(',').map(Number)) {
    const p = await (await b.newContext({ viewport: { width: w, height: 900 }, ignoreHTTPSErrors: true })).newPage();
    for (const path of pages) {
      await p.goto(process.env.WP_URL.replace(/\/$/, '') + path, { waitUntil: 'networkidle', timeout: 90000 });
      await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 50)); } });
      await p.addScriptTag({ content: axe });
      const r = await p.evaluate(async () => (await axe.run(document, { runOnly: ['color-contrast'] })).violations);
      for (const v of r) for (const n of v.nodes) {
        const d = n.any[0]?.data || {}; const key = `${d.fgColor} on ${d.bgColor} (${d.contrastRatio}:1, need ${d.expectedContrastRatio}) ${d.fontSize} ${d.fontWeight}`;
        (agg[key] ||= { n: 0, ex: n.target.join(' '), txt: '', pages: new Set() }).n++; agg[key].pages.add(path);
      }
    }
  }
  for (const [k, v] of Object.entries(agg)) console.log(v.n, k, '\n   e.g.', v.ex.slice(0, 120), '| pages:', [...v.pages].slice(0, 4).join(' '));
  console.log('distinct issues:', Object.keys(agg).length);
  await b.close();
})();
