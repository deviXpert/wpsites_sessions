"""Home page v2: content from the Google Doc "Towing Calgary: 24/7 Tow Truck & Roadside Assistance"
(https://docs.google.com/document/d/1XAxFJ_HkDBvIhYaRmdoHbyOfZnhd36h1mrxul6LQUgs), same design.

Reads live_v1.json (live page data before this change; backup: wp-backup/page-1729-pre-v2.json),
writes built_home_v2.json.
- Existing sections keep their layout; their text follows the doc.
- The dark "Why the right tow truck matters" section is replaced by a "Stranded right now?" checklist.
- New doc sections reuse the page's own pieces (flip cards, image + text rows, step cards, cards).
"""
import json, copy, random

random.seed("ktc-home-v2")
data = json.load(open("live_v1.json"))
idx = {}
def index(els):
    for e in els:
        idx[e["id"]] = e
        index(e.get("elements", []))
index(data)

def nid():
    while True:
        i = "%07x" % random.getrandbits(28)
        if i not in idx:
            idx[i] = None
            return i

def clone(el):
    c = copy.deepcopy(el)
    def re_id(e):
        e["id"] = nid()
        for k in e.get("elements", []): re_id(k)
    re_id(c)
    return c

S = lambda i: idx[i]["settings"]
LINK = lambda u: {"url": u, "is_external": "", "nofollow": "", "custom_attributes": ""}
TEL = LINK("tel:+15874350770")
WA = "https://api.whatsapp.com/send/?phone=15874350770&text=Hi+KTC+Towing%2C+I+need+help+with+my+vehicle."
SITE = "https://ktctowing.ca"
FONT = "Generel Sans"
IMG = lambda i, url: {"url": url, "id": i, "size": "", "alt": "", "source": "library"}
UP = SITE + "/wp-content/uploads/2026/12/"
IMG_PICKUP = IMG(5197, UP + "flatbed-tow-truck-pickup-calgary.jpg")
IMG_DUSK = IMG(5198, UP + "tow-truck-calgary-evening-dispatch.jpg")
IMG_MUSTANG = IMG(5199, UP + "classic-car-flatbed-towing-calgary.jpg")
IMG_SUV = IMG(5200, UP + "suv-loading-flatbed-tow-calgary.jpg")

# ---------- building blocks, styled like the existing page ----------
def eyebrow(text, align="center"):
    e = clone(idx["bc088c7"]); e["settings"].update(title=text, align=align); return e

def h2(text, align="center", color=None):
    e = clone(idx["c04edba"]); s = e["settings"]; s.update(title=text, align=align); s.pop("header_size", None)
    if align == "start":
        for k in ("_element_width", "_element_custom_width"): s.pop(k, None)
        s["_flex_align_self"] = "flex-start"
    if color:
        s["title_color"] = color; s.get("__globals__", {}).pop("title_color", None)
    return e

def para(html, align="center", width=760, cls=""):
    e = clone(idx["9bb2e12"]); s = e["settings"]
    s.update(editor=html, align=align, _css_classes=cls)
    if width:
        s["_element_custom_width"] = {"unit": "px", "size": width, "sizes": []}
        s["_element_custom_width_tablet"] = s["_element_custom_width_mobile"] = {"unit": "%", "size": 100, "sizes": []}
    else:
        for k in ("_element_width", "_element_custom_width", "_element_custom_width_tablet", "_flex_align_self"): s.pop(k, None)
    s["_margin"] = {"unit": "px", "top": "10", "right": "0", "bottom": "10", "left": "0", "isLinked": False}
    return e

def call_btn(text="Call Now: (587) 435-0770", width=None, align="center"):
    e = clone(idx["0f4641c"]); s = e["settings"]; s.update(text=text, link=dict(TEL))
    s["_flex_align_self"] = s["_flex_align_self_mobile"] = align
    if width:
        s["_element_custom_width"] = {"unit": "px", "size": width, "sizes": []}
        s["_element_custom_width_mobile"] = {"unit": "%", "size": 100, "sizes": []}
    return e

def html(code, cls=""):
    return {"id": nid(), "elType": "widget", "widgetType": "html", "elements": [], "settings": {"html": code, "_css_classes": cls}}

def card(icon, title, desc, tag="h3", cls="ktc-card"):
    e = clone(idx["15cca87"]); s = e["settings"]   # the existing white info card
    s.update(selected_icon={"value": icon, "library": "fa-solid"}, title_text=title, description_text=desc, title_size=tag, _css_classes=cls)
    s.pop("link", None)
    return e

def small_card(icon, title, desc, tag="h3"):
    e = clone(idx["201fa3e"]); s = e["settings"]   # the existing compact step card
    s.update(selected_icon={"value": icon, "library": "fa-solid"}, title_text=title, description_text=desc, title_size=tag)
    s.pop("link", None)
    return e

def grid(children, cols, cols_tab=2, cols_mob=1):
    g = clone(idx["f689281"]); g["elements"] = children; s = g["settings"]
    s["grid_columns_grid"] = {"unit": "fr", "size": cols, "sizes": []}
    s["grid_columns_grid_tablet"] = {"unit": "fr", "size": cols_tab, "sizes": []}
    s["grid_columns_grid_mobile"] = {"unit": "fr", "size": cols_mob, "sizes": []}
    return g

def col(children, width, cls=""):
    return {"id": nid(), "elType": "container", "isInner": True, "elements": children, "settings": {
        "content_width": "full", "flex_direction": "column", "css_classes": cls,
        "width": {"unit": "%", "size": width, "sizes": []}, "width_tablet": {"unit": "%", "size": 100, "sizes": []},
        "flex_gap": {"column": "12", "row": "12", "isLinked": True, "unit": "px", "size": 12}}}

