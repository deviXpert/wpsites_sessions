// scroll through the About section and report the photo's top position vs the text column
const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY},args:['--ignore-certificate-errors']});
for(const [w,h] of [[1440,900],[390,844]]){
const p=await b.newPage({ignoreHTTPSErrors:true,viewport:{width:w,height:h}});
await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000}).catch(()=>{});
const sec=await p.evaluate(()=>{const r=document.querySelector('.elementor-element-c0c4479').getBoundingClientRect();return [r.top+scrollY,r.height]});
const out=[];
for(const f of [0,0.3,0.6]){await p.evaluate(y=>scrollTo(0,y),sec[0]+sec[1]*f-50);await p.waitForTimeout(300);
 out.push(await p.evaluate(()=>{const i=document.querySelector('.ktc-sticky-img').getBoundingClientRect();return Math.round(i.top)}));}
console.log(w,'section h',Math.round(sec[1]),'photo top at scroll steps',out);
if(w===1440){await p.screenshot({path:'shots/sticky_d.png'});}
await p.close();}
await b.close()})()
