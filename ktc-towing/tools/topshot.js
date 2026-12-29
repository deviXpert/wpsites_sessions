const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY},args:['--ignore-certificate-errors']});
for(const [n,w,h,m] of [['d',1440,900,false],['m',390,844,true]]){
 const p=await b.newPage({ignoreHTTPSErrors:true,viewport:{width:w,height:h},isMobile:m,hasTouch:m});
 await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000}).catch(()=>{});
 await p.waitForTimeout(1500); await p.screenshot({path:`shots/top_${n}.png`});
 await p.close();}
await b.close()})()
