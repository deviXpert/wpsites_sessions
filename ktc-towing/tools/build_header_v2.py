"""Header redesign (template 3707) + its CSS snippet.

Reads wp-backup/tpl-3707-pre-redesign.json, writes built_tpl_3707_v2.json and ../header-design-snippet.html.
- Orange trust strip (very top): slimmer.
- Black utility bar: live "Dispatch open 24/7" dot + address | email + WhatsApp.
- Main bar: sticky on scroll (Elementor Pro sticky), animated menu underline,
  "24/7 Emergency Towing (587) 435-0770" call block instead of the plain CALL NOW button.
"""
import json, random

random.seed("ktc-header-v2")
t = json.load(open("wp-backup/tpl-3707-pre-redesign.json"))
data = json.loads(t["meta"]["_elementor_data"])
idx = {}
def index(els):
    for e in els:
        idx[e["id"]] = e
        index(e.get("elements", []))
index(data)
S = lambda i: idx[i]["settings"]
def nid():
    while True:
        i = "%07x" % random.getrandbits(28)
        if i not in idx:
            idx[i] = None
            return i
LINK = lambda u, ext="": {"url": u, "is_external": ext, "nofollow": "", "custom_attributes": ""}
WA = "https://api.whatsapp.com/send/?phone=15874350770&text=Hi+KTC+Towing%2C+I+need+help+with+my+vehicle."

# 1. trust strip: slimmer band
strip_html = S(idx["86c62d1"]["elements"][0]["id"])
strip_html["html"] = (strip_html["html"]
    .replace(".ktc-trust__i{display:inline-flex;align-items:center;gap:8px;padding:11px 28px;color:#111;font-weight:700;font-size:15px;line-height:1.2}",
             ".ktc-trust__i{display:inline-flex;align-items:center;gap:8px;padding:8px 26px;color:#111;font-weight:700;font-size:13.5px;line-height:1.2;letter-spacing:.2px}"))

# 2. black utility bar
S("8245ec7")["css_classes"] = "ktc-hbar"
S("d2c699f")["width"] = {"unit": "%", "size": 55}
S("c2c9f1c")["width"] = {"unit": "%", "size": 45}
S("9568583")["view"] = "inline"
S("9568583")["icon_list"] = [
    {"_id": nid(), "text": "Dispatch open 24/7", "selected_icon": {"value": "fas fa-circle", "library": "fa-solid"}},
    {"_id": nid(), "text": "347 39 Ave SE, Calgary, AB", "selected_icon": {"value": "fas fa-map-marker-alt", "library": "fa-solid"},
     "link": LINK("https://maps.app.goo.gl/9Uio9mXzYjVEeNfdA", "on")},
]
S("1af855d")["view"] = "inline"
S("1af855d")["icon_list"] = [
    {"_id": nid(), "text": "info@ktctowing.ca", "selected_icon": {"value": "fas fa-envelope", "library": "fa-solid"}, "link": LINK("mailto:info@ktctowing.ca")},
    {"_id": nid(), "text": "WhatsApp us", "selected_icon": {"value": "fab fa-whatsapp", "library": "fa-brands"}, "link": LINK(WA, "on")},
]
# The icon-list widgets rendered clipped icons in the dark bar; use plain markup instead.
I_PIN = '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path fill="currentColor" d="M12 2a7 7 0 00-7 7c0 5.3 7 13 7 13s7-7.7 7-13a7 7 0 00-7-7zm0 9.5A2.5 2.5 0 1112 6.5a2.5 2.5 0 010 5z"/></svg>'
I_MAIL = '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
I_WA = '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-3.3-.8-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.4c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.2z"/></svg>'
def hbar_html(code, cls):
    return {"id": nid(), "elType": "widget", "widgetType": "html", "elements": [], "settings": {"_css_classes": cls, "html": code}}
idx["d2c699f"]["elements"] = [hbar_html(
    '<div class="ktc-hb"><span class="ktc-hb__live"><i aria-hidden="true"></i>Dispatch open 24/7</span>'
    f'<a class="ktc-hb__a" href="https://maps.app.goo.gl/9Uio9mXzYjVEeNfdA" target="_blank" rel="noopener">{I_PIN}347 39 Ave SE, Calgary, AB</a></div>', "ktc-hbar-l")]
idx["c2c9f1c"]["elements"] = [hbar_html(
    f'<div class="ktc-hb ktc-hb--r"><a class="ktc-hb__a" href="mailto:info@ktctowing.ca">{I_MAIL}info@ktctowing.ca</a>'
    f'<a class="ktc-hb__a ktc-hb__wa" href="{WA}" target="_blank" rel="noopener">{I_WA}WhatsApp us</a></div>', "ktc-hbar-r")]