def section(children, bg=None, row=False, cls=""):
    s = {"flex_direction": "row" if row else "column", "flex_direction_tablet": "column", "flex_wrap": "nowrap",
         "flex_align_items": "flex-start" if row else "center", "css_classes": cls,
         "boxed_width": {"unit": "px", "size": 1240, "sizes": []},
         "flex_gap": {"column": "60", "row": "30", "isLinked": False, "unit": "px", "size": 60} if row else
                     {"column": "10", "row": "10", "isLinked": True, "unit": "px", "size": 10}}
    if bg: s.update(background_background="classic", background_color=bg)
    return {"id": nid(), "elType": "container", "isInner": False, "elements": children, "settings": s}

def flip(src_id, title, desc, url, image=None, button="Explore Service"):
    """A service flip card (front: photo + title as h3; back: doc text + button)."""
    e = clone(idx[src_id]); s = e["settings"]
    s.update(title_text_a=title, title_text_b="", description_text_b=desc, button_text=button, link=LINK(url))
    if image: s["background_a_image"] = image
    return e

def flips(cards, n):
    f = clone(idx["d3f9148"]); f["elements"] = cards
    f["settings"]["css_classes"] = f"ktc-flips ktc-flips-{n}"
    return f

def steps_list(items, cls="ktc-check"):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

# =========================== HERO ===========================
S("0bcd199")["icon_list"] = [
    {"_id": nid(), "text": "Price confirmed before we dispatch", "selected_icon": {"value": "fas fa-file-invoice-dollar", "library": "fa-solid"}},
    {"_id": nid(), "text": "Estimated arrival time given when you call", "selected_icon": {"value": "far fa-clock", "library": "fa-regular"}},
    {"_id": nid(), "text": "Licensed and insured", "selected_icon": {"value": "icon icon-shield", "library": "ekiticons"}},
    {"_id": nid(), "text": "NE, NW, SE, SW and nearby towns", "selected_icon": {"value": "fas fa-map-marker-alt", "library": "fa-solid"}},
]
S("200bca8")["title"] = "Towing Calgary: <span>24/7 Tow Truck</span> &amp; Roadside Assistance"
S("07c219e")["editor"] = (
    "<p>Car won’t start, stuck in a snowbank or stopped on Deerfoot Trail? KTC Towing is a Calgary towing company at "
    "347 39 Ave SE. Our <a href=\"https://maps.app.goo.gl/gdAJXXraZ8V4wYP37\" target=\"_blank\" rel=\"noopener\">tow truck Calgary</a> "
    "dispatch takes calls 24 hours a day, every day of the year. Tell us where you are and what happened. We confirm the right truck, "
    "your estimated arrival time, and your price before we dispatch.</p>")
S("2d5e6cf")["description_text"] = "Tell us where you are and what happened. We confirm the truck, the price and an arrival estimate before we dispatch."

# Trust strip under the header (client request): the 4 points scroll in a thin orange band.
# They are removed from the hero so the text appears once. The second, looping copy is drawn
# from data attributes (CSS content), so it is not repeated page text.
idx["4842ec7"]["elements"] = [e for e in idx["4842ec7"]["elements"] if e["id"] != "0bcd199"]
TRUST = [
    ("Price confirmed before we dispatch", '<path d="M6 2h9l5 5v15H6z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M10 12h6M10 16h6M10 8h3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'),
    ("Estimated arrival time given when you call", '<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7v5l3 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'),
    ("Licensed and insured", '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M8.5 12l2.5 2.5 4.5-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'),
    ("NE, NW, SE, SW and nearby towns", '<path d="M12 22s7-6.2 7-12a7 7 0 10-14 0c0 5.8 7 12 7 12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="10" r="2.5" fill="currentColor"/>'),
]
svg = lambda p: f'<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">{p}</svg>'
real = "".join(f'<li class="ktc-trust__i">{svg(p)}<span>{t}</span></li>' for t, p in TRUST)
loop = "".join(f'<li class="ktc-trust__i" aria-hidden="true">{svg(p)}<span data-t="{t}"></span></li>' for t, p in TRUST)
trust = {"id": nid(), "elType": "container", "isInner": False, "elements": [html(
    '<div class="ktc-trust" role="region" aria-label="Why call KTC Towing"><ul class="ktc-trust__track">' + real + loop + loop + loop + "</ul></div>")],
    "settings": {"content_width": "full", "css_classes": "ktc-trust-w",
                 "padding": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True},
                 "margin": {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}}}

# Hero background: looping video of a real KTC job (heavy-duty wrecker towing a semi).
# 16 s, silent, 1280px, 3 MB. Desktop/tablet play it; phones get the poster image (saves data).
HV = json.load(open("hero_video.json"))
hero = data[0]["settings"]
hero.update(background_background="video", background_video_link=HV["video"][1], background_video_start=0,
            background_play_on_mobile="", background_play_once="", background_privacy_mode="",
            background_video_fallback={"url": HV["poster"][1], "id": HV["poster"][0], "size": "", "alt": "", "source": "library"},
            background_overlay_opacity={"unit": "px", "size": 0.72, "sizes": []})

# =========================== ABOUT ===========================
S("1876f8c")["header_size"] = "h2"
S("1876f8c")["title"] = "About <span>KTC</span> Towing"
idx["b63c743"]["elements"] = [e for e in idx["b63c743"]["elements"] if e["id"] != "f3bdde0"]
S("52d6867")["editor"] = (
    "<p>KTC Towing is a local Calgary towing and vehicle recovery company based at 347 39 Ave SE. We help drivers, businesses and "
    "property managers across the city with towing, roadside assistance, winch-outs and impound lot transport, 24 hours a day.</p>"
    "<p>Before we head your way, we ask where you are, what you drive and what happened. That helps us send the right help, whether it "
    "is a roadside fix, a flatbed or recovery gear. We aim to give you a clear price and arrival estimate first, and you choose where "
    "your vehicle goes.</p>"
    "<p>From underground parkade extractions to motorcycle, RV and heavy-duty towing, we handle jobs beyond standard breakdowns. Whether "
    "you are stuck on Deerfoot Trail or managing a property with an unauthorized vehicle, one call gets you to our dispatch.</p>")
