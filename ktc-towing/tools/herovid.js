const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY},args:['--ignore-certificate-errors','--autoplay-policy=no-user-gesture-required']});
for(const [n,w,h,m] of [['d',1440,900,false],['m',390,844,true]]){
 const p=await b.newPage({ignoreHTTPSErrors:true,viewport:{width:w,height:h},isMobile:m,hasTouch:m});
 await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000}).catch(()=>{});
 await p.waitForTimeout(4000);
 const v=await p.evaluate(()=>{const v=document.querySelector('.elementor-element-678e4f8 video');return v?{src:v.currentSrc||v.src,paused:v.paused,t:v.currentTime,ready:v.readyState,disp:getComputedStyle(v).display}:'no video element'});
 console.log(n,JSON.stringify(v));
 await p.screenshot({path:`shots/herovid_${n}.png`}); await p.close();}
await b.close()})()