ZERO = {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}
for c in ("d2c699f", "c2c9f1c"):
    for bp in ("", "_tablet", "_mobile"): S(c)["padding" + bp] = dict(ZERO)
S("c2c9f1c")["flex_justify_content"] = "center"

# 3. main bar: sticky + class hooks
m = S("e2ce504")
m["css_classes"] = "ktc-hmain"
m.update({"sticky": "top", "sticky_on": ["desktop", "tablet", "mobile"], "sticky_offset": 0, "sticky_effects_offset": 40,
          "background_color": "#FFFFFF"})
S("ef0cedb")["width"] = {"unit": "%", "size": 42, "sizes": []}   # original logo size (client: "as it was")
S("ef0cedb")["image"]["alt"] = "KTC Towing logo"

# 4. call block replaces the CALL NOW button
PHONE = ('<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 006.6 6.6'
         'l2.2-2.2a1 1 0 011-.25 11.4 11.4 0 003.6.57 1 1 0 011 1V20a1 1 0 01-1 1A17 17 0 013 4a1 1 0 011-1h3.5a1 1 0 011 1c0 1.25.2 2.45.57 3.6'
         'a1 1 0 01-.25 1z"/></svg>')
call = {"id": nid(), "elType": "widget", "widgetType": "html", "elements": [], "settings": {"_css_classes": "ktc-hcall-w", "html":
    f'<a class="ktc-hcall" href="tel:+15874350770" aria-label="Call KTC Towing 24/7 at (587) 435-0770">'
    f'<span class="ktc-hcall__ic">{PHONE}</span>'
    '<span class="ktc-hcall__txt"><small>24/7 Emergency Towing</small><strong>(587) 435-0770</strong></span>'
    '<span class="ktc-hcall__short">Call Now</span></a>'}}
idx["2536ee2"]["elements"] = [call]
S("2536ee2")["flex_align_items"] = "flex-end"

json.dump(data, open("built_tpl_3707_v2.json", "w"))

