const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY},args:['--ignore-certificate-errors']});
const p=await b.newPage({ignoreHTTPSErrors:true,viewport:{width:1440,height:900}});
await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000}).catch(()=>{});
const r=await p.evaluate(()=>{
 const bar=document.querySelector('.ktc-hbar'); const o={bar:[bar.getBoundingClientRect().height, getComputedStyle(bar).minHeight, getComputedStyle(bar).paddingTop]};
 const inner=bar.querySelector('.e-con-inner'); if(inner) o.inner=[inner.getBoundingClientRect().height,getComputedStyle(inner).minHeight];
 o.cols=[...bar.querySelectorAll('.e-con.e-child')].map(c=>[c.getBoundingClientRect().height,getComputedStyle(c).minHeight,getComputedStyle(c).paddingTop,c.getBoundingClientRect().width]);
 const ic=bar.querySelector('.ktc-hbar-r .elementor-icon-list-icon'); o.icon=ic.outerHTML.slice(0,300); o.iconStyle=[getComputedStyle(ic).width,getComputedStyle(ic).overflow];
 const w=bar.querySelector('.ktc-hbar-r'); o.r=[w.getBoundingClientRect().width,w.scrollWidth,getComputedStyle(w).overflow, w.parentElement.getBoundingClientRect().width];
 const sv=bar.querySelector('.ktc-hbar-r .elementor-icon-list-icon svg'); const cs=getComputedStyle(sv); o.svg=[sv.getBoundingClientRect().width,sv.getBoundingClientRect().height,cs.width,cs.maxWidth,cs.transform]; const t=[...bar.querySelectorAll('.ktc-hbar-r .elementor-icon-list-text')].pop(); o.txt=[t.textContent,t.getBoundingClientRect().right,t.scrollWidth,t.clientWidth,getComputedStyle(t).overflow,getComputedStyle(t).maxWidth,getComputedStyle(t).paddingLeft]; return o});
console.log(JSON.stringify(r,null,1));
await b.close()})()
