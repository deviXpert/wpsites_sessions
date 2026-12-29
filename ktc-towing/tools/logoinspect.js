const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY},args:['--ignore-certificate-errors']});
const p=await b.newPage({ignoreHTTPSErrors:true,viewport:{width:1440,height:900}});
await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000}).catch(()=>{});
console.log(JSON.stringify(await p.evaluate(()=>{const i=document.querySelector('.ktc-hmain .elementor-widget-image img');const w=i.closest('.elementor-widget-image');const c=w.parentElement;
 const cs=getComputedStyle(i);return {img:[i.getBoundingClientRect().width,i.getBoundingClientRect().height,cs.width,cs.maxWidth,cs.maxHeight,cs.height],widget:w.getBoundingClientRect().width,col:[c.getBoundingClientRect().width,c.className.slice(0,80)],src:i.currentSrc.split('/').pop()}})));
await b.close()})()
