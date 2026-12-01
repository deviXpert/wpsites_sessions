// SEO structure audit for every URL in urls.txt:
//  - <h1> tags in the served HTML (what crawlers count, hidden or not) and in the rendered DOM
//  - heading outline in DOM order: first heading must be the H1, no skipped levels (h2→h4), no empty headings
//  - duplicate head tags: title, meta description, canonical, robots, og:*, twitter:*, viewport, charset
const {chromium} = require('playwright');
const fs = require('fs');
const urls = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n');
const verbose = process.argv[3] === '-v';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1440, height: 900}});
  let problems = 0;
  for (const u of urls) {
    const resp = await p.goto(u + (u.includes('?') ? '&' : '?') + 'nc=' + Date.now(), {waitUntil: 'networkidle'});
    const src = await resp.text();
    const srcH1 = (src.match(/<h1[\s>]/gi) || []).length;
    const r = await p.evaluate(() => {
      const hs = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].map(h => {
        const cs = getComputedStyle(h);
        let hidden = false;
        for (let e = h; e; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') { hidden = true; break; } }
        const where = h.closest('header, [data-elementor-type="header"]') ? 'header' : h.closest('footer, [data-elementor-type="footer"]') ? 'footer'
          : h.closest('[data-elementor-type="popup"], .elementor-location-popup') ? 'popup' : 'main';
        return {l: +h.tagName[1], t: h.innerText.replace(/\s+/g, ' ').trim().slice(0, 60), hidden, where};
      });
      const head = document.head;
      const cnt = sel => head.querySelectorAll(sel).length;
      const metaNames = {};
      for (const m of document.querySelectorAll('meta[name], meta[property]')) {
        const k = (m.getAttribute('name') || m.getAttribute('property')).toLowerCase();
        metaNames[k] = (metaNames[k] || 0) + 1;
      }
      return {hs, title: cnt('title'), canon: cnt('link[rel=canonical]'), charset: document.querySelectorAll('meta[charset]').length, metaNames,
              bodyMeta: [...document.body.querySelectorAll('meta[name=description], title, link[rel=canonical]')].length};
    });
    const issues = [];
    const domH1 = r.hs.filter(h => h.l === 1);
    if (srcH1 !== 1) issues.push(`source has ${srcH1} <h1> tags`);
    if (domH1.length !== 1) issues.push(`DOM has ${domH1.length} H1 (${domH1.map(h => (h.hidden ? '[hidden] ' : '') + h.t).join(' | ')})`);
    // outline of the page content (popups are separate dialogs; check them separately)
    const main = r.hs.filter(h => h.where !== 'popup' && !h.hidden);
    const firstMain = main.findIndex(h => h.where === 'main');
    const beforeH1 = main.slice(0, main.findIndex(h => h.l === 1)).filter(h => h.l > 1);
    if (beforeH1.length) issues.push(`${beforeH1.length} heading(s) before the H1: ${beforeH1.slice(0, 4).map(h => `h${h.l} "${h.t}" [${h.where}]`).join(', ')}`);
    let prev = 0;
    for (const h of main) {
      if (!h.t) issues.push(`empty h${h.l} [${h.where}]`);
      if (prev && h.l > prev + 1) issues.push(`skip h${prev}→h${h.l} "${h.t}" [${h.where}]`);
      prev = h.l;
    }
    const pops = r.hs.filter(h => h.where === 'popup');
    for (const [k, v] of Object.entries(r.metaNames)) if (v > 1 && !k.startsWith('article:') && k !== 'og:image') issues.push(`meta ${k} ×${v}`);
    if (r.title !== 1) issues.push(`<title> ×${r.title}`);
    if (r.canon > 1) issues.push(`canonical ×${r.canon}`);
    if (r.charset !== 1) issues.push(`charset ×${r.charset}`);
    if (r.bodyMeta) issues.push(`${r.bodyMeta} head tag(s) inside <body>`);
    problems += issues.length;
    console.log(`${u.replace('https://busybeeautorepair.ca', '') || '/'}  [h1 src=${srcH1}] ${issues.length ? '' : 'OK'}`);
    issues.forEach(i => console.log('   !! ' + i));
    if (verbose) {
      main.forEach(h => console.log(`      ${'  '.repeat(h.l - 1)}h${h.l} ${h.t} [${h.where}]`));
      if (pops.length) console.log(`      popup headings: ${pops.map(h => 'h' + h.l + ' ' + h.t.slice(0, 30)).join(' | ')}`);
      console.log('      meta:', JSON.stringify(r.metaNames));
    }
  }
  console.log('TOTAL ISSUES', problems);
  await b.close();
})();
