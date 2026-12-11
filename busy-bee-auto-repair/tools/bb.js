/* Busy Bee Auto Repair – site behaviour (Elementor → Custom Code "Busy Bee – Scripts").
   Source of truth: tools/bb.js in the wpsites_sessions repo (pushed by code.py). */
(function () {
  'use strict';
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- typing word ("trust") ---------- */
  function typing(el) {
    var word = el.getAttribute('data-word') || el.textContent.trim();
    // screen readers get the whole word once (visually hidden text); the animated letters are aria-hidden
    el.innerHTML = '<span class="bb-sr">' + word + '</span><span aria-hidden="true" class="bb-typed"></span><span aria-hidden="true" class="bb-caret"></span><span aria-hidden="true" class="bb-rest"></span>';
    var typed = el.children[1], rest = el.lastChild;
    function show(n) { typed.textContent = word.slice(0, n); rest.textContent = word.slice(n); }
    show(word.length);
    if (reduce) return;
    var i = 0;
    function step() {
      if (i <= word.length) { show(i); i++; setTimeout(step, 170); }
      else { setTimeout(function () { i = 0; step(); }, 3200); }
    }
    setTimeout(step, 600);
  }

  /* ---------- hero vehicle slideshow (10s, buttons jump) ---------- */
  function heroSlider(hero) {
    var slides = $$('.bb-slide', hero), btns = $$('.bb-vbtn', hero), names = $$('.bb-vname', hero);
    if (!slides.length) return;
    var count = slides.length, cur = 0, timer;
    var pts = $$('.bb-pts', hero);
    var labels = btns.map(function (b) { return b.getAttribute('data-label') || b.textContent.trim(); });
    function go(n) {
      cur = (n + count) % count;
      slides.forEach(function (s, i) { s.classList.toggle('is-active', i === cur || i === 0); });
      hero.classList.toggle('is-alt', cur !== 0);
      pts.forEach(function (p, i) { p.classList.toggle('is-active', i === cur); });
      btns.forEach(function (b, i) {
        b.classList.toggle('is-active', i === cur);
        var a = $('a', b); if (a) a.setAttribute('aria-pressed', i === cur ? 'true' : 'false');
      });
      var label = labels[cur] || labels[0];
      names.forEach(function (n) { n.textContent = label; });
    }
    function start() { clearInterval(timer); timer = setInterval(function () { go(cur + 1); }, 10000); }
    btns.forEach(function (b, i) {
      var a = $('a', b) || b;
      a.setAttribute('role', 'button');
      a.addEventListener('click', function (e) { e.preventDefault(); go(i); start(); });
    });
    go(0); start();
  }

  /* ---------- services filter ---------- */
  function serviceFilter(sec) {
    var btns = $$('.bb-filter', sec), cards = $$('[data-cat]', sec);
    btns.forEach(function (b) {
      var a = $('a', b) || b;
      a.setAttribute('role', 'button');
      a.addEventListener('click', function (e) {
        e.preventDefault();
        var f = b.getAttribute('data-filter');
        btns.forEach(function (x) { x.classList.toggle('is-active', x === b); });
        cards.forEach(function (c) {
          var cat = c.getAttribute('data-cat');
          c.classList.toggle('is-filtered', !(f === 'All' || cat === f));
        });
      });
    });
  }

  /* ---------- reveal on scroll (reviews) ---------- */
  function reveal() {
    var els = $$('.bb-reveal');
    if (!('IntersectionObserver' in window) || reduce) { els.forEach(function (e) { e.classList.add('is-in'); }); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } });
    }, { threshold: 0.15 });
    els.forEach(function (e, i) { if (e.classList.contains('bb-review')) e.style.setProperty('--reveal-delay', (i % 6) * 0.06 + 's'); io.observe(e); });
  }

  /* ---------- reviews arrows ---------- */
  function reviewArrows(sec) {
    var track = $('.bb-review-track', sec);
    if (!track) return;
    [['.bb-rev-prev', -1], ['.bb-rev-next', 1]].forEach(function (p) {
      var el = $(p[0] + ' a', sec) || $(p[0], sec);
      if (!el) return;
      el.setAttribute('role', 'button');
      el.setAttribute('aria-label', p[1] < 0 ? 'Previous reviews' : 'Next reviews');
      el.addEventListener('click', function (e) {
        e.preventDefault();
        track.scrollBy({ left: p[1] * Math.min(track.clientWidth * 0.9, 560), behavior: 'smooth' });
      });
    });
  }

  /* ---------- symptom checker: make→model dropdowns, vehicle preview, instant guidance ---------- */
  var RULES = [
    { k: /brak|squeal|grind|pedal|stopping/i, t: 'Brakes', u: 2, svc: 'Brake repair & replacement',
      c: ['Worn brake pads or rotors', 'Sticking caliper or slide pins', 'Low or contaminated brake fluid'],
      d: 'Drive gently and leave extra stopping distance. If the pedal feels soft or the car pulls hard, stop driving and call us.',
      f: 'Listen for grinding when braking and check the brake-fluid level under the hood.' },
    { k: /start|crank|click|battery|dead|jump/i, t: 'Starting & charging', u: 1, svc: 'Battery & alternator service',
      c: ['Weak or failing battery (common in Calgary cold)', 'Corroded battery terminals', 'Faulty starter or alternator'],
      d: 'Usually safe once running, but avoid short trips and switch off accessories until it is tested.',
      f: 'Look for white or green corrosion on the battery terminals.' },
    { k: /overheat|temp|coolant|steam|radiator|antifreeze/i, t: 'Cooling system', u: 3, svc: 'Cooling system & radiator',
      c: ['Low coolant or a leak', 'Failing thermostat or water pump', 'Radiator fan not switching on'],
      d: 'Do not keep driving an overheating engine – pull over, switch off and call us. Never open a hot radiator cap.',
      f: 'With the engine cold, check the coolant reservoir level and look for puddles under the car.' },
    { k: /check engine|engine light|warning light|misfire|rough idle|stall|hesitat/i, t: 'Engine & diagnostics', u: 2,
      svc: 'Computer diagnostics & electrical',
      c: ['Ignition fault – spark plugs or coils', 'Sensor fault (O2, MAF) or vacuum leak', 'Loose fuel cap (evap code)'],
      d: 'A steady light: book soon. A flashing light means a misfire – reduce speed and avoid hard acceleration.',
      f: 'Tighten the fuel cap and note whether the light is steady or flashing.' },
    { k: /vibrat|shak|wobble|pull|align|steering|clunk|bump|suspension/i, t: 'Suspension, steering & tires', u: 2,
      svc: 'Suspension & steering repair',
      c: ['Wheel balance or tire wear', 'Worn suspension or steering parts', 'Alignment out after potholes'],
      d: 'Keep speeds moderate. If the steering feels loose, get it checked before highway driving.',
      f: 'Check tire pressures and look for uneven wear or bulges on the tires.' },
    { k: /transmission|gear|shift|slip|clutch/i, t: 'Transmission', u: 2, svc: 'Transmission repair',
      c: ['Low or old transmission fluid', 'Worn clutch or shift solenoid', 'Software/adaptation fault'],
      d: 'Avoid heavy loads and towing until it is checked – slipping can cause further damage.',
      f: 'Note when it happens: cold, hot, a specific gear or under acceleration.' },
    { k: /oil|leak|smoke|burn|smell/i, t: 'Leaks, smoke & smells', u: 2, svc: 'Engine maintenance & repair',
      c: ['Oil leaking onto hot exhaust parts', 'Overdue oil change or low oil', 'Coolant or fluid leak'],
      d: 'If you see smoke from under the hood or smell burning, stop and call us. Otherwise book soon.',
      f: 'Check the dipstick oil level and the colour of any drips under the car.' },
    { k: /noise|rattle|squeak|hum|whine|knock|tick/i, t: 'Unusual noise', u: 1, svc: 'Computer diagnostics & electrical',
      c: ['Loose heat shield or exhaust part', 'Worn belt, bearing or pulley', 'Suspension or brake hardware'],
      d: 'Usually OK to drive to the shop. A loud knock from the engine is the exception – stop and call.',
      f: 'Note when the noise happens: speed, turning, braking or idle.' }
  ];
  var URG = ['', 'Low – book at your convenience', 'Medium – book in the next few days', 'High – stop driving and call us'];

  function checker(sec) {
    var f = function (id) { return $('[name="form_fields[' + id + ']"]', sec); };
    var title = $('.bb-veh-title .elementor-heading-title', sec), year = $('.bb-veh-year', sec), km = $('.bb-veh-km', sec);
    var out = $('.bb-result', sec), form = $('form', sec);
    var issue = f('issue'), make = f('make'), model = f('model'), cars = window.BB_CARS || {};
    var opts = model ? Array.prototype.slice.call(model.options) : [];

    function filterModels() {
      var mk = make ? make.value : '';
      opts.forEach(function (o, i) {
        var show = i === 0 || o.value === 'Other / not listed' || (mk && o.value.indexOf(mk + ' ') === 0 && cars[mk]);
        o.hidden = o.disabled = !show;
      });
      if (model && model.selectedOptions[0] && model.selectedOptions[0].disabled) model.value = '';
      model && (model.disabled = !mk);
    }
    function upd() {
      var md = model && model.value && model.value !== 'Other / not listed' ? model.value : (make ? make.value : '');
      var y = (f('year') || {}).value || '', m = (f('mileage') || {}).value || '';
      if (title) title.textContent = md || 'Let’s meet your car.';
      if (year) year.textContent = y || 'Year';
      if (km) km.textContent = m ? Number(m).toLocaleString('en-CA') + ' km' : 'Mileage';
      photo();
    }
    /* real Busy Bee customer photo for the chosen make/model (window.BB_VEH from tools/veh_photos.py) */
    var V = window.BB_VEH, img = $('.bb-veh-img img', sec), cap = $('.bb-veh-cap .elementor-heading-title', sec),
      note = $('.bb-veh-note .elementor-heading-title', sec), cur = V ? V.d : '';
    function photo() {
      if (!V || !img) return;
      var mk = make ? make.value : '', md = model ? model.value : '', key = V.md[md] || V.mk[mk] || V.d, p = V.ph[key];
      var exact = !!(V.md[md] || V.mk[mk]);
      if (cap) cap.textContent = exact ? 'REAL ' + (mk || '').toUpperCase() + ' WE SERVICED' : 'REAL BUSY BEE CUSTOMER VEHICLE';
      if (note) note.textContent = exact ? p.l : (mk ? 'We service ' + mk + ' too – call to confirm' : 'Photographed at our NE Calgary shop');
      if (key === cur || !p) return;
      cur = key; img.style.opacity = 0;
      setTimeout(function () { img.removeAttribute('srcset'); img.removeAttribute('sizes'); img.src = p.u; img.alt = p.l + ' at Busy Bee Auto Repair, Calgary';
        img.onload = function () { img.style.opacity = 1; }; }, 220);
    }
    if (make) make.addEventListener('change', function () { filterModels(); upd(); });
    if (model) model.addEventListener('change', upd);
    ['year', 'mileage'].forEach(function (k) { var i = f(k); if (i) { i.addEventListener('input', upd); i.addEventListener('change', upd); } });
    filterModels();
    $$('.bb-chips button', sec).forEach(function (b) {
      b.addEventListener('click', function () {
        if (!issue) return;
        var add = b.getAttribute('data-add');
        issue.value = issue.value ? issue.value.replace(/\s+$/, '') + (/[.!?]$/.test(issue.value.trim()) ? ' ' : '. ') + add : add;
        issue.focus();
      });
    });

    function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
    function guidance() {
      var txt = issue ? issue.value : '', hits = RULES.filter(function (r) { return r.k.test(txt); }).slice(0, 2);
      var u = hits.reduce(function (a, r) { return Math.max(a, r.u); }, 1);
      var veh = (title && title.textContent !== 'Let’s meet your car.') ? title.textContent : 'your vehicle';
      var h = '<div class="bb-res-head"><span>03 / INSTANT GUIDANCE</span><span class="bb-res-urg bb-u' + u + '">' + URG[u] + '</span></div>' +
        '<h4>What could be happening with ' + esc(veh) + '</h4>';
      if (!hits.length) {
        h += '<p>We couldn’t match your description to a common pattern – that’s fine. A technician will read it and call you with next steps.</p>';
      }
      hits.forEach(function (r) {
        h += '<div class="bb-res-block"><strong>' + r.t + '</strong><ul>' + r.c.map(function (c) { return '<li>' + c + '</li>'; }).join('') +
          '</ul><p><b>Can I drive it?</b> ' + r.d + '</p><p><b>Quick check:</b> ' + r.f + '</p>' +
          '<a href="#services">Related service: ' + r.svc.replace(/&/g, '&amp;') + ' ↗︎</a></div>';
      });
      h += '<p class="bb-res-note">This is general guidance, not a diagnosis. Your details have been sent to our shop.</p>' +
        '<div class="bb-res-cta"><a class="bb-res-book" href="#book">Book an inspection</a><a class="bb-res-call" href="tel:+14039305888">Call (403) 930-5888</a></div>';
      out.innerHTML = h; out.classList.add('is-shown');
    }
    if (form && out && window.jQuery) {
      jQuery(form).on('submit_success', function () { guidance(); setTimeout(function () { out.scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }, 50); });
    }
  }

  /* ---------- winter popup: once per session after 650px of scroll (≥901px) ---------- */
  function winterPopup() {
    var sec = $('[data-popup]');
    if (!sec) return;
    var id = sec.getAttribute('data-popup');
    function onScroll() {
      if (window.innerWidth < 901 || window.scrollY < 650 || $('.elementor-popup-modal:not([style*="display: none"])')) return;
      try { if (sessionStorage.getItem('busy-bee-winter-preview')) { window.removeEventListener('scroll', onScroll); return; }
            sessionStorage.setItem('busy-bee-winter-preview', 'seen'); } catch (e) { return; }
      window.removeEventListener('scroll', onScroll);
      if (window.elementorProFrontend && elementorProFrontend.modules && elementorProFrontend.modules.popup) {
        elementorProFrontend.modules.popup.showPopup({ id: id });
      }
    }
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ---------- seamless marquees: clone groups until the strip is wider than the screen ---------- */
  function marquee(track, pxPerSec) {
    var groups = Array.prototype.slice.call(track.children);
    if (!groups.length) return;
    var first = groups[0];
    function setup() {
      var gw = first.getBoundingClientRect().width + (parseFloat(getComputedStyle(track).columnGap) || 0);
      if (!gw) return;
      while (track.children.length < 40 && track.scrollWidth < window.innerWidth + gw * 2) {
        var c = first.cloneNode(true); c.setAttribute('aria-hidden', 'true');
        c.querySelectorAll('img').forEach(function (i) { i.alt = ''; i.loading = 'eager'; });
        track.appendChild(c);
      }
      track.style.setProperty('--bb-shift', (-gw) + 'px');
      track.style.animationDuration = (gw / pxPerSec) + 's';
      track.classList.add('bb-loop');
    }
    setup();
    window.addEventListener('resize', setup);
    window.addEventListener('load', setup);
  }

  /* ---------- /services/: hero photo switch, service cards → request form, form → WhatsApp ---------- */
  function servicesPage(hero) {
    var slides = $$('.bb-sm-slide', hero), btns = $$('.bb-sm-sel', hero), cur = 0, timer;
    function go(n) {
      cur = (n + slides.length) % slides.length;
      slides.forEach(function (s, i) { s.classList.toggle('is-active', i === cur); });
      btns.forEach(function (b, i) { b.classList.toggle('is-active', i === cur); var a = $('a', b); if (a) a.setAttribute('aria-pressed', i === cur); });
    }
    btns.forEach(function (b, i) {
      var a = $('a', b) || b; a.setAttribute('role', 'button');
      a.addEventListener('click', function (e) { e.preventDefault(); go(i); clearInterval(timer); timer = setInterval(function () { go(cur + 1); }, 8000); });
    });
    timer = setInterval(function () { go(cur + 1); }, 8000);
  }
  function serviceRequest(form) {
    var val = function (id) { var f = $('[name="form_fields[' + id + ']"]', form); return f ? f.value.trim() : ''; };
    $$('.bb-sm-card[data-service]').forEach(function (c) {
      c.addEventListener('click', function () {
        var sel = $('[name="form_fields[service]"]', form); if (sel) sel.value = c.getAttribute('data-service');
      });
    });
    // Elementor submits the form (email to the shop); we also open WhatsApp with the same details
    form.addEventListener('submit', function () {
      if (!form.checkValidity()) return;
      var lines = ['Hi Busy Bee, I\'d like to request a service.', 'Name: ' + val('name'), 'Phone: ' + val('phone')];
      if (val('vehicle')) lines.push('Vehicle: ' + val('vehicle'));
      if (val('service')) lines.push('Service: ' + val('service'));
      if (val('issue')) lines.push('Issue: ' + val('issue'));
      window.open('https://wa.me/14039305888?text=' + encodeURIComponent(lines.join('\n')), '_blank', 'noopener');
    });
  }

  /* ---------- form guard: blocks bots and sales pitches before Elementor sends the email ----------
     Runs in the capture phase on document, so a blocked submit never reaches Elementor's handler.
     1) bots: no real typing/selection in the form, or submitted < 3 s after the first interaction
     2) links: website addresses are not needed for a car-service request
     3) solicitation: SEO / guest-post / marketing / web-design / crypto pitches
     Server-side backup: Elementor's native honeypot field on every form (see el.harden_forms). */
  // Pitch detection runs on a normalised copy of what was typed: lower-case, accents removed, and letters split by dots/spaces/dashes
  // re-joined ("S.E.O", "s e o", "w-e-b-s-i-t-e" → "seo", "website") so the usual tricks don't slip through.
  var BB_SPAM = new RegExp('\\b(' + [
    // SEO / search
    'seo', 'search engine', 'local search', 'keyword(s)? research', 'on-?page', 'off-?page', 'serp', 'organic (traffic|ranking|search|growth|leads)',
    'rank(ing|ings)? (higher|better|your|you|on|in|#?1|number one|top)', '(first|1st|top) (page|position|spot|3|three) (of|on|in) google',
    'google (ranking|ranks|ads|adwords|maps (ranking|optimi[sz]ation|listing)|business (profile|listing) optimi[sz]ation|my business optimi[sz]ation|listing)',
    'back ?links?', 'link ?building', 'guest ?post(s|ing)?', 'domain (authority|rating)', '\\bda\\b ?\\d+', 'citations?',
    // marketing / leads / ads
    'digital marketing', 'online marketing', 'internet marketing', 'marketing (agency|services?|campaign|strategy|expert|specialist|team|package|plan)',
    'social media (marketing|management|manager|ads|posts|growth|presence)', '(facebook|instagram|meta|tiktok|google|youtube) ads?',
    'ppc', 'pay per click', 'adwords', 'paid ads', 'ad campaign', 'lead ?gen(eration)?', '(more|qualified|new|extra|steady) (leads|customers|calls|clients|bookings|appointments)',
    'appointment setting', 'cold (calling|email)', 'email marketing', 'sms marketing', 'reputation management', '(more|5-?star|fake|positive) reviews',
    'online (presence|visibility|reputation)', '(increase|boost|grow|drive|double|triple) (your )?(traffic|sales|revenue|business|visibility|leads|customers)',
    'grow(ing)? your (business|brand)', 'branding', 'brand awareness', 'influencer',
    // websites / software
    'web ?site (design|redesign|development|developer|makeover|audit|speed|maintenance|builder)', '(new|modern|better|professional) (web ?site|site)',
    'web ?(design|designer|designing|development|developer|dev|agency|services)', 'wordpress', 'shopify', 'wix', 'squarespace', 'landing page',
    '(your|ur) (web ?site|site)( is| was|\'s|s)? (not|isn.?t|outdated|old|slow|broken|down|missing|losing|hard|difficult|lacking|not mobile)',
    'mobile[- ]friendly', 'page speed', 'site speed', 'ui/?ux', '(mobile )?app development', 'software (development|company|solution)', 'saas', 'crm',
    'chat ?bot', 'ai (agent|assistant|receptionist|chatbot|automation|calling)', 'automation (services|solution)', 'graphic design', 'logo design',
    'video (editing|production)', 'content (writ(ing|er)|creation|marketing)', 'copywrit(ing|er)', 'article submission', 'sponsored (post|article|content)',
    // outsourcing / finance / misc pitches
    'white ?label', 'virtual assistant', 'outsourc(e|ing)', 'freelanc(e|er|ing)', '(digital|marketing|seo|web|creative|design|development|advertising|ad|media) agency', 'consultan(t|cy)', 'partnership opportunit(y|ies)',
    'business (proposal|funding|loan|financing|opportunity)', 'merchant (services|account)', 'credit card processing', 'payment processing',
    'bookkeeping', 'payroll services', 'crypto', 'bitcoin', 'forex', 'casino', 'betting', 'loan offer', 'investment opportunit(y|ies)',
    'free (audit|consultation|analysis|website)', 'quick question about your (business|website)', 'i (noticed|came across|checked|was checking|went through|reviewed|audited|analy[sz]ed) your (web ?site|site|online|google|business listing|listing)',
    '(build|rebuild|redesign|design|revamp|upgrade|improve|optimi[sz]e|fix|update) (your|a new|ur) (web ?site|site|online presence)',
    'we (help|helped) (businesses|companies|shops|auto shops|local businesses)', 'are you (the|a) (business )?owner', 'decision ?maker'
  ].join('|') + ')\\b', 'i');
  function bbNorm(t) {
    t = (t || '').toLowerCase();
    try { t = t.normalize('NFKD').replace(/[̀-ͯ]/g, ''); } catch (e) {}
    // re-join letters separated by single dots/spaces/dashes/underscores: "s.e.o" / "w e b s i t e" → "seo" / "website"
    t = t.replace(/\b(?:[a-z][\s.\-_*]{1,2}){2,}[a-z]\b/g, function (m) { return m.replace(/[\s.\-_*]/g, ''); });
    return t.replace(/\s+/g, ' ');
  }
  function formGuard() {
    var started = new WeakMap();
    document.addEventListener('input', function (e) { var f = e.target.closest && e.target.closest('.bb-guard form'); if (f && !started.has(f)) started.set(f, Date.now()); }, true);
    document.addEventListener('change', function (e) { var f = e.target.closest && e.target.closest('.bb-guard form'); if (f && !started.has(f)) started.set(f, Date.now()); }, true);
    function say(form, msg) {
      var box = form.querySelector('.bb-guard-msg');
      if (!box) { box = document.createElement('div'); box.className = 'bb-guard-msg'; box.setAttribute('role', 'alert'); form.appendChild(box); }
      box.textContent = msg;
    }
    document.addEventListener('submit', function (e) {
      var form = e.target; if (!form.closest || !form.closest('.bb-guard')) return;
      var text = Array.prototype.map.call(form.querySelectorAll('input[type=text],input[type=email],input:not([type]),textarea'),
        function (i) { return i.value; }).join(' ');
      var t0 = started.get(form), why = '';
      if (!t0 || Date.now() - t0 < 3000) why = 'Please take a moment to fill in the form, then send it again.';
      else if (/(https?:\/\/|www\.|\b[a-z0-9-]+\.(com|net|org|io|co|biz|info|xyz|online|site|agency)\b)/i.test(text.replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '')))
        why = 'Please remove website links – we only need your vehicle details.';
      else if (BB_SPAM.test(bbNorm(text))) why = 'This form is for vehicle service requests only. For anything else, please call (403) 930-5888.';
      if (why) { e.preventDefault(); e.stopImmediatePropagation(); say(form, why); }
      else { var b = form.querySelector('.bb-guard-msg'); if (b) b.remove(); }
    }, true);
  }

  /* ---------- mobile menu: tapping a parent item (Services) opens its list instead of leaving the page ---------- */
  function mobileMenu() {
    // lock page scrolling while the menu card is open (so swipes scroll the menu, not the page behind it)
    function sync() {
      var open = window.innerWidth <= 1023 && $$('.bb-mega .e-n-menu-toggle').some(function (t) { return t.getAttribute('aria-expanded') === 'true'; });
      document.documentElement.classList.toggle('bb-menu-open', open);
    }
    $$('.bb-mega .e-n-menu-toggle').forEach(function (t) { new MutationObserver(sync).observe(t, { attributes: true, attributeFilter: ['aria-expanded'] }); });
    window.addEventListener('resize', sync);
    document.addEventListener('click', function (e) {
      if (window.innerWidth > 1023) return;
      var a = e.target.closest && e.target.closest('.bb-mega .e-n-menu-title-container');
      if (!a) return;
      var btn = a.parentElement.querySelector('.e-n-menu-dropdown-icon');
      if (!btn) return;
      e.preventDefault(); e.stopPropagation(); btn.click();
    }, true);
  }

  function init() {
    mobileMenu();
    formGuard();
    $$('.bb-sm-hero').forEach(servicesPage);
    $$('.bb-sm-form form').forEach(serviceRequest);
    $$('.bb-sm-brand-track').forEach(function (t) { marquee(t, 57.8); });
    $$('.bb-marquee-track').forEach(function (t) { marquee(t, 940 / 30); });
    $$('.bb-ribbon-track').forEach(function (t) { marquee(t, 1083 / 35); });
    $$('.bb-type').forEach(typing);
    $$('.bb-hero, .bb-mhero').forEach(heroSlider);
    $$('.bb-services').forEach(serviceFilter);
    $$('.bb-reviews').forEach(reviewArrows);
    $$('.bb-checker').forEach(checker);
    reveal();
    winterPopup();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* ===== Analytics: conversion events for Google Tag Manager → GA4 (Nov 2026) =====
   Pushes dataLayer events that GTM can turn into GA4 events / key events with a "Custom Event" trigger:
     phone_click · whatsapp_click · email_click · directions_click  (link type, text, page – no personal data)
     form_submit_success  (Elementor Pro form sent successfully – form name + page only, never the field values) */
(function () {
  var dl = window.dataLayer = window.dataLayer || [];
  function kind(h) {
    if (/^tel:/i.test(h)) return 'phone_click';
    if (/wa\.me\/|whatsapp\.com/i.test(h)) return 'whatsapp_click';
    if (/^mailto:/i.test(h)) return 'email_click';
    if (/google\.[a-z.]+\/maps|maps\.google\.|maps\.app\.goo\.gl|goo\.gl\/maps/i.test(h)) return 'directions_click';
    return null;
  }
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var h = a.getAttribute('href') || '', ev = kind(h);
    if (!ev) return;
    dl.push({ event: ev, link_url: h.split('?')[0], link_text: (a.innerText || a.getAttribute('aria-label') || '').trim().slice(0, 80),
              page_path: location.pathname });
  }, true);
  function forms() {
    if (!window.jQuery) return;
    jQuery(document).on('submit_success', 'form.elementor-form', function (e) {
      var f = e.currentTarget || e.target;
      dl.push({ event: 'form_submit_success', form_name: (f.getAttribute('name') || f.id || 'form').slice(0, 60), page_path: location.pathname });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', forms); else forms();
})();

/* ===== Link hygiene (Dec 2026) =====
   - every link that opens a new tab gets rel="noopener" (security + SEO audit tools flag its absence)
   - the Trustindex reviews widget renders two icon-only links (Google logo, "verified" badge) with no text → give them a label */
(function () {
  function fix(root) {
    (root || document).querySelectorAll('a[target="_blank"]').forEach(function (a) {
      var rel = (a.getAttribute('rel') || '').split(/\s+/).filter(Boolean);
      if (rel.indexOf('noopener') < 0) { rel.push('noopener'); a.setAttribute('rel', rel.join(' ')); }
    });
    (root || document).querySelectorAll('.ti-widget a[href]').forEach(function (a) {
      if (a.innerText.trim() || a.getAttribute('aria-label')) return;
      var h = a.getAttribute('href') || '';
      a.setAttribute('aria-label', /trustindex/.test(h) ? 'Reviews verified by Trustindex' : /google\./.test(h) ? 'See Busy Bee Auto Repair reviews on Google' : 'Open link');
    });
  }
  function init() {
    fix();
    // the reviews widget and popups render after load
    if (window.MutationObserver) {
      var t, mo = new MutationObserver(function () { clearTimeout(t); t = setTimeout(fix, 300); });
      mo.observe(document.body, {childList: true, subtree: true});
      setTimeout(function () { mo.disconnect(); fix(); }, 15000);  // widgets are in by then; stop watching (page speed)
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* ===== Accessibility fixes for Elementor markup (Dec 2026) =====
   - Accordion titles are role="button" but Elementor also toggles aria-selected (only valid on tabs) → drop it; aria-expanded stays.
   - The scrolling ribbon/marquee duplicates its strip for a seamless loop; the copies are aria-hidden, so their links must not take
     keyboard focus either (tabindex -1). */
(function () {
  function clean(root) {
    (root || document).querySelectorAll('.elementor-tab-title[role="button"][aria-selected]').forEach(function (t) { t.removeAttribute('aria-selected'); });
    // the question text is wrapped in an <a> with no href (not a link, an extra tab stop, flagged as an uncrawlable link) → plain span;
    // the H3 itself stays the focusable toggle (role=button, tabindex=0, aria-expanded)
    (root || document).querySelectorAll('.elementor-tab-title a.elementor-accordion-title:not([href])').forEach(function (a) {
      var s = document.createElement('span'); s.className = a.className; s.innerHTML = a.innerHTML; a.replaceWith(s);
    });
    (root || document).querySelectorAll('[aria-hidden="true"] a[href], [aria-hidden="true"] button, [aria-hidden="true"] input, [aria-hidden="true"] select, [aria-hidden="true"] textarea')
      .forEach(function (f) { if (f.getAttribute('tabindex') !== '-1') f.setAttribute('tabindex', '-1'); });
  }
  function init() {
    clean();
    document.addEventListener('click', function (e) {
      if (e.target.closest && e.target.closest('.elementor-tab-title')) setTimeout(clean, 0);
    });
    setTimeout(clean, 1500);  // widgets that render late
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* ===== Landmarks (Dec 2026): the Astra theme wraps page content in div#content, so there is no <main> landmark.
   Give it role="main" (lets screen-reader users jump straight to the content). Header/footer landmarks come from Elementor. */
(function () {
  if (document.querySelector('main, [role="main"]')) return;
  var c = document.getElementById('content');
  if (c) c.setAttribute('role', 'main');
})();

/* ===== Home: process timeline lights up when it scrolls into view (Dec 2026) ===== */
(function () {
  function init() {
    var t = document.querySelector('.bb-timeline'); if (!t) return;
    if (!('IntersectionObserver' in window)) { t.classList.add('is-in'); return; }
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { t.classList.add('is-in'); io.disconnect(); } }); },
      { threshold: 0.35 });
    io.observe(t);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

/* Work gallery: each tile is an image link with no text – name it from the photo title so screen readers announce it. */
(function () {
  function label() {
    document.querySelectorAll('a.e-gallery-item:not([aria-label])').forEach(function (a) {
      var t = a.getAttribute('data-elementor-lightbox-title') || 'Busy Bee workshop photo';
      a.setAttribute('aria-label', 'Open photo: ' + t);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', label); else label();
})();

/* H2 key-word highlight: choose the variant from the real background behind each heading (light / dark / yellow). */
(function () {
  function bgOf(el) {
    for (var n = el; n && n !== document.documentElement; n = n.parentElement) {
      var cs = getComputedStyle(n);
      if (cs.backgroundImage && cs.backgroundImage !== 'none' && !/gradient/.test(cs.backgroundImage)) return 'dark'; // photo backgrounds carry dark overlays
      var m = cs.backgroundColor.match(/[\d.]+/g);
      if (m && (m[3] === undefined || +m[3] > 0.5)) {
        var r = +m[0], g = +m[1], b = +m[2];
        if (r > 200 && g > 170 && b < 90) return 'yellow';
        return (0.2126 * r + 0.7152 * g + 0.0722 * b) > 140 ? 'light' : 'dark';
      }
    }
    return 'light';
  }
  function run() {
    document.querySelectorAll('.bb-hl').forEach(function (s) {
      var v = bgOf(s.parentElement);
      if (v !== 'dark') s.classList.add('bb-hl--' + v);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
})();

/* Auto-sticky (desktop ≥1025px): in any two-column section layout where one column is much shorter than the other
   (e.g. heading + button beside a long FAQ / checklist / article), the short column stays in view while the long one scrolls.
   Columns already marked .bb-sticky-col in Elementor are kept. Skips the hero, header, footer, popups, sliders and cards. */
(function () {
  var MQ = window.matchMedia('(min-width: 1025px)'), TOP = 120;
  function cols(row) {
    return Array.prototype.filter.call(row.children, function (c) {
      return c.classList.contains('e-con') && c.offsetParent !== null && getComputedStyle(c).position !== 'absolute';
    });
  }
  function sideBySide(a, b) {
    var ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
    return Math.abs(ra.top - rb.top) < 40 && (ra.right <= rb.left + 2 || rb.right <= ra.left + 2);
  }
  function run() {
    document.querySelectorAll('.bb-auto-sticky').forEach(function (c) { c.classList.remove('bb-auto-sticky'); });
    if (!MQ.matches) return;
    var vh = window.innerHeight;
    document.querySelectorAll('.elementor-location-single .e-con, .elementor-location-archive .e-con, [data-elementor-type="wp-page"] .e-con, [data-elementor-type="container"] .e-con, [data-elementor-type="single-post"] .e-con')
      .forEach(function (row) {
        if (row.closest('.bb-hero, .bb-mhero, header, footer, .elementor-location-header, .elementor-location-footer, .elementor-popup-modal, .swiper, .bb-contact-card, .bb-cta-bar')) return;
        var c = cols(row);
        if (c.length !== 2 || !sideBySide(c[0], c[1])) return;
        if (c[0].classList.contains('bb-sticky-col') || c[1].classList.contains('bb-sticky-col')) return;
        c.forEach(function (x) { x.style.alignSelf = 'flex-start'; });
        var h0 = c[0].offsetHeight, h1 = c[1].offsetHeight;
        c.forEach(function (x) { x.style.alignSelf = ''; });
        var shortC = h0 < h1 ? c[0] : c[1], s = Math.min(h0, h1), l = Math.max(h0, h1);
        if (l > vh * 0.9 && l > s * 1.5 && s < vh - TOP - 20) shortC.classList.add('bb-auto-sticky');
      });
  }
  var t; function later() { clearTimeout(t); t = setTimeout(run, 250); }
  window.addEventListener('load', run);
  window.addEventListener('resize', later);
  if (MQ.addEventListener) MQ.addEventListener('change', later);
})();
