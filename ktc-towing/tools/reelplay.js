const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY},args:['--ignore-certificate-errors','--autoplay-policy=no-user-gesture-required']});
const p=await b.newPage({ignoreHTTPSErrors:true,viewport:{width:1440,height:900}});
await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000}).catch(()=>{});
const r=await p.evaluate(async()=>{const vs=[...document.querySelectorAll('.ktc-reel video')];const out=[];
 for(const v of vs){v.muted=true; try{await v.play();}catch(e){out.push('err '+e.message);continue}
  await new Promise(r=>setTimeout(r,2500)); out.push({src:v.currentSrc.split('/').pop(),t:+v.currentTime.toFixed(1),paused:v.paused}); v.pause();}
 const ld=[...document.querySelectorAll('script[type="application/ld+json"]')].map(s=>{try{const j=JSON.parse(s.textContent);return Array.isArray(j)?j.map(x=>x['@type']).join('+'):(j['@type']||'graph')}catch(e){return 'bad json'}});
 return {videos:out,ld}});
console.log(JSON.stringify(r));
await b.close()})()