for i, t in (("e73a646", "Price and arrival estimate first"), ("f59caf0", "Right help for the job"),
             ("433eb77", "You choose where it goes"), ("c64c121", "Parkade, RV and heavy-duty jobs")):
    S(i)["icon_list"][0]["text"] = t
S("e1f2f08")["image"] = IMG_PICKUP
S("d21c473")["css_classes"] = "ktc-sticky-img"   # photo column stays in view while the text scrolls (desktop, CSS below)

# Stats: all 5 kept at the client's request (incl. "25 min Average Arrival" and "25+ Years").

# =========================== STRANDED RIGHT NOW (replaces the dark fleet section) ===========================
stranded_steps = [
    ("Get out of the traffic lane if you can.", "Pull well onto the shoulder or into a parking lot."),
    ("Turn on your hazard lights.", "This matters even more at night and in blowing snow."),
    ("Decide whether to stay in the car.", "On a fast road, it is often safer to stay inside with your seatbelt on."),
    ("Call 911 if anyone is hurt", "or your vehicle is creating immediate danger."),
    ("Call us with your location.", "A cross street, exit number, landmark or map pin all work. On a highway, tell us which direction you were travelling."),
]
wa_btn = clone(idx["3af03d6"]); wa_btn["settings"].update(link=LINK(WA), text="WhatsApp Us",
                                   _element_width="initial", _element_custom_width={"unit": "px", "size": 190, "sizes": []},
                                   _element_custom_width_tablet={"unit": "px", "size": 190, "sizes": []},
                                   _element_custom_width_mobile={"unit": "px", "size": 190, "sizes": []})
stranded = section([
    col([
        eyebrow("Roadside Safety", "start"),
        h2("Stranded right now? <span>Do this first</span>", "start", color="#FFFFFF"),
        para("<p>Have your vehicle’s year, make and model ready, and tell us if it is all-wheel drive, lowered, electric or unable to roll.</p>",
             "start", None, "ktc-on-dark"),
        {"id": nid(), "elType": "container", "isInner": True, "elements": [call_btn(width=270, align="flex-start"), wa_btn],
         "settings": {"content_width": "full", "flex_direction": "row", "flex_wrap": "wrap",
                      "flex_gap": {"column": "12", "row": "12", "isLinked": True, "unit": "px", "size": 12}}},
    ], 40),
    col([html('<ol class="ktc-safe-steps">' + "".join(
        f'<li><span class="ktc-safe-steps__t">{t}</span> <span class="ktc-safe-steps__d">{d}</span></li>' for t, d in stranded_steps) + "</ol>")], 60),
], row=True, cls="ktc-safe")
stranded["settings"].update(background_background="classic", background_image=IMG_DUSK, background_position="center center",
                            background_size="cover", background_overlay_background="classic", background_overlay_color="#0B0B0C",
                            background_overlay_opacity={"unit": "px", "size": 0.88, "sizes": []}, flex_align_items="center")

# =========================== TOW OR ROADSIDE FIX ===========================
fix_rows = [
    ("Battery is dead", "Battery boost", "/battery-boost-jump-start/"),
    ("Flat tire and you have a good spare", "Tire change", "/flat-tire-change/"),
    ("Out of fuel", "Fuel delivery", "/fuel-delivery/"),
    ("Keys locked inside", "Lockout service", "/car-lockout-service-calgary/"),
    ("Stuck in snow, mud or a ditch", "Winch-out", "/winch-out-recovery/"),
    ("Engine or transmission failure", "Tow to a repair shop", "/emergency-towing/"),
    ("Collision damage", "Flatbed or accident recovery", "/accident-recovery/"),
    ("Boost did not work", "Tow for diagnosis", "/emergency-towing/"),
]
towfix = section([
    col([
        eyebrow("Tow or Roadside Fix", "start"),
        h2("Do you need a tow or a roadside fix?", "start"),
        para("<p>Not every problem needs a tow. If we can safely get you moving where you are, that usually saves you time and money.</p>", "start", None),
        para("<p><strong>Not sure which one fits?</strong> Describe the symptoms and our dispatcher will help you choose.</p>", "start", None),
        call_btn(width=270, align="flex-start"),
    ], 38, cls="ktc-sticky"),
    col([html('<table class="ktc-fix"><thead><tr><th scope="col">What happened</th><th scope="col">What usually helps</th></tr></thead><tbody>' +
              "".join(f'<tr><td>{p}</td><td><a href="{SITE}{u}">{f}</a></td></tr>' for p, f, u in fix_rows) + "</tbody></table>")], 62),
], row=True)

