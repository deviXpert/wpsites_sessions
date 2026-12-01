// Deep SEO QA per URL (urls.txt): head tags, uniqueness, headings, images, links, JSON-LD.  Prints problems + a summary table.
const {chromium} = require('playwright');
const fs = require('fs');
const urls = fs.readFileSync(process.argv[2], 'utf8').trim().split('\n');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1440, height: 900}});
  const rows = [], titles = {}, descs = {}, h1s = {};
  let total = 0;
  for (const u of urls) {
    const resp = await p.goto(u + '?nc=' + Date.now(), {waitUntil: 'networkidle'}); await p.waitForTimeout(1500);
    const src = await resp.text();
    const r = await p.evaluate(() => {
      const q = s => document.querySelector(s), qa = s => [...document.querySelectorAll(s)];
      const meta = k => qa(`meta[name="${k}"], meta[property="${k}"]`).map(m => m.content);
      const hs = qa('h1,h2,h3,h4,h5,h6').filter(h => !h.closest('[data-elementor-type="popup"]')).map(h => {
        let hidden = false; for (let e = h; e; e = e.parentElement) { const s = getComputedStyle(e); if (s.display === 'none') { hidden = true; break; } }
        return {l: +h.tagName[1], t: h.innerText.replace(/\s+/g, ' ').trim(), hidden};
      });
      const main = qa('main, [data-elementor-type="wp-page"], [data-elementor-type="single-post"], [data-elementor-type="archive"], .elementor').length ? document.body : document.body;
      const imgs = qa('img').filter(i => !i.closest('[data-elementor-type="popup"]') && !/trustindex|gstatic|googleusercontent/.test(i.src));
      const links = qa('a[href]');
      const ld = qa('script[type="application/ld+json"]').map(s => { try { return JSON.parse(s.textContent); } catch (e) { return {__err: e.message}; } });
      const types = [];
      const walk = o => { if (!o || typeof o !== 'object') return; if (Array.isArray(o)) return o.forEach(walk);
        if (o['@type']) types.push([].concat(o['@type']).join('/')); if (o['@graph']) walk(o['@graph']);
        for (const k of ['mainEntity', 'itemListElement']) if (o[k] && k === 'mainEntity' && !Array.isArray(o[k])) walk(o[k]); };
      ld.forEach(walk);
      return {
        lang: document.documentElement.lang, title: qa('title').map(t => t.textContent), desc: meta('description'),
        robots: meta('robots'), canon: qa('link[rel=canonical]').map(l => l.href), viewport: meta('viewport').length,
        charset: qa('meta[charset]').length,
        og: Object.fromEntries(['og:title', 'og:description', 'og:url', 'og:type', 'og:image', 'og:site_name', 'og:locale', 'twitter:card']
          .map(k => [k, meta(k).length])),
        hs,
        imgNoAlt: imgs.filter(i => !i.hasAttribute('alt')).map(i => i.src.split('/').pop()),
        imgNoDims: imgs.filter(i => i.offsetParent && !(i.getAttribute('width') && i.getAttribute('height'))).map(i => i.src.split('/').pop().slice(0, 40)),
        emptyLinks: links.filter(a => !a.innerText.trim() && !a.getAttribute('aria-label') && !a.querySelector('img[alt]:not([alt=""]), svg title') && !a.title && a.offsetParent).map(a => a.getAttribute('href').slice(0, 50)),
        blankNoOpener: links.filter(a => a.target === '_blank' && !/noopener|noreferrer/.test(a.rel)).map(a => a.href.slice(0, 50)),
        intNofollow: links.filter(a => a.host === location.host && /nofollow/.test(a.rel)).map(a => a.getAttribute('href')),
        ldErr: ld.filter(x => x.__err).map(x => x.__err), types,
      };
    });
    const path = u.replace('https://busybeeautorepair.ca', '') || '/';
    const iss = [];
    const T = r.title[0] || '', D = r.desc[0] || '';
    if (resp.status() !== 200) iss.push('HTTP ' + resp.status());
    if (r.title.length !== 1) iss.push(`<title> ×${r.title.length}`);
    if (T.length < 30 || T.length > 65) iss.push(`title length ${T.length} (aim 30–65): "${T}"`);
    if (r.desc.length !== 1) iss.push(`meta description ×${r.desc.length}`);
    else if (D.length < 70 || D.length > 160) iss.push(`description length ${D.length} (aim 70–160)`);
    for (const [k, v] of Object.entries(r.og)) if (v !== 1 && !(k === 'og:image' && v === 0)) iss.push(`${k} ×${v}`);
    if (!r.og['og:image']) iss.push('no og:image (social share preview)');
    if (r.canon.length > 1) iss.push(`canonical ×${r.canon.length}`);
    if (r.canon.length === 1 && r.canon[0].split('?')[0] !== u) iss.push(`canonical points elsewhere: ${r.canon[0]}`);
    if (r.robots.length > 1) iss.push(`robots meta ×${r.robots.length}`);
    if (!/^en/.test(r.lang)) iss.push(`html lang="${r.lang}"`);
    if (r.viewport !== 1 || r.charset !== 1) iss.push(`viewport ×${r.viewport}, charset ×${r.charset}`);
    const srcH1 = (src.match(/<h1[\s>]/gi) || []).length;
    if (srcH1 !== 1) iss.push(`<h1> tags in source: ${srcH1}`);
    const vis = r.hs.filter(h => !h.hidden);
    const h1 = vis.filter(h => h.l === 1);
    if (h1.length !== 1) iss.push(`visible H1: ${h1.length}`);
    if (vis.length && vis[0].l !== 1) iss.push(`first heading is h${vis[0].l} "${vis[0].t.slice(0, 40)}"`);
    let prev = 0; const seen = {};
    for (const h of vis) {
      if (prev && h.l > prev + 1) iss.push(`skip h${prev}→h${h.l} "${h.t.slice(0, 50)}"`);
      prev = h.l;
      if (!h.t) iss.push(`empty h${h.l}`);
      if (h.t.length > 90) iss.push(`h${h.l} very long (${h.t.length} chars): "${h.t.slice(0, 50)}…"`);
      if (/^(from\s*)?\$?\d[\d,.]*\+?$|^free$/i.test(h.t)) iss.push(`h${h.l} is a price/number: "${h.t}"`);
      const k = h.l + h.t.toLowerCase(); if (seen[k] && h.l <= 2) iss.push(`duplicate h${h.l} "${h.t.slice(0, 50)}"`); seen[k] = 1;
    }
    const h1t = (h1[0] || {}).t || '';
    const kw = T.split(/[|–-]/)[0].toLowerCase().replace(/[^a-z0-9 ]/g, '').split(' ').filter(w => w.length > 3 && !/busy|auto|repair|your|what|with/.test(w));
    if (kw.length && !kw.some(w => h1t.toLowerCase().includes(w))) iss.push(`H1 shares no keyword with title (${kw.join(',')})`);
    if (r.imgNoAlt.length) iss.push(`img without alt: ${r.imgNoAlt.slice(0, 4).join(', ')}`);
    if (r.imgNoDims.length) iss.push(`${r.imgNoDims.length} visible img without width/height: ${r.imgNoDims.slice(0, 3).join(', ')}`);
    if (r.emptyLinks.length) iss.push(`${r.emptyLinks.length} link(s) with no text/label: ${[...new Set(r.emptyLinks)].slice(0, 3).join(', ')}`);
    if (r.blankNoOpener.length) iss.push(`${r.blankNoOpener.length} target=_blank without noopener: ${[...new Set(r.blankNoOpener)].slice(0, 3).join(', ')}`);
    if (r.intNofollow.length) iss.push(`internal nofollow: ${r.intNofollow.slice(0, 3).join(', ')}`);
    if (r.ldErr.length) iss.push('JSON-LD parse error: ' + r.ldErr.join('; '));
    const tc = {}; r.types.forEach(t => tc[t] = (tc[t] || 0) + 1);
    for (const t of ['FAQPage', 'AutoRepair', 'LocalBusiness', 'Organization', 'BreadcrumbList', 'WebPage', 'Article']) if (tc[t] > 1) iss.push(`schema ${t} ×${tc[t]}`);
    (titles[T] = titles[T] || []).push(path); (descs[D] = descs[D] || []).push(path); (h1s[h1t] = h1s[h1t] || []).push(path);
    total += iss.length;
    rows.push({path, title: T.length, desc: D.length, robots: r.robots.join(), canon: r.canon.length, schema: [...new Set(r.types)].filter(t => /FAQ|AutoRepair|Breadcrumb|Article|WebPage|Service/.test(t)).join(',')});
    console.log(`${path}  ${iss.length ? '' : 'OK'}`); iss.forEach(i => console.log('   !! ' + i));
  }
  for (const [k, v] of Object.entries(titles)) if (v.length > 1) { total++; console.log(`DUPLICATE TITLE "${k}": ${v.join(', ')}`); }
  for (const [k, v] of Object.entries(descs)) if (v.length > 1) { total++; console.log(`DUPLICATE DESCRIPTION "${k.slice(0, 60)}": ${v.join(', ')}`); }
  for (const [k, v] of Object.entries(h1s)) if (v.length > 1) { total++; console.log(`DUPLICATE H1 "${k}": ${v.join(', ')}`); }
  console.table(rows);
  console.log('TOTAL ISSUES', total);
  await b.close();
})();
