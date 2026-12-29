// for every .ktc-sticky-img column: scroll through its section and report its top (desktop)
const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY},args:['--ignore-certificate-errors']});
const p=await b.newPage({ignoreHTTPSErrors:true,viewport:{width:1440,height:900}});
await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000}).catch(()=>{});
const n=await p.evaluate(()=>document.querySelectorAll('.ktc-sticky-img').length);
for(let k=0;k<n;k++){
 const sec=await p.evaluate(k=>{const c=document.querySelectorAll('.ktc-sticky-img')[k];const s=c.parentElement.closest('.e-con.e-parent')||c.parentElement;const r=s.getBoundingClientRect();return [r.top+scrollY,r.height]},k);
 const out=[];
 for(const f of [0.05,0.3,0.55]){await p.evaluate(y=>scrollTo(0,y),sec[0]+sec[1]*f);await p.waitForTimeout(250);
  out.push(await p.evaluate(k=>Math.round(document.querySelectorAll('.ktc-sticky-img')[k].getBoundingClientRect().top),k));}
 console.log('sticky col',k,'section h',Math.round(sec[1]),'top while scrolling',out);}
await b.close()})()