# =========================== SERVICES (flip cards) ===========================
wheel_lift_img = S("4e15aa7")["background_a_image"]   # red wheel-lift truck (was the Condo & Parkade card)
svc = idx["9e21e2a"]
S("c04edba")["title"] = "Towing Calgary: Our Services"
svc["elements"] = [idx["bc088c7"], idx["c04edba"], flips([
    flip("e63210a", "Emergency Towing",
         "For breakdowns and collisions, we move your vehicle to your mechanic, dealership, body shop, home, or another address you choose.",
         SITE + "/emergency-towing/", IMG_DUSK),
    flip("94b79ad", "Flatbed Towing",
         "Your vehicle rides fully on the deck with all four wheels off the road. It is generally the safer choice for AWD and 4x4 vehicles, "
         "electric cars, lowered or luxury vehicles and cars with wheel, steering or suspension damage. Your owner’s manual has the final word on how to tow your model.",
         SITE + "/flatbed-towing-calgary/", IMG_MUSTANG),
    flip("0e4455b", "Wheel-Lift Towing",
         "One end of the vehicle is lifted while the other rolls. It suits many short city tows and tight spots where a larger deck truck is harder to position.",
         SITE + "/flatbed-vs-wheel-lift-towing-calgary/", wheel_lift_img, "Flatbed vs Wheel-Lift"),
    flip("46a0b7f", "Underground Parkade Towing",
         "Low ceilings, narrow ramps and concrete pillars call for low-profile equipment. When you call, tell us the clearance height posted at the "
         "entrance, the parkade level and whether the wheels turn. Property managers and condo boards can also contact us about removing "
         "unauthorized vehicles with signed towing authorization.",
         SITE + "/underground-parkade-towing-calgary/"),
    flip("0e4455b", "Motorcycle Towing",
         "We carry bikes upright and secured with soft straps, whether the problem is a breakdown, a minor crash or a trip to the shop.",
         SITE + "/motorcycle-towing-calgary/"),
    flip("1603265", "Heavy-Duty, RV and Trailer Towing",
         "Work trucks, cube vans, buses, motorhomes, travel trailers and equipment need more capacity than a standard truck. Give us the approximate "
         "length, height and weight so we can confirm the right unit.",
         SITE + "/heavy-duty-towing/"),
    flip("4dfc56a", "Long-Distance Towing",
         "Moving a vehicle to another city or bringing one home from the highway? Long-distance tows are quoted as a flat rate. Send us both addresses for your price.",
         SITE + "/long-distance-towing/"),
], 4)]

# =========================== ROADSIDE ASSISTANCE ===========================
roadside = section([
    eyebrow("Roadside Assistance"),
    h2("Roadside assistance, day or night"),
    flips([
        flip("e1e1e81", "Battery Boost",
             "We boost your vehicle at home, at work or in a parking lot. If it dies again, have the battery and charging system tested.",
             SITE + "/battery-boost-jump-start/"),
        flip("f07f013", "Flat Tire Change",
             "We fit your spare. If there is no usable spare or the rim is damaged, we can tow you to a tire shop.",
             SITE + "/flat-tire-change/"),
        flip("d0c48c3", "Car Lockout",
             "We use entry tools designed to protect your door, lock and window. Be ready to show that the vehicle is yours.",
             SITE + "/car-lockout-service-calgary/"),
        flip("b05a8cf", "Fuel Delivery",
             "We bring enough to reach a gas station. Tell us whether you need regular, premium or diesel.",
             SITE + "/fuel-delivery/"),
        flip("81f8d80", "Winch-Out",
             "Spinning your wheels often digs you in deeper. Stop, stay clear of traffic and let us pull the vehicle out.",
             SITE + "/winch-out-recovery/"),
    ], 5),
], bg="#FFFFFF")

# =========================== PRICING ===========================
S("045abbc")["title"] = "How much does a tow cost in Calgary?"
S("b9d443b")["editor"] = "<p>We quote your price before the truck is dispatched. Your total depends on:</p>"
price_grid = idx["984e377"]
src = idx["c95b140"]
def price_card(icon, title, desc):
    e = clone(src); e["settings"].update(selected_icon={"value": icon, "library": "fa-solid"}, title_text=title, description_text=desc); return e
price_grid["elements"] = [
    price_card("fas fa-route", "Distance", "Where we pick you up and where you are going"),
    price_card("fas fa-car", "Vehicle", "Its size, weight and drivetrain"),
    price_card("fas fa-truck-pickup", "Equipment", "Flatbed, winch or heavy-duty truck"),
    price_card("fas fa-warehouse", "Access", "Underground parkades, ditches, or locked wheels"),
    price_card("fas fa-cloud-moon", "Timing and conditions", "Night calls and storms can affect the price"),
]
price_grid["settings"]["grid_columns_grid"] = {"unit": "fr", "size": 5, "sizes": []}
S("3e62e74")["editor"] = (
    "<p><strong>Before you agree to any tow, from us or anyone else, ask these four questions:</strong></p>"
    "<ol class=\"ktc-qs\"><li>What is the total price for this job?</li><li>What could add to that price?</li>"
    "<li>Where exactly is my vehicle going?</li><li>Will storage fees apply, and when do they start?</li></ol>")
S("3e62e74")["_element_custom_width"] = {"unit": "px", "size": 900, "sizes": []}
S("2e13480")["title"] = "Pricing"

# =========================== ARRIVAL TIME (image + text row) ===========================
S("431309a")["title"] = "Tow Truck Calgary Arrival Time: <span>How Long Will It Take?</span>"
S("ac0963f")["editor"] = (
    "<p>Arrival time depends on your location, road conditions and which truck is free. Your wait can be longer during rush hour, snowstorms "
    "and deep cold, when many drivers need help at once.</p><p>We give you an estimate on the phone so you can decide where to wait. If your "
    "situation changes, for example your location becomes unsafe, call us again right away.</p>")
S("e3177aa")["text"] = "Call for an Arrival Estimate: (587) 435-0770"
idx["6b09d59"]["elements"].insert(0, eyebrow("Arrival Times", "start"))
S("6b09d59")["css_classes"] = "ktc-sticky-img"   # the photo is taller here, so the text column sticks beside it (desktop)

