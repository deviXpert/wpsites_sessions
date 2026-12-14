const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY}});const c=await b.newContext({viewport:{width:1440,height:900},ignoreHTTPSErrors:true});
const out={};
for(const u of JSON.parse(fs.readFileSync('urls.json'))){const p=await c.newPage();
try{await p.goto(u,{waitUntil:'load',timeout:90000});await p.waitForTimeout(1500);
const r=await p.evaluate(()=>{const s=new Set();
document.querySelectorAll('img').forEach(i=>{const v=i.currentSrc||i.src||i.dataset.src;if(v)s.add(v)});
document.querySelectorAll('*').forEach(e=>{const bg=getComputedStyle(e).backgroundImage;(bg.match(/url\("([^"]+)"\)/g)||[]).forEach(m=>s.add(m.slice(5,-2)))});
document.querySelectorAll('[data-settings]').forEach(e=>{const m=(e.dataset.settings||'').match(/https?:[^"]+?\.(jpe?g|png|webp)/gi);(m||[]).forEach(x=>s.add(x.replace(/\\\//g,'/')))});
return [...s]});out[u]=r}catch(e){out[u]=['ERR']}await p.close()}
fs.writeFileSync('rendered.json',JSON.stringify(out));await b.close()})();
