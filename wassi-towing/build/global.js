/* Wassi Towing: Stranded mode (from interactions/stranded-mode.js) + keyboard support for checklist.
   Install: Elementor > Custom Code > Add new, location "</body> - End", all pages. */
/* Wassi "Stranded mode": full-screen, high-contrast emergency overlay.
   Elementor setup:
   - Build the overlay as a Container with CSS ID "wt-stranded" and CSS class "wt-stranded" (content: see design/html/home--state-stranded-mode.html).
   - Any button/link with attribute data-wt-stranded="open" opens it (header strip button, hero button). data-wt-stranded="close" closes it.
   - Checklist items: buttons with class "wt-check" inside the overlay.
   - "Text my exact location" link: give it attribute data-wt-sms-location.
   Enqueue in the footer (child theme functions.php or a code-snippets plugin). */
(function(){
  var SMS = "+14035550199"; // sample: replace with the real [SMS NUMBER]
  var css = ".wt-stranded{position:fixed;inset:0;z-index:99999;overflow:auto;background:#0B1424;display:none}" +
            ".wt-stranded.is-open{display:block}body.wt-no-scroll{overflow:hidden}" +
            ".wt-check[aria-pressed=true]{color:#8FA0B8}.wt-check[aria-pressed=true] .wt-box{background:#FF6B00;border-color:#FF6B00}";
  var st=document.createElement("style"); st.textContent=css; document.head.appendChild(st);
  var ov=document.getElementById("wt-stranded"); if(!ov) return;
  var last=null;
  function track(e,p){ (window.dataLayer=window.dataLayer||[]).push(Object.assign({event:e},p||{})); }
  function open(){ last=document.activeElement; ov.classList.add("is-open"); ov.setAttribute("role","dialog"); ov.setAttribute("aria-modal","true");
    ov.setAttribute("aria-label","Stranded mode"); document.body.classList.add("wt-no-scroll"); var f=ov.querySelector("a,button"); if(f) f.focus(); track("wt_stranded_open"); }
  function close(){ ov.classList.remove("is-open"); document.body.classList.remove("wt-no-scroll"); if(last) last.focus(); }
  document.addEventListener("click",function(e){
    var t=e.target.closest("[data-wt-stranded]"); if(t){ e.preventDefault(); t.dataset.wtStranded==="close"?close():open(); }
    var c=e.target.closest(".wt-check"); if(c){ c.setAttribute("aria-pressed", String(c.getAttribute("aria-pressed")!=="true")); }
    var s=e.target.closest("[data-wt-sms-location]"); if(s && navigator.geolocation){ e.preventDefault();
      navigator.geolocation.getCurrentPosition(function(p){
        var body="I need help. My location: https://maps.google.com/?q="+p.coords.latitude.toFixed(5)+","+p.coords.longitude.toFixed(5);
        track("wt_sms_click",{source:"stranded"}); window.location.href="sms:"+SMS+"?&body="+encodeURIComponent(body);
      }, function(){ window.location.href="sms:"+SMS; }, {enableHighAccuracy:true,timeout:8000}); }
    if(e.target.closest('a[href^="tel:"]')) track("wt_call_click",{source: ov.contains(e.target)?"stranded":"page"});
  });
  document.addEventListener("keydown",function(e){ if(e.key==="Escape" && ov.classList.contains("is-open")) close(); });
  ov.querySelectorAll(".wt-check").forEach(function(b){ if(!b.hasAttribute("aria-pressed")) b.setAttribute("aria-pressed","false"); });
})();
(function(){
  document.addEventListener("keydown",function(e){
    var c=e.target.closest&&e.target.closest(".wt-check");
    if(c&&(e.key==="Enter"||e.key===" ")){e.preventDefault();c.click();}
  });
})();

/* How it works: the truck drives along the road as the visitor scrolls; step signs light up as it passes */
(function(){
  function init(){
    var road=document.querySelector(".wt-road"), truck=road&&road.querySelector(".wt-truck");
    if(!road||!truck) return;
    var cols=[].slice.call(document.querySelectorAll(".wt-stepcol"));
    var reduce=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
    var t=null, ticking=false;
    function update(){
      ticking=false;
      var r=road.getBoundingClientRect(), vh=window.innerHeight;
      var p=(vh-r.top)/(vh+r.height);                 /* 0 = road enters from the bottom, 1 = leaves at the top */
      var q=Math.max(0,Math.min(1,(p-0.12)/0.48));
      var start=truck.offsetLeft, max=road.clientWidth-truck.offsetWidth-start*2;
      truck.style.transform="translateX("+Math.round(q*Math.max(0,max))+"px)";
      var tb=truck.getBoundingClientRect(), cx=tb.left+tb.width/2;
      var sameRow=cols.length>1&&Math.abs(cols[0].getBoundingClientRect().top-cols[cols.length-1].getBoundingClientRect().top)<10;
      cols.forEach(function(c,i){
        var b=c.getBoundingClientRect();
        var reached=sameRow ? cx>=b.left+b.width/2-tb.width/2 : q>=(i+0.5)/cols.length;
        c.classList.toggle("is-reached",reached);
      });
    }
    function onScroll(){
      if(!reduce){ road.classList.add("is-moving"); clearTimeout(t); t=setTimeout(function(){road.classList.remove("is-moving");},160); }
      if(!ticking){ ticking=true; requestAnimationFrame(update); }
    }
    window.addEventListener("scroll",onScroll,{passive:true});
    window.addEventListener("resize",update);
    update();
  }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",init); else init();
})();