# =========================== COLLISION (image + text row, image right) ===========================
collision = clone(idx["de236ac"])
c_img_col, c_txt_col = collision["elements"]
c_img_col["elements"][0]["settings"]["image"] = IMG_SUV
c_img_col["settings"]["css_classes"] = "ktc-sticky-img"   # photo sticks beside the longer text (desktop)
c_txt_col["elements"] = [
    eyebrow("After a Collision", "start"),
    h2("Had a collision? <span>You choose who tows you</span>", "start"),
    para("<p>In Alberta, you have the right to choose your towing company after a collision. Tow operators are not allowed within 200 metres of a "
         "collision scene to offer their services unless they were asked to attend by the driver, police or other emergency personnel.</p>"
         "<p><strong>If a truck you did not call shows up:</strong></p>" +
         steps_list(["You do not have to accept the tow.", "Do not sign anything you have not read.",
                     "Check that the company name on the truck matches the paperwork.",
                     "Follow any instructions from police or firefighters about moving the vehicle."]) +
         "<p>Once everyone is safe, take photos, exchange details and contact your insurer. We can then take your vehicle to the body shop or "
         f"storage location you or your insurer choose. See <a href=\"{SITE}/accident-recovery/\">accident recovery</a>.</p>", "start", None, "ktc-check"),
    call_btn(width=260, align="flex-start"),
]

# =========================== IMPOUND LOT (step cards) ===========================
impound = section([
    eyebrow("Impound Lot Recovery"),
    h2("Getting your car out of an impound lot"),
    para("<p>Acting quickly helps, because daily storage fees add up.</p>"),
    grid([
        small_card("fas fa-phone-alt", "1. Call the lot", "Call the lot holding your vehicle and confirm its hours, fees and release requirements."),
        small_card("fas fa-id-card", "2. Gather your documents", "Gather photo ID, proof of ownership or registration, and valid insurance."),
        small_card("fas fa-file-signature", "3. Check for a release", "Ask whether a police or agency release is needed first."),
        small_card("fas fa-receipt", "4. Pay the lot’s fees", "Pay the lot’s fees."),
        small_card("fas fa-truck-pickup", "5. Book transport", "Book transport if the vehicle cannot be driven or legally put on the road."),
    ], 5),
    para("<p>Our transport charge is separate from impound and storage fees, which you pay to the lot. "
         f"See <a href=\"{SITE}/impound-lot-recovery-calgary/\">impound lot recovery</a>.</p>"),
], bg="#F8F8F8")

# =========================== WINTER ===========================
S("d49a92f")["title"] = "Calgary winter breakdowns"
S("b0d37ff")["editor"] = (
    "<p>Cold snaps drain batteries, and packed snow sends vehicles sliding off roads and getting stuck in lots. A few habits can prevent a call:</p>" +
    steps_list(["Plug in your block heater at -15°C or colder.", "Test an older battery before winter.",
                "Keep your fuel tank at least half full.", "Carry a blanket, warm gloves, a flashlight, a shovel and a phone charger."]) +
    "<p>If you are waiting in a running vehicle, make sure the exhaust pipe is clear of snow. Check "
    "<a href=\"https://511.alberta.ca/\" target=\"_blank\" rel=\"noopener\">511 Alberta</a> for highway conditions before longer drives.</p>")
S("b0d37ff")["_css_classes"] = "ktc-check"
S("46349c8")["css_classes"] = "ktc-sticky-img"   # winter photo sticks beside the text (desktop)
winter_tips = section([grid([
    card("fas fa-car-battery", "When your car won’t start in the cold",
         "A clicking sound, slow cranking, or dim dash lights often point to a weak battery. Turn off the headlights, heater fan, and other accessories, "
         "and avoid cranking again and again. A boost may get you going. If the car stalls again or will not take a charge, it may need a new battery "
         "or a repair, and we can tow it to your shop."),
    card("fas fa-snowflake", "When you are stuck in snow or ice",
         "Clear snow from around the tires and exhaust, keep the wheels straight and try gently. Flooring the gas usually polishes the ice and digs the "
         "tires in deeper. If the vehicle does not move, or it is sitting on its underside, stop and call for a winch-out. Stay well clear of traffic while you wait.<br><br>"
         f"Learn <a href=\"{SITE}/stuck-on-ice-winch-out-recovery-calgary/\">how winch-out recovery works when you are stuck on ice</a>, or see a real job where we "
         f"<a href=\"{SITE}/audi-q5-stuck-on-ice-winch-out-calgary/\">winched an Audi Q5 off the ice in Calgary</a>."),
    card("fas fa-key", "When a door or lock is frozen",
         "Do not yank the handle or pour hot water on the door or glass. Force can tear the seals or break the handle, and a sudden temperature change "
         "can crack a window. Try the other doors first, then use a lock de-icer. If you still cannot get in, call us for help."),
    card("fas fa-mitten", "Staying warm while you wait",
         "Put on your hat and gloves before you start to feel cold. Run the engine only for short spells, with the exhaust clear and a window slightly "
         "open. Keep your phone charged, and call us again if you have to leave your vehicle."),
], 2, 2)])

# =========================== WHERE WE TOW ===========================
S("cc7e129")["title"] = "Service Area"
for bp in ("", "_tablet", "_mobile"):   # card height follows its content (was a fixed 500px / 350px minimum)
    S("1573c35")["min_height" + bp] = {"unit": "px", "size": "", "sizes": []}
S("8fcc16d")["title_text"] = "Where we tow"
S("8fcc16d")["description_text"] = "Our towing Calgary service covers all four quadrants, 24 hours a day."
S("da66e82")["description_text"] = "Saddle Ridge, Martindale, Falconridge, Skyview, Marlborough and the airport area"
S("4c41ebe")["description_text"] = "Tuscany, Brentwood, Varsity, Bowness and Kensington"
S("65fe968")["description_text"] = "Forest Lawn, Inglewood, McKenzie Towne, Douglasdale and Seton"
S("7882c1e")["description_text"] = "Beltline, Mount Royal and Signal Hill"
S("260fdcb")["title_text"] = "Main Roads and Nearby Towns"
S("260fdcb")["description_text"] = ("We cover Deerfoot Trail, Stoney Trail, Crowchild Trail, Glenmore Trail, Macleod Trail, 16 Avenue and Highway 1. "
                                    "We also travel to Airdrie, Chestermere, Cochrane, Okotoks and High River.")

