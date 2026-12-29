// full-page screenshots at 1440 and 1920 + report each section's content box left/right edges at 1920
const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY},args:['--ignore-certificate-errors']});
for(const w of [1440,1920]){
 const p=await b.newPage({ignoreHTTPSErrors:true,viewport:{width:w,height:1000}});
 await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000}).catch(()=>{});
 const H=await p.evaluate(()=>document.body.scrollHeight);
 for(let y=0;y<H;y+=800){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(100);}
 await p.waitForTimeout(1200);
 if(w===1920){const r=await p.evaluate(()=>[...document.querySelectorAll('[data-elementor-type] > .e-con.e-parent')].map(s=>{
   const inner=s.querySelector(':scope > .e-con-inner')||s; const cs=getComputedStyle(inner); const r=inner.getBoundingClientRect();
   return (s.dataset.id)+' '+Math.round(r.left+parseFloat(getComputedStyle(s).paddingLeft||0))+'-'+Math.round(r.right)}));
  console.log(r.join(' | '));}
 await p.screenshot({path:`shots/wide_${w}.png`,fullPage:true}); await p.close();}
await b.close()})()
