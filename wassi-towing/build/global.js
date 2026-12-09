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
  var SMS = "+15874341462";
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

/* Lead forms: place each native form in its quote card's result step; fill hidden quote fields on submit */
(function(){
  document.querySelectorAll(".elementor-widget-form.wt-lead").forEach(function(w){
    var card=w.parentNode.querySelector(".wtqq, .wtq"); if(!card) return;
    var host=card.querySelector(".wtqq-result, [data-wtq-pane='4']"); if(!host) return;
    host.insertBefore(w, host.querySelector(".wtqq-back, [data-wtq-restart]"));
  });
  document.addEventListener("input",function(e){ var t=e.target; if(t.name==="form_fields[name]" || (t.name==="form_fields[phone]" && t.value.replace(/\D/g,"").length>=10)){ t.removeAttribute("aria-invalid"); var er=t.parentNode.querySelector(".wt-ph-err"); if(er) er.remove(); } });
  document.addEventListener("submit",function(e){
    var f=e.target, card=f.closest && f.closest(".wtqq, .wtq"); if(!card || !f.closest(".wt-lead")) return;
    // Towing requests only: block sales pitches, links and non-NANP numbers (server checks the same).
    var nm=f.querySelector('[name="form_fields[name]"]'), locIn=card.querySelector("[data-required], #wtq-addr");
    var typed=((nm&&nm.value)||"")+" "+((locIn&&locIn.value)||"");
    var PITCH=/\b(seo|search engine|backlinks?|link building|web ?sites?|web ?design|web ?develop\w*|developers?|app develop\w*|wordpress|shopify|wix|digital marketing|marketing|social media|smm|ppc|google ads|facebook ads|adwords|advertis\w*|agency|leads? generation|lead gen|more leads|website traffic|ranking|rank (?:on|your|higher)|first page|page one|outsourc\w*|virtual assistant|freelanc\w*|guest post\w*|sponsor\w*|partnership|collaborat\w*|crypto|bitcoin|forex|investment|business loan|funding|free (?:audit|quote|consultation)|redesign|graphic design|logo design|content writing|copywriting|reviews? management|gmb|google business profile|local citations?)\b/i;
    function stop(el,msg){ e.preventDefault(); e.stopImmediatePropagation(); el.setAttribute("aria-invalid","true");
      var er=el.parentNode.querySelector(".wt-ph-err"); if(!er){ er=document.createElement("span"); er.className="elementor-message elementor-message-danger elementor-help-inline elementor-form-help-inline wt-ph-err"; er.setAttribute("role","alert"); el.parentNode.appendChild(er); }
      er.textContent=msg; el.focus(); }
    if(nm && (PITCH.test(typed) || /https?:\/\/|www\.|\.(com|net|org|io|co|in|pk|ca)\b/i.test(typed))){ stop(nm,"This form is only for towing and roadside requests. Sales and marketing offers are not accepted."); return; }
    if(nm && nm.value.trim() && (!/^[\p{L}][\p{L} .'\-]{1,39}$/u.test(nm.value.trim()) || nm.value.trim().split(/\s+/).length>4)){ stop(nm,"Please enter just your name (letters only)."); return; }
    var ph=f.querySelector('[name="form_fields[phone]"]');
    if(ph){ var dg=ph.value.replace(/\D/g,""); if(dg.length===11&&dg[0]==="1") dg=dg.slice(1);
      if(dg.length>=10 && !/^[2-9]\d{2}[2-9]\d{6}$/.test(dg)){ stop(ph,"Please enter a 10-digit Canadian or US phone number."); return; } }
    if(ph){ ph.value=ph.value.trim().replace(/\s+/g,"-");
      var bad=ph.value.replace(/\D/g,"").length<10, er=ph.parentNode.querySelector(".wt-ph-err");
      if(bad){ e.preventDefault(); e.stopImmediatePropagation(); ph.setAttribute("aria-invalid","true");
        if(!er){ er=document.createElement("span"); er.className="elementor-message elementor-message-danger elementor-help-inline elementor-form-help-inline wt-ph-err"; er.setAttribute("role","alert"); ph.parentNode.appendChild(er); }
        er.textContent="Please enter a 10-digit phone number."; ph.focus(); return; }
      ph.removeAttribute("aria-invalid"); if(er) er.remove(); }
    function txt(s){ var el=card.querySelector(s); return el ? el.textContent.trim() : ""; }
    function set(id,v){ var i=f.querySelector('[name="form_fields['+id+']"]'); if(i) i.value=(v||"").slice(0,300); }
    set("details", txt("[data-wtqq-sum], [data-wtq-summary]"));
    set("estimate", txt("[data-wtqq-price], [data-wtq-price]")+" · arrival "+txt("[data-wtqq-eta], [data-wtq-eta]"));
    var sms=card.querySelector("[data-wtqq-sms], [data-wtq-sms]"), m=sms && decodeURIComponent(sms.getAttribute("href")||"").match(/https:\/\/maps\.google\.com\/\?q=[-0-9.,]+/);
    set("maplink", m ? m[0] : "");
    (window.dataLayer=window.dataLayer||[]).push({event:"wt_lead_submit"});
  }, true);
})();