# =========================== WHAT HAPPENS WHEN YOU CALL (step cards) ===========================
S("f5c4500")["title"] = "What happens when you call KTC"
step_src = idx["201fa3e"]
def step(icon, title, desc):
    e = clone(step_src); e["settings"].update(selected_icon={"value": icon, "library": "fa-solid"}, title_text=title, description_text=desc); return e
idx["f689281"]["elements"] = [
    step("fas fa-phone-alt", "1. Tell us", "You tell us your location, vehicle and problem."),
    step("fas fa-clipboard-check", "2. We recommend", "We recommend a roadside fix or the right type of tow."),
    step("fas fa-file-invoice-dollar", "3. Price and arrival", "You get the price and estimated arrival time."),
    step("fas fa-check-circle", "4. You approve", "You approve, and we send the truck."),
    step("fas fa-truck-pickup", "5. Job done", "We finish the job on the spot or deliver your vehicle where you asked."),
]
S("f689281")["grid_columns_grid"] = {"unit": "fr", "size": 5, "sizes": []}

# =========================== FAQ ===========================
S("9cb21cb")["title"] = "Frequently asked questions"
S("bd35d93")["editor"] = "<p>Quick answers to what Calgary drivers ask us most. Still not sure? Our dispatcher picks up 24/7.</p>"
# FAQ dispatch card keeps "Average arrival about 20 minutes." (client's request)
faqs = [
    ("Are you really open 24/7?", "Yes. Our dispatch takes calls day and night, including weekends and holidays."),
    ("Can you tow an all-wheel-drive or electric vehicle?", "Yes. We normally recommend a flatbed for these. Tell us the model when you call."),
    ("Can I ride in the tow truck?", "Ask when you book. It depends on the truck and the number of passengers, so plan another ride for a larger group."),
    ("Can you tow my car if I don’t have the keys?", "Sometimes. It depends on the vehicle and whether the wheels and steering are locked. You will need to show that you own it or have permission to move it."),
    ("Do I need to be with my vehicle?", "Usually it is best. If you cannot be there, tell us in advance so we can arrange authorization, key handoff and drop-off details."),
]
acc = idx["ed0808e"]
acc["elements"] = acc["elements"][:len(faqs)]
acc["settings"]["items"] = acc["settings"]["items"][:len(faqs)]
for (q, a), item, cont in zip(faqs, acc["settings"]["items"], acc["elements"]):
    item["item_title"] = q
    cont["settings"]["_title"] = q
    ed = cont["elements"][0]
    while ed.get("widgetType") != "text-editor":   # one item had an extra inner container
        ed = ed["elements"][0]
    cont["elements"] = [ed]
    ed["settings"]["editor"] = f"<p>{a}</p>"

# =========================== CLOSING CTA ===========================
final = section([html(
    '<div class="ktc-final"><h2 class="ktc-final__t">Call a Tow Truck Calgary Drivers Can Reach 24/7</h2>'
    '<p class="ktc-final__d">One call gets you a clear answer: what we can do, what it costs and when to expect us.</p>'
    '<div class="ktc-final__btns"><a class="ktc-final__call" href="tel:+15874350770">Call KTC Towing: (587) 435-0770</a>'
    f'<a class="ktc-final__wa" href="{WA}">Message us on WhatsApp</a></div>'
    '<p class="ktc-final__addr">347 39 Ave SE, Calgary, AB T2G 1X5 · <a href="mailto:info@ktctowing.ca">info@ktctowing.ca</a></p></div>',
    "ktc-final-w")])

# =========================== VIDEOS: "Watch KTC Towing at Work" (2 client clips, Dec 2026) ===========================
RV = json.load(open("reel_videos.json"))
REELS = [
    ("a", "Evening roadside call beside a Calgary highway",
     "A KTC tow truck working a roadside call on the shoulder of a busy Calgary highway at dusk.", "PT53S"),
    ("b", "Flatbed hauling a secured load in winter",
     "A KTC flatbed carrying a strapped-down load through a snowy Calgary industrial yard.", "PT52S"),
]
reel_cards = "".join(
    f'<figure class="ktc-reel"><video controls playsinline preload="none" poster="{RV[k + "_poster"][1]}" '
    f'aria-label="{t}"><source src="{RV[k + "_video"][1]}" type="video/mp4"></video>'
    f'<figcaption><strong>{t}</strong><span>{d}</span></figcaption></figure>' for k, t, d, _ in REELS)
reel_schema = json.dumps([{"@context": "https://schema.org", "@type": "VideoObject", "name": t, "description": d,
    "thumbnailUrl": RV[k + "_poster"][1], "contentUrl": RV[k + "_video"][1], "uploadDate": RV[k + "_video"][2],   # e.g. 2026-12-29T09:25:31+00:00 (date + time + time zone)
    "duration": dur,
    "publisher": {"@type": "Organization", "name": "KTC Towing", "url": SITE + "/"}} for k, t, d, dur in REELS])
videos = section([
    col([
        eyebrow("On the Job", "start"),
        h2("Watch KTC Towing <span>at work</span>", "start"),
        para("<p>Real calls from our Calgary drivers: roadside work beside a busy highway at dusk, and a flatbed haul through a snowy yard. "
             "Tap a video to play it with sound.</p>", "start", None),
        call_btn(width=270, align="flex-start"),
    ], 40, cls="ktc-sticky-img"),
    col([html('<div class="ktc-reels">' + reel_cards + '</div><script type="application/ld+json">' + reel_schema + '</script>')], 60),
], row=True)