CSS = r"""<!--
  KTC Towing – Header design
  Elementor > Custom Code > "KTC – Header design" (location: <head>)

  Styles the header template (Templates > Theme Builder > "New Header"):
  - .ktc-hbar   black utility bar (.ktc-hb markup in the header's two HTML widgets):
                green "Dispatch open 24/7" pulse, address | email, WhatsApp
  - .ktc-hmain  main white bar: logo, menu, call block. It sticks to the top on scroll
                (Elementor sticky); once scrolled, Elementor adds .elementor-sticky--effects
                and the bar gets a shadow and slightly tighter height.
  - .ktc-hcall  "24/7 Emergency Towing (587) 435-0770" call block (tap-to-call)
  The orange trust strip above it has its own styles inside the header template.
-->
<style>
/* ---------- orange trust strip (very top): slimmer band ---------- */
.ktc-trust__i { padding: 8px 26px !important; font-size: 13.5px !important; letter-spacing: .2px; }
.ktc-trust__i svg { width: 16px; height: 16px; }

/* ---------- black utility bar (.ktc-hb markup in the header's two HTML widgets) ---------- */
.ktc-hbar { background: #0E0E10 !important; border-bottom: 1px solid rgba(255,255,255,.08); min-height: 0 !important; }
.ktc-hb { display: flex; align-items: center; gap: 26px; padding: 9px 0; line-height: 1.4; white-space: nowrap; }
.ktc-hb--r { justify-content: flex-end; }
.ktc-hb__live, .ktc-hb__a { display: inline-flex; align-items: center; gap: 8px; font-size: 14px; font-weight: 500; }
.ktc-hb__a { color: rgba(255,255,255,.86) !important; text-decoration: none; transition: color .2s; }
.ktc-hb__a svg { color: #FFA300; flex: 0 0 auto; }
.ktc-hb__a:hover { color: #FFA300 !important; }
.ktc-hb__wa svg { color: #25D366; }
/* live "dispatch open" dot */
.ktc-hb__live { color: #fff; font-weight: 700; }
.ktc-hb__live i { position: relative; width: 9px; height: 9px; border-radius: 50%; background: #22C55E; flex: 0 0 auto; margin: 0 2px; }
.ktc-hb__live i:after { content: ""; position: absolute; inset: 0; border-radius: 50%; background: #22C55E; animation: ktc-live 1.8s ease-out infinite; }
@keyframes ktc-live { from { transform: scale(1); opacity: .7 } to { transform: scale(3); opacity: 0 } }

/* ---------- main bar ---------- */
.ktc-hmain { box-shadow: 0 1px 0 rgba(0,0,0,.06); transition: box-shadow .3s, padding .3s; z-index: 99; }
.ktc-hmain > .e-con-inner, .ktc-hmain { min-height: 96px; }
.ktc-hmain.elementor-sticky--effects { box-shadow: 0 10px 30px rgba(0,0,0,.12); }
.ktc-hmain.elementor-sticky--effects > .e-con-inner, .ktc-hmain.elementor-sticky--effects { min-height: 76px; }
.ktc-hmain .elementor-widget-image img { width: 110px !important; max-width: 100%; height: auto !important; max-height: none; transition: width .3s; }   /* original logo size */
.ktc-hmain.elementor-sticky--effects .elementor-widget-image img { width: 78px !important; }   /* slightly smaller once the bar sticks */

@media (min-width: 1025px) {
  /* menu: dark text, orange underline that grows on hover; current page keeps the underline */
  .ktc-hmain .elementskit-navbar-nav > li > a {
    position: relative; color: #151515 !important; font-weight: 600 !important; font-size: 16.5px !important;
    padding-left: 16px !important; padding-right: 16px !important;
  }
  .ktc-hmain .elementskit-navbar-nav > li > a:after {
    content: ""; position: absolute; left: 16px; right: 16px; bottom: 6px; height: 3px; border-radius: 3px;
    background: #FFA300; transform: scaleX(0); transform-origin: left; transition: transform .25s ease;
  }
  .ktc-hmain .elementskit-navbar-nav > li > a:hover:after,
  .ktc-hmain .elementskit-navbar-nav > li.current-menu-item > a:after,
  .ktc-hmain .elementskit-navbar-nav > li.active > a:after { transform: scaleX(1); }
  .ktc-hmain .elementskit-navbar-nav > li.current-menu-item > a,
  .ktc-hmain .elementskit-navbar-nav > li.active > a { color: #000 !important; }
}

/* ---------- call block ---------- */
.ktc-hcall {
  display: inline-flex; align-items: center; gap: 12px; text-decoration: none;
  background: #FFA300; color: #111 !important; border-radius: 14px; padding: 9px 20px 9px 9px;
  box-shadow: 0 10px 24px rgba(255,163,0,.35); transition: transform .2s, box-shadow .2s, background .2s;
}
.ktc-hcall:hover { transform: translateY(-2px); background: #FFB21F; box-shadow: 0 14px 30px rgba(255,163,0,.45); }
.ktc-hcall__ic {
  width: 44px; height: 44px; border-radius: 11px; background: #111; color: #FFA300;
  display: inline-flex; align-items: center; justify-content: center; flex: 0 0 auto;
}
.ktc-hcall__ic svg { animation: ktc-ring 3.2s ease-in-out infinite; transform-origin: 50% 50%; }
@keyframes ktc-ring { 0%, 76%, 100% { transform: rotate(0) } 80%, 88% { transform: rotate(-14deg) } 84%, 92% { transform: rotate(14deg) } }
.ktc-hcall__txt { display: flex; flex-direction: column; line-height: 1.1; }
.ktc-hcall__txt small { font-size: 11px; font-weight: 700; letter-spacing: .6px; text-transform: uppercase; opacity: .78; white-space: nowrap; }
.ktc-hcall__txt strong { font-size: 21px; font-weight: 800; letter-spacing: .2px; }
.ktc-hcall__short { display: none; font-weight: 800; font-size: 15px; }

@media (max-width: 1024px) {
  .ktc-hmain .elementor-widget-image img { width: 96px !important; }
  .ktc-hcall__txt small { font-size: 10.5px; }
  .ktc-hcall__txt strong { font-size: 18px; }
}
@media (max-width: 767px) {
  .ktc-hmain > .e-con-inner, .ktc-hmain { min-height: 74px; }
  .ktc-hmain .elementor-widget-image img { width: 88px !important; }
  .ktc-hmain.elementor-sticky--effects .elementor-widget-image img { width: 66px !important; }
  .ktc-hcall { padding: 6px 14px 6px 6px; gap: 8px; border-radius: 12px; }
  .ktc-hcall__ic { width: 36px; height: 36px; border-radius: 9px; }
  .ktc-hcall__txt { display: none; }
  .ktc-hcall__short { display: inline; }
  .ktc-hb { justify-content: center; gap: 18px; padding: 7px 0; }
  .ktc-hb__live, .ktc-hb__a { font-size: 13px; }
}
@media (prefers-reduced-motion: reduce) {
  .ktc-hcall__ic svg, .ktc-hb__live i:after { animation: none; }
}
</style>
"""
open("../header-design-snippet.html", "w").write(CSS)
print("header built; snippet written")
