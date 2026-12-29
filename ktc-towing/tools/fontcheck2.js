const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY},args:['--ignore-certificate-errors']});
const p=await b.newPage({ignoreHTTPSErrors:true,viewport:{width:1440,height:900}});
const got=[];p.on('response',r=>{if(r.url().includes('gstatic')||r.url().includes('googleapis'))got.push(r.status()+' '+r.url().slice(0,80))});
await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000}).catch(()=>{});
await p.waitForTimeout(2000);
console.log(got.join('\n'));
console.log('manrope loaded:',await p.evaluate(()=>[...document.fonts].filter(f=>f.family.includes('Manrope')).map(f=>f.weight+':'+f.status).join(' ')));
await b.close()})()