# =========================== PAGE CSS (appended to the page's existing CSS widget) ===========================
V2_CSS = """
/* ===== v2 (Dec 2026): sections added for the new home page content ===== */
/* "Watch KTC Towing at work": two vertical client videos */
.ktc-reels{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.ktc-reel{margin:0;background:#111;border-radius:18px;overflow:hidden;box-shadow:0 18px 40px rgba(0,0,0,.18)}
.ktc-reel video{display:block;width:100%;aspect-ratio:9/16;object-fit:cover;background:#000}
.ktc-reel figcaption{padding:14px 16px 16px;display:flex;flex-direction:column;gap:4px}
.ktc-reel figcaption strong{color:#fff;font-size:16px;line-height:1.3}
.ktc-reel figcaption span{color:rgba(255,255,255,.7);font-size:13.5px;line-height:1.5}
@media (max-width:767px){.ktc-reels{gap:12px}.ktc-reel figcaption{padding:10px 12px 12px}
  .ktc-reel figcaption strong{font-size:14px}.ktc-reel figcaption span{display:none}}
/* trust strip under the header: 4 points scrolling right to left, pauses on hover */
.ktc-trust-w{z-index:2}
.ktc-trust{background:#FFA300;overflow:hidden;white-space:nowrap}
.ktc-trust__track{display:inline-flex;margin:0;padding:0;list-style:none;animation:ktc-trust 38s linear infinite}
.ktc-trust:hover .ktc-trust__track{animation-play-state:paused}
.ktc-trust__i{display:inline-flex;align-items:center;gap:8px;padding:11px 28px;color:#111;font-weight:700;font-size:15px;line-height:1.2}
.ktc-trust__i:after{content:"";width:6px;height:6px;border-radius:50%;background:#111;margin-left:48px;opacity:.55}
.ktc-trust__i span[data-t]:before{content:attr(data-t)}
.ktc-trust__i svg{flex:0 0 auto}
@keyframes ktc-trust{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@media (max-width:767px){.ktc-trust__i{font-size:13.5px;padding:10px 18px}.ktc-trust__i:after{margin-left:36px}.ktc-trust__track{animation-duration:30s}}
@media (prefers-reduced-motion:reduce){.ktc-trust__track{animation:none;flex-wrap:wrap;justify-content:center;display:flex}
  .ktc-trust__i[aria-hidden]{display:none}.ktc-trust{white-space:normal}}
/* 5 roadside cards in one row on desktop */
.ktc-flips-5 .elementor-widget-flip-box{flex-basis:calc(20% - 16px)!important}
/* the step / factor rows hold 5 cards */
@media (max-width:1024px){.ktc-flips-5 .elementor-widget-flip-box{flex-basis:calc(50% - 14px)!important}}
/* "Stranded right now?" dark checklist */
.ktc-safe .elementor-heading-title span{color:#FFA300}
.ktc-on-dark p{color:rgba(255,255,255,.8)!important}
.ktc-safe-steps{list-style:none;margin:0;padding:0;counter-reset:s;display:flex;flex-direction:column;gap:12px}
.ktc-safe-steps li{counter-increment:s;position:relative;padding:18px 20px 18px 74px;border-radius:14px;
  background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.1);color:rgba(255,255,255,.78);font-size:15px;line-height:1.55}
.ktc-safe-steps li:before{content:counter(s);position:absolute;left:20px;top:16px;width:38px;height:38px;border-radius:50%;
  background:#FFA300;color:#000;font-weight:800;display:flex;align-items:center;justify-content:center}
.ktc-safe-steps li:nth-child(4){border-color:rgba(229,52,44,.55);background:rgba(229,52,44,.1)}
.ktc-safe-steps li:nth-child(4):before{background:#E5342C;color:#fff}
.ktc-safe-steps__t{color:#fff;font-weight:700}
/* hero: the "tow truck Calgary" map link was dark on the dark photo */
.elementor-element-07c219e a{color:#FFA300!important;text-decoration:underline;text-underline-offset:3px}
/* "Tow or roadside fix" table */
.ktc-fix{width:100%;border-collapse:separate;border-spacing:0 10px;margin:0;border:0!important}
.ktc-fix th{text-align:left;font-size:12px;letter-spacing:1px;text-transform:uppercase;color:#7A7A7A;padding:0 20px;border:0;background:none}
.ktc-fix td{background:#fff;padding:16px 20px;border:1px solid rgba(0,0,0,.08);border-left:0;border-right:0;font-size:15.5px;color:#1a1a1a;vertical-align:middle}
.ktc-fix td:first-child{border-left:1px solid rgba(0,0,0,.08);border-radius:14px 0 0 14px;font-weight:600}
.ktc-fix td:last-child{border-right:1px solid rgba(0,0,0,.08);border-radius:0 14px 14px 0;width:46%}
.ktc-fix td a{display:inline-flex;align-items:center;gap:8px;background:#FFF4DD;color:#8A5600!important;font-weight:700;font-size:14px;
  border-radius:50px;padding:7px 14px;text-decoration:none;transition:background .2s}
.ktc-fix td a:after{content:"→"}
.ktc-fix tr:hover td a{background:#FFA300;color:#000!important}
.ktc-sticky{position:sticky;top:110px;align-self:flex-start!important}
/* About: photo column sticks beside the longer text (desktop only; columns stack below 1025px) */
@media (min-width:1025px){.ktc-sticky-img{position:sticky!important;top:120px;align-self:flex-start!important;--align-self:flex-start}}
/* checklists inside text */
.ktc-check ul{list-style:none;padding:0;margin:0 0 14px}
.ktc-check ul li{position:relative;padding:6px 0 6px 30px;line-height:1.55}
.ktc-check ul li:before{content:"\\2713";position:absolute;left:0;top:7px;width:20px;height:20px;border-radius:50%;background:#FFA300;
  color:#000;font-size:12px;font-weight:800;display:flex;align-items:center;justify-content:center}
/* "ask these four questions" */
.ktc-qs{list-style:none;counter-reset:q;padding:0;margin:14px 0 0;display:grid;grid-template-columns:1fr 1fr;gap:12px;text-align:left}
.ktc-qs li{counter-increment:q;background:#fff;border:1px solid rgba(0,0,0,.08);border-radius:14px;padding:14px 16px 14px 56px;position:relative;color:#1a1a1a;font-weight:600}
.ktc-qs li:before{content:counter(q);position:absolute;left:16px;top:12px;width:28px;height:28px;border-radius:8px;background:#FFF4DD;color:#C77E00;
  font-weight:800;display:flex;align-items:center;justify-content:center}
/* closing CTA */
.ktc-final-w{width:100%}
.ktc-final{background:#111;border-radius:24px;padding:56px 40px;text-align:center;position:relative;overflow:hidden}
.ktc-final:before{content:"";position:absolute;left:50%;top:-180px;width:520px;height:360px;margin-left:-260px;border-radius:50%;
  background:radial-gradient(circle,rgba(255,163,0,.35),rgba(255,163,0,0) 70%)}
.ktc-final>*{position:relative}
.ktc-final h2.ktc-final__t{color:#fff;font-size:clamp(26px,3vw,40px);line-height:1.15;text-transform:uppercase;margin:0 auto 14px;max-width:760px}
.ktc-final p.ktc-final__d{color:rgba(255,255,255,.78);font-size:17px;margin:0 auto 26px;max-width:620px}
.ktc-final__btns{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.ktc-final__btns a{border-radius:12px;padding:16px 24px;font-weight:700;font-size:16px;text-decoration:none}
.ktc-final a.ktc-final__call{background:#FFA300;color:#000!important}
.ktc-final a.ktc-final__wa{background:#25D366;color:#fff!important}
.ktc-final p.ktc-final__addr{color:rgba(255,255,255,.6);font-size:14px;margin:22px 0 0}
.ktc-final p.ktc-final__addr a{color:rgba(255,255,255,.85)!important}
@media (max-width:1024px){.ktc-sticky{position:static}}
@media (max-width:767px){
  .ktc-safe-steps li{padding:16px 16px 16px 64px;font-size:14.5px}
  .ktc-safe-steps li:before{left:14px;width:34px;height:34px}
  .ktc-fix thead{display:none}
  .ktc-fix,.ktc-fix tbody,.ktc-fix tr,.ktc-fix td{display:block;width:100%!important}
  .ktc-fix tr{background:#fff;border:1px solid rgba(0,0,0,.08);border-radius:14px;padding:14px 16px;margin-bottom:10px}
  .ktc-fix td{border:0!important;border-radius:0!important;padding:0;background:none}
  .ktc-fix td:last-child{margin-top:8px}
  .ktc-qs{grid-template-columns:1fr}
  .ktc-final{padding:40px 22px}
  .ktc-final__btns a{width:100%}
}
"""
S("7120fa2")["html"] = S("7120fa2")["html"].replace("</style>", V2_CSS + "</style>")