/* Services hub filter (interactions/services-filter.js) */
(function(){
  var tabs=document.querySelectorAll("[data-wt-filter]"), cards=document.querySelectorAll("[data-wt-cats]");
  if(!tabs.length) return;
  function apply(f){
    tabs.forEach(function(t){ t.setAttribute("aria-pressed", String(t.dataset.wtFilter===f)); });
    cards.forEach(function(c){ c.hidden = !(f==="all" || (" "+c.dataset.wtCats+" ").indexOf(" "+f+" ")>-1); });
  }
  tabs.forEach(function(t){ t.addEventListener("click",function(e){ e.preventDefault(); apply(t.dataset.wtFilter); }); });
  apply("all");
})();

/* FAQ search + category chips (interactions/faq-search.js), for Elementor's Nested Accordion */
(function(){
  var input=document.getElementById("wt-faq-search"); if(!input) return;
  var chips=document.querySelectorAll("[data-wt-faq-cat]"), groups=document.querySelectorAll("[data-wt-faq-group]"), empty=document.getElementById("wt-faq-empty");
  var cat="All";
  function items(g){ return g.querySelectorAll(".e-n-accordion-item, details"); }
  function apply(){
    var q=input.value.trim().toLowerCase(), any=false;
    groups.forEach(function(g){
      var shown=0, catOk = cat==="All" || g.dataset.wtFaqGroup===cat;
      items(g).forEach(function(it){
        var ok = catOk && (!q || it.textContent.toLowerCase().indexOf(q)>-1);
        it.hidden=!ok; if(ok){ shown++; if(q.length>1) it.setAttribute("open",""); }
      });
      g.hidden = shown===0; if(shown) any=true;
    });
    if(empty) empty.hidden=any;
  }
  input.addEventListener("input",apply);
  chips.forEach(function(c){ c.addEventListener("click",function(e){ e.preventDefault(); cat=c.dataset.wtFaqCat;
    chips.forEach(function(x){ x.setAttribute("aria-pressed", String(x===c)); }); apply(); }); });
})();

/* Service-page quick quote cards (.wtqq) */
(function(){
  function track(e,p){ (window.dataLayer=window.dataLayer||[]).push(Object.assign({event:e},p||{})); }
  document.querySelectorAll(".wtqq").forEach(function(card){
    var form=card.querySelector(".wtqq-form"), res=card.querySelector(".wtqq-result"), svc=card.dataset.service;
    card.querySelectorAll(".wtqq-geo").forEach(function(b){ b.addEventListener("click",function(){
      var inp=b.parentNode.querySelector("input"); if(!navigator.geolocation){ inp.focus(); return; }
      inp.value="Finding you…";
      navigator.geolocation.getCurrentPosition(function(p){ inp.value="My current location"; inp.dataset.coords=p.coords.latitude.toFixed(5)+","+p.coords.longitude.toFixed(5); },
        function(){ inp.value=""; inp.focus(); }, {enableHighAccuracy:true,timeout:8000});
    }); });
    card.querySelector(".wtqq-go").addEventListener("click",function(){
      var req=card.querySelector("[data-required]"), err=card.querySelector(".wtqq-err");
      if(req && !req.dataset.coords && (req.value||"").trim().length<3){
        if(err) err.hidden=false; req.setAttribute("aria-invalid","true"); req.focus(); return;
      }
      if(err) err.hidden=true; if(req) req.removeAttribute("aria-invalid");
      var parts=[], vals=[], map="";
      card.querySelectorAll("[data-f]").forEach(function(f){ var v=(f.value||"").trim(); if(!v) return;
        if(f.dataset.coords){ map=" https://maps.google.com/?q="+f.dataset.coords; }
        parts.push(f.dataset.f+": "+v); vals.push(v); });
      card.querySelector("[data-wtqq-sum]").textContent=[svc].concat(vals).join(" · ");
      card.querySelector("[data-wtqq-price]").textContent=card.dataset.price;
      card.querySelector("[data-wtqq-eta]").textContent=card.dataset.eta;
      var sms=card.querySelector("[data-wtqq-sms]"), base=sms.getAttribute("href").split("?")[0];
      sms.href=base+"?&body="+encodeURIComponent("Hi Wassi, I need "+svc+". "+parts.join(". ")+"."+map);
      form.hidden=true; res.hidden=false; res.querySelector("a").focus();
      track("wt_quote_complete",{service:svc,source:"service_page"});
    });
    card.querySelector(".wtqq-back").addEventListener("click",function(){ res.hidden=true; form.hidden=false; });
    var rq=card.querySelector("[data-required]");
    if(rq) rq.addEventListener("input",function(){ if(rq.value.trim().length>=3){ rq.removeAttribute("aria-invalid"); var e=card.querySelector(".wtqq-err"); if(e) e.hidden=true; } });
    card.querySelector("[data-wtqq-sms]").addEventListener("click",function(){ track("wt_sms_click",{source:"service_quote"}); });
  });
})();

/* Mega menu: mark the current page's item */
(function(){
  var cur=location.pathname.replace(/\/+$/,'/')||'/';
  document.querySelectorAll(".wt-mm .e-n-menu-title").forEach(function(t){
    var a=t.querySelector("a[href]"); if(!a) return;
    var p=new URL(a.href, location.href).pathname;
    if(p==="/" ? cur==="/" : cur.indexOf(p)===0) t.classList.add("wt-current");
  });
})();
