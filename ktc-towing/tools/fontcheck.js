const {chromium}=require('playwright');(async()=>{
const b=await chromium.launch({proxy:{server:process.env.HTTPS_PROXY},args:['--ignore-certificate-errors']});
const p=await b.newPage({ignoreHTTPSErrors:true,viewport:{width:1440,height:900}});
await p.goto(process.argv[2],{waitUntil:'networkidle',timeout:120000}).catch(()=>{});
const r=await p.evaluate(async()=>{await document.fonts.ready;
 const q=(s)=>{const e=document.querySelector(s);return e?getComputedStyle(e).fontFamily.split(',')[0]:'-'};
 return {loaded:document.fonts.check('16px Manrope'),hero_p:q('.elementor-element-07c219e p'),about_p:q('.elementor-element-52d6867 p'),
  card_desc:q('.elementor-icon-box-description'),h1:q('h1'),h2:q('h2'),button:q('.elementor-button-text'),menu:q('.elementskit-navbar-nav > li > a'),footer_p:q('[data-elementor-type=footer] p')}});
console.log(JSON.stringify(r));
await p.screenshot({path:'shots/font_check.png',clip:{x:0,y:900,width:1440,height:900}});
await b.close()})()