# =========================== ORDER ===========================
top = {e["id"]: e for e in data}
order = ["678e4f8", "447526f", "c0c4479", "863aceb", stranded, towfix, "9e21e2a", roadside, "69b0dd2",
         "b3aae16", "0ab9485", collision, impound, "de236ac", winter_tips, "b7d5300", "e700e38", "93f3140", "f9c0150",
         "a237377", "0ac5450", "5d18d64", videos, "cc482fb", "c6b2cd9", "8427113", final, "b02de70"]
new = [top[x] if isinstance(x, str) else x for x in order]
dropped = set(top) - {e["id"] for e in new}
print("removed sections:", sorted(dropped))   # only the fleet section 116cc96
# "Towing Calgary by situation" (kept) sits after the grey pricing section: give it a white band
S("b3aae16")["background_color"] = "#FFFFFF"

# ---- same vertical rhythm as before ----
BG = {"9e21e2a", stranded["id"], roadside["id"], "69b0dd2", "b3aae16", impound["id"], "a237377"}
KEEP = {"678e4f8", "447526f", "b7d5300", "e700e38", "93f3140"}
PAD = {"": 50, "_tablet": 40, "_mobile": 32}
PAD_BG = {"": 90, "_tablet": 64, "_mobile": 52}
ZERO = {"unit": "px", "top": "0", "right": "0", "bottom": "0", "left": "0", "isLinked": True}
for e in new:
    if e["id"] in KEEP:
        continue
    st = e["settings"]
    for bp, v in (PAD_BG if e["id"] in BG else PAD).items():
        st["margin" + bp] = dict(ZERO)
        old = st.get("padding" + bp) or st.get("padding") or {}
        lr = old.get("left") or "20"
        st["padding" + bp] = {"unit": "px", "top": str(v), "right": old.get("right") or lr, "bottom": str(v), "left": lr, "isLinked": False}
S("69b0dd2")["background_color"] = "#F8F8F8"
for e in (collision,):
    e["settings"]["margin"] = dict(ZERO)
# ---- one content width for the whole page (client: "all sections 1440px", like header and footer) ----
from widths import unify
unify(new, skip={"447526f", "b7d5300", "5d18d64"})   # marquees + photo gallery stay edge to edge
for bp in ("", "_tablet", "_mobile"):   # gallery: full width, no side padding (client: "full width as it was")
    p = S("5d18d64").get("padding" + bp)
    if p: p.update(left="0", right="0", isLinked=False)
S("5d18d64")["content_width"] = "full"   # trust strip + the two scrolling marquees stay edge to edge
# ---- real KTC photos instead of stock / AI images (client request, see real_images.py) ----
import wp as _wp, real_images
print("real-photo swaps on home:", real_images.apply(new, real_images.load_urls(_wp)))
json.dump(trust, open("built_trust_strip.json", "w"))   # used by build_header_strip.py
json.dump(new, open("built_home_v2.json", "w"))
print("sections", len(new))
