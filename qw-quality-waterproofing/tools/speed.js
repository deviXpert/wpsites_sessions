// usage: node speed.js  – TTFB, LCP, load, transfer size & requests per page (desktop + throttled mobile "Fast 4G")
const { chromium, devices } = require('playwright');
const pages = process.argv.slice(2).length ? process.argv.slice(2) : ['/', '/exterior-waterproofing/', '/underpinning/', '/contact/', '/reviews/'];
(async () => {
  const b = await chromium.launch({ proxy: { server: process.env.HTTPS_PROXY }, args: ['--ignore-certificate-errors'] });
  for (const [mode, ctxOpt] of [['desktop', { viewport: { width: 1440, height: 900 } }], ['mobile-4G', { ...devices['Moto G4'] }]]) {
    for (const path of pages) {
      const ctx = await b.newContext({ ...ctxOpt, ignoreHTTPSErrors: true }); const p = await ctx.newPage();
      const cdp = await ctx.newCDPSession(p); await cdp.send('Network.enable');
      if (mode !== 'desktop') { await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6e6 / 8 * 9, uploadThroughput: 750e3 / 8 * 9 }); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 }); }
      let bytes = 0, reqs = 0, big = []; cdp.on('Network.loadingFinished', e => { bytes += e.encodedDataLength; reqs++; });
      p.on('response', async r => { const l = +(r.headers()['content-length'] || 0); if (l > 200e3) big.push(Math.round(l / 1024) + 'KB ' + r.url().split('/').pop().slice(0, 50)); });
      const t0 = Date.now(); await p.goto(process.env.WP_URL.replace(/\/$/, '') + path + '?nocache=' + Date.now(), { waitUntil: 'load', timeout: 120000 }); const load = Date.now() - t0;
      await p.waitForTimeout(3000);
      const m = await p.evaluate(() => new Promise(res => { let lcp = 0; new PerformanceObserver(l => { for (const e of l.getEntries()) lcp = e.startTime; }).observe({ type: 'largest-contentful-paint', buffered: true });
        setTimeout(() => { const n = performance.getEntriesByType('navigation')[0]; res({ ttfb: Math.round(n.responseStart), lcp: Math.round(lcp), cls: 0 }); }, 300); }));
      console.log(mode.padEnd(10), path.padEnd(26), `TTFB ${m.ttfb}ms  LCP ${m.lcp}ms  load ${load}ms  ${(bytes / 1048576).toFixed(2)}MB  ${reqs} req`, big.length ? '\n     big: ' + big.join(', ') : '');
      await ctx.close();
    }
  }
  await b.close();
})();
