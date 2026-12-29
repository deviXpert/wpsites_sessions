// header at top + after scrolling (sticky), desktop 1440 and mobile 390
const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY},args:['--ignore-certificate-errors']});
for(const [n,w,h,m] of [['d',1440,900,false],['m',390,844,true]]){
 const p=await b.newPage({ignoreHTTPSErrors:true,viewport:{width:w,height:h},isMobile:m,hasTouch:m});
 await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000}).catch(()=>{});
 await p.waitForTimeout(1200); await p.screenshot({path:`shots/hdr_${n}_top.png`,clip:{x:0,y:0,width:w,height:260}});
 await p.mouse.wheel(0,900); await p.waitForTimeout(1200); await p.screenshot({path:`shots/hdr_${n}_scroll.png`,clip:{x:0,y:0,width:w,height:200}});
 if(n==='d'){await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(600);await p.hover('.ktc-hmain .elementskit-navbar-nav > li:nth-child(2) > a');await p.waitForTimeout(500);
   await p.screenshot({path:'shots/hdr_d_hover.png',clip:{x:0,y:0,width:w,height:260}});}
 await p.close();}
await b.close()})()
