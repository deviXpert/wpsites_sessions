"""Build Elementor JSON for the Wassi Towing header, footer, call band and Home page.

Run:  python3 build.py   -> writes out/*.json (Elementor template export format)
Values come straight from design/html/home.html (+ the stranded-mode state).
"""
import os, re
from lib import *

OUT = os.path.join(HERE, 'out')
os.makedirs(OUT, exist_ok=True)
HANDOFF = os.path.join(HERE, '..', 'handoff', 'Wassi_Towing_Website_Handoff')

def pill(*children, bg, pad=(8, 14), gap_=8, radius=999, **s):
    s.setdefault('_flex_align_self', 'flex-start')
    s.setdefault('flex_wrap_mobile', 'nowrap')
    return con(*children, dir='row', flex_align_items='center', flex_gap=gap(gap_),
               padding=box(pad[0], pad[1]), border_radius=box(radius), width=px('auto'),
               width_mobile=px('auto'), background_background='classic', background_color=bg, **s)

def span(label, color, size, weight=400, family=INTER, lh='normal', **s):
    d = typo(family, weight, size, lh); d.update(s)
    return heading(label, 'span', color, **d)

# =============================================================================
# HEADER (Theme Builder > Header)
# =============================================================================
def mega_menu():
    """Elementor Pro Menu (mega-menu): Home, Services (mega panel), About, FAQs.
    Desktop: hover opens the Services panel. Tablet/mobile (<1025px): hamburger with stacked content."""
    from services_data import SERVICES, ORDER
    def svc_link(k):
        s = SERVICES[k]
        return con(
            con(icon(s['icon'], ORANGE, 22, 2), width=px(44), width_mobile=px(40), min_height=px(44), min_height_mobile=px(40),
                border_radius=box(12), background_background='classic', background_color=NAVY,
                flex_justify_content='center', flex_align_items='center', _flex_size='none'),
            con(span(s['name'], NAVY, 15, 700, MONT, 1.25), span(s['card'], MUTED, 13, 400, lh=1.4, hide_mobile='hidden-mobile'),
                flex_gap=gap(3), width=px('auto'), width_mobile=px('auto'), _flex_size='custom', _flex_grow=1, _flex_shrink=1),
            dir='row', flex_align_items='center', flex_gap=gap(12), flex_wrap_mobile='nowrap', padding=box(10),
            padding_mobile=box(8, 6), border_radius=box(14), html_tag='a',
            link={'url': s['url'], 'is_external': '', 'nofollow': ''},
            background_hover_background='classic', background_hover_color=ORANGE_TINT, css_classes='wt-mm-link')
    grid = con(*[svc_link(k) for k in ORDER], container_type='grid',
               grid_columns_grid={'unit': 'custom', 'size': 'repeat(3, minmax(0, 1fr))', 'sizes': []},
               grid_columns_grid_tablet={'unit': 'custom', 'size': 'repeat(2, minmax(0, 1fr))', 'sizes': []},
               grid_columns_grid_mobile={'unit': 'fr', 'size': 1, 'sizes': []},
               grid_rows_grid={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_tablet={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_mobile={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_gaps=gap(6, 10))
    left = con(span('OUR SERVICES', ORANGE_TXT, 12, 800, MONT, typography_letter_spacing=px(0.14, 'em'),
                    _padding=box(0, 10)), grid,
               flex_gap=gap(10), width=px(760), _flex_size='custom', _flex_grow=1, _flex_shrink=1)
    cta = con(span('Stuck right now?', WHITE, 22, 900, MONT, 1.15, typography_font_style='italic'),
              span('A real person answers and stays with you until help arrives.', ON_DARK, 14, 400, lh=1.5),
              button('Call [PHONE]', PHONE_HREF, bg=ORANGE, color=NAVY, weight=800, size=15, height=48, padx=20,
                     icon_name='phone', icon_sw=2.4, icon_px=20),
              button('All services', '/services/', color=WHITE, weight=700, size=14, height=44, padx=18,
                     border_w=1.5, border_c='rgba(255,255,255,0.35)', icon_name='arrow', icon_sw=2.4, icon_px=18,
                     icon_end=True),
              flex_gap=gap(12), padding=box(26), padding_mobile=box(20), border_radius=box(18),
              background_background='classic', background_color=NAVY, width=px(280), _flex_size='custom',
              _flex_grow=0, _flex_shrink=0, width_mobile=px('100%'), flex_justify_content='center')
    panel = con(left, cta, dir='row', flex_wrap='wrap', flex_gap=gap(24), flex_gap_mobile=gap(14),
                padding=box(24), padding_mobile=box(12, 0, 16, 0),
                width=px('min(1392px, calc(100vw - 48px))'), width_tablet=px('100%'), width_mobile=px('100%'),
                background_background='classic', background_color=WHITE, border_radius=box(20),
                border_radius_tablet=box(14),
                **shadow(0, 30, 60, -24, 'rgba(11,20,36,0.45)'), css_classes='wt-mm-panel')
    items = [('Home', '/', False), ('Services', '/services/', True), ('About', '/about/', False), ('FAQs', '/faqs/', False)]
    rep = [{'_id': uid(), 'item_title': t, 'item_link': {'url': u, 'is_external': '', 'nofollow': '', 'custom_attributes': ''},
            'item_dropdown_content': 'yes' if dd else 'no', 'item_icon': {'value': '', 'library': ''},
            'item_icon_active': {'value': '', 'library': ''}, 'element_id': ''} for t, u, dd in items]
    kids = [panel if dd else con() for _, _, dd in items]
    w = widget('mega-menu', menu_name='Main', menu_items=rep, item_layout='horizontal', item_position_horizontal='center',
               content_width='full_width', open_on='hover', open_animation='fadeIn', breakpoint_selector='tablet',
               menu_item_icon=icon_value('chevron', 2.4), menu_item_icon_active=icon_value('chevron-up', 2.4),
               menu_toggle_icon_normal={'value': '', 'library': ''}, menu_toggle_icon_active={'value': '', 'library': ''},
               toggle_align='flex-end',
               **typo(INTER, 500, 15, 'normal', prefix='menu_item_title_typography'),
               menu_item_title_text_color_normal=ON_DARK, menu_item_title_text_color_hover=WHITE,
               menu_item_title_text_color_active=WHITE,
               menu_item_title_space_between=px(28), menu_item_title_space_between_tablet=px(0),
               menu_item_title_padding=box(8, 2), menu_item_title_padding_tablet=box(16, 20),
               menu_item_title_distance_from_content=px(18), menu_item_title_distance_from_content_tablet=px(0),
               style_dropdown_indicator_size=px(14), style_dropdown_indicator_space=px(6),
               menu_dropdown_indicator_color_normal=ON_DARK, menu_dropdown_indicator_color_hover=WHITE,
               menu_dropdown_indicator_color_active=ORANGE,
               style_menu_toggle_icon_size=px(26), menu_toggle_icon_color_normal=WHITE, menu_toggle_icon_color_hover=WHITE,
               menu_toggle_icon_color_active=WHITE,
               menu_toggle_icon_background_color_normal_background='classic',
               menu_toggle_icon_background_color_normal_color='rgba(255,255,255,0.08)',
               menu_toggle_icon_background_color_active_background='classic',
               menu_toggle_icon_background_color_active_color=NAVY2,
               menu_toggle_icon_border_radius=box(12), menu_toggle_icon__padding=box(10),
               menu_toggle_icon_distance_from_dropdown=px(12),
               content_padding=box(0),
               dropdown_menu_item_text_color_normal=WHITE, dropdown_menu_item_text_color_active=ORANGE,
               dropdown_menu_item_background_color_normal_background='classic',
               dropdown_menu_item_background_color_normal_color=NAVY,
               dropdown_menu_item_background_color_active_background='classic',
               dropdown_menu_item_background_color_active_color=NAVY2,
               menu_dropdown_box_border_radius=box(18), menu_dropdown_box_shadow_box_shadow_type='yes',
               menu_dropdown_box_shadow_box_shadow={'horizontal': 0, 'vertical': 24, 'blur': 48, 'spread': -20, 'color': 'rgba(0,0,0,0.5)'},
               _css_classes='wt-mm', _flex_size='custom', _flex_grow=1, _flex_shrink=1)
    w['elements'] = kids
    return w

def header():
    strip = section(
        con(
            icon('alert', NAVY, 18, 2.2),
            heading(f'Stuck right now? A real person answers: <a href="{PHONE_HREF}"><strong>[PHONE]</strong></a>',
                    'span', NAVY, **typo(INTER, 600, 14, 'normal', size_m=13)),
            dir='row', flex_align_items='center', flex_gap=gap(8), width=px('auto'), width_mobile=px('auto'),
            _flex_size='custom', _flex_grow=0, _flex_shrink=1),
        button("I'm stuck right now", '#', bg=NAVY, color=WHITE, font=INTER, weight=700, size=14,
               height=36, padx=14, radius=999, attrs='data-wt-stranded|open',
               _flex_size='none'),
        bg=ORANGE, pt=8, pb=8, dir='row', flex_wrap='wrap', flex_justify_content='space-between',
        flex_align_items='center', flex_gap=gap(10), flex_wrap_mobile='nowrap', flex_gap_mobile=gap(10, 12),
        padding_mobile=box(8, 16))

    nav = mega_menu()

    actions = con(
        button('Get my quote', '/#quote', color=WHITE, weight=700, size=15, height=48, padx=22,
               border_w=1.5, border_c='rgba(255,255,255,0.35)'),
        button('Call [PHONE]', PHONE_HREF, bg=ORANGE, color=NAVY, weight=800, size=15, height=48, padx=20,
               icon_name='phone', icon_sw=2.4, icon_px=20),
        dir='row', flex_wrap='wrap', flex_gap=gap(10), width=px('auto'),
        hide_mobile='hidden-mobile')

    bar = section(
        image('WassiTowing_horizontal_reversed.svg', width=px(194), link='/', alt='Wassi Towing Ltd. home',
              _element_width='auto', width_mobile=px(160), align='start'),
        nav, actions,
        bg=NAVY, pt=16, pb=16, dir='row', flex_wrap='wrap', flex_justify_content='space-between',
        flex_align_items='center', flex_gap=gap(16, 28), flex_wrap_mobile='nowrap',
        padding_mobile=box(12, 16),
        sticky='top', sticky_on=['desktop', 'tablet', 'mobile'], sticky_effects_offset=0, z_index=100)
    return [strip, bar]

# =============================================================================
# CALL BAND (saved as its own template, inserted with the Template widget)
# =============================================================================
def callband():
    hazard = lambda: con(min_height=px(14), css_classes='wt-hazard')
    inner = con(
        con(
            h2('Stuck right now?', NAVY, size='clamp(2rem, 4vw, 3rem)', lh=1, ls=0),
            body('A real person picks up and stays with you until help arrives.', NAVY, 18, 1.5),
            flex_gap=gap(6), width=px(620), _flex_size='custom', _flex_grow=0, _flex_shrink=1),
        con(
            button('[PHONE]', PHONE_HREF, color=NAVY, font=MONT, weight=900, size=30, height=40, padx=0,
                   icon_name='phone', icon_sw=2.4, icon_gap=14, classes='wt-bigphone',
                   typography_font_style='italic',
                   typography_font_size=px('clamp(2rem, 4.4vw, 3.4rem)'),
                   typography_line_height=px(1, 'em'), text_padding=box(0),
                   button_background_hover_color='rgba(0,0,0,0)'),
            button('Or text us your location', SMS_HREF, bg=NAVY, color=WHITE, weight=800, size=16, height=52,
                   padx=22, icon_name='pin', icon_sw=2.4, icon_px=20, attrs='data-wt-sms-location|'),
            flex_align_items='flex-start', flex_gap=gap(12), width=px('auto')),
        content_width='boxed', boxed_width=px(1440), padding=box(56, 24), padding_mobile=box(48, 20),
        flex_direction='row', flex_wrap='wrap', flex_justify_content='space-between',
        flex_align_items='center', flex_gap=gap(28))
    return [full(hazard(), inner, hazard(), background_background='classic', background_color=ORANGE)]

# =============================================================================
# STRANDED MODE overlay (lives in the footer template so every page has it)
# =============================================================================
def stranded():
    def big(label, url, bg, color, weight, size, height, ic, isz, attrs='', bw=None, bc=None):
        return button(label, url, bg=bg, color=color, weight=weight, size=size, height=height, padx=24,
                      radius=20, icon_name=ic, icon_sw=2.6 if ic == 'phone' else 2.4, icon_px=isz,
                      icon_gap=14, attrs=attrs, border_w=bw, border_c=bc, full_width=True,
                      content_align='center', typography_font_size_mobile=px(round(size * 0.82)))
    checks = []
    for t in ['Hazard lights on', 'Off the road or as far right as you can',
              'Everyone out on the side away from traffic, if safe',
              'Engine off if the exhaust may be blocked by snow']:
        checks.append(con(
            con(css_classes='wt-box', width=px(34), width_mobile=px(34), min_height=px(34),
                border_border='solid', border_width=box(2), border_color='#5A6B88', border_radius=box(9),
                _flex_size='none'),
            span(t, WHITE, 17, 400, lh=1.4),
            dir='row', flex_align_items='center', flex_gap=gap(14), min_height=px(56), flex_wrap_mobile='nowrap',
            padding=box(6, 4), border_border='solid', border_width=box(0, 0, 1, 0), border_color='#22324D',
            css_classes='wt-check', _attributes='role|button\ntabindex|0\naria-pressed|false'))
    inner = con(
        con(
            pill(icon('alert', ORANGE, 16, 2.4), span('STRANDED MODE', ORANGE, 14, 700), bg='#3A1A08'),
            button('Exit', '#', color=WHITE, font=INTER, weight=600, size=14, height=44, padx=16, radius=12,
                   border_w=1.5, border_c='#3A4A66', attrs='data-wt-stranded|close'),
            dir='row', flex_justify_content='space-between', flex_align_items='center', flex_gap=gap(16)),
        h2("You're not alone.<br><span style=\"color:#FF6B00\">Let's get you safe first.</span>", WHITE,
           tag='p', size='clamp(2.2rem, 5vw, 3.6rem)', lh=1.02, ls=0),
        con(
            big('Call a driver now', PHONE_HREF, ORANGE, NAVY, 900, 26, 92, 'phone', 30),
            big('Text my exact location', SMS_HREF, WHITE, NAVY, 800, 22, 80, 'pin', 28,
                attrs='data-wt-sms-location|'),
            big("I'm safe, give me a quote", '#quote', None, WHITE, 700, 19, 72, 'check', 26,
                attrs='data-wt-stranded|close', bw=2, bc='#3A4A66'),
            flex_gap=gap(14)),
        con(span('While you wait: tap each one as you go', WHITE, 18, 800, MONT), *checks,
            background_background='classic', background_color='#13203A', border_radius=box(20),
            padding=box(24), padding_mobile=box(20, 18), flex_gap=gap(6)),
        heading("If anyone is hurt or you're in danger, call 911 first.", 'p', '#FFD7D9',
                **typo(INTER, 600, 16, 1.5), _padding=box(16, 18), _background_background='classic',
                _background_color='#3A0F12', _border_radius=box(14)),
        content_width='boxed', boxed_width=px(712), padding=box(56, 24, 72, 24), padding_mobile=box(32, 20, 48, 20),
        flex_gap=gap(28), flex_gap_mobile=gap(22))
    return full(inner, _element_id='wt-stranded', css_classes='wt-stranded',
                background_background='classic', background_color=INK)

# =============================================================================
# FOOTER (Theme Builder > Footer)
# =============================================================================
def business_schema():
    import json as _j
    from services_data import SERVICES, ORDER
    import html as _h
    data = {
        '@context': 'https://schema.org', '@type': 'AutomotiveBusiness', '@id': 'https://wassitowing.ca/#business',
        'name': 'Wassi Towing Ltd.', 'url': 'https://wassitowing.ca/',
        'logo': MEDIA.get('favicon-512.png', {}).get('url', 'https://wassitowing.ca/'),
        'telephone': '+1-587-434-1462', 'email': 'info@wassitowing.ca', 'priceRange': '$$',
        'address': {'@type': 'PostalAddress', 'streetAddress': '120 Falshire Close NE', 'addressLocality': 'Calgary',
                    'addressRegion': 'AB', 'addressCountry': 'CA'},
        'areaServed': {'@type': 'City', 'name': 'Calgary',
                       'containedInPlace': {'@type': 'AdministrativeArea', 'name': 'Alberta'}},
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
            'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
            'opens': '09:00', 'closes': '23:00'}],
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Towing & roadside services', 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': _h.unescape(SERVICES[k]['h1']),
                                               'url': 'https://wassitowing.ca' + SERVICES[k]['url']}} for k in ORDER]},
    }
    return html('<script type="application/ld+json">' + _j.dumps(data) + '</script>')

def footer():
    def col(title, items, links=True):
        icons = any(isinstance(it, tuple) and len(it) > 2 for it in items)
        lst = []
        for it in items:
            it = it if isinstance(it, tuple) else (it, None)
            label, url, ic = (it + (None,))[:3]
            d = {'_id': uid(), 'text': label,
                 'selected_icon': icon_value(ic, 2) if ic else {'value': '', 'library': ''}}
            if url:
                d['link'] = {'url': url, 'is_external': '', 'nofollow': ''}
            lst.append(d)
        return con(
            heading(title, 'span', ORANGE, **typo(MONT, 800, 13, 'normal', 0.12, transform='uppercase')),
            widget('icon-list', icon_list=lst, space_between=px(10), text_color=ON_DARK,
                   text_color_hover=WHITE, text_indent=px(10 if icons else 0), icon_color=ORANGE,
                   icon_size=px(17), icon_self_vertical_align='center', **typo(INTER, 400, 14, 'normal', prefix='icon_typography')),
            flex_gap=gap(10), width=px('auto'), css_classes='wt-fcol')
    S = SERVICE_URL
    top = con(
        con(image('WassiTowing_horizontal_reversed.svg', width=px(194), link='/', _element_width='auto', align='start'),
            body('Towing, roadside and recovery across every quadrant of Calgary.', ON_DARK, 15, 1.6),
            button('Call [PHONE]', PHONE_HREF, bg=ORANGE, color=NAVY, weight=800, size=15, height=48, padx=20,
                   icon_name='phone', icon_sw=2.4, icon_px=20),
            flex_gap=gap(16), width=px(320), _flex_size='custom', _flex_grow=0, _flex_shrink=1),
        col('Services', [('Flatbed &amp; Wheel-Lift Towing', S['flatbed']), ('Roadside Rescue', S['roadside']),
                         ('Tire Rescue', S['tire']), ('Fuel Drop', S['fuel']), ('Battery Boost', S['battery']),
                         ('Ditch &amp; Snow Recovery', S['winch']), ('Trailer &amp; Equipment Hauling', S['hauling']),
                         ('Motorcycle Transport', S['moto']), ('Prestige &amp; Low-Clearance Towing', S['exotic'])]),
        col('Company', [('Home', '/'), ('About', '/about/'), ('FAQs', '/faqs/'), ('Services', '/services/')]),
        col('Contact', [('Call [PHONE]', PHONE_HREF, 'phone'), ('Text [SMS NUMBER]', SMS_HREF, 'message'),
                        ('[EMAIL]', 'mailto:[EMAIL]', 'mail'),
                        ('120 Falshire Close NE, Calgary, AB', 'https://maps.google.com/?q=120+Falshire+Close+NE+Calgary+AB', 'pin'),
                        ('Hours: 9am–11pm daily', None, 'clock'), ('All of Calgary: NW, NE, SW, SE', None, 'map')]),
        dir='row', flex_wrap='wrap', flex_justify_content='space-between', flex_gap=gap(40),
        flex_gap_mobile=gap(32))
    bottom = con(
        text('<p>© 2026 Wassi Towing Ltd. · <a href="/privacy-policy/">Privacy</a> · <a href="/terms/">Terms</a></p>',
             '#9AA6B8', link_color='#9AA6B8', link_hover_color=WHITE, **typo(INTER, 400, 13, 1.5),
             _element_width='auto'),
        span('If anyone is hurt or in danger, call 911 first.', '#9AA6B8', 13),
        dir='row', flex_wrap='wrap', flex_justify_content='space-between', flex_gap=gap(12),
        padding=box(20, 0, 0, 0), border_border='solid', border_width=box(1, 0, 0, 0), border_color='#22324D')
    foot = section(top, bottom, bg=INK, pt=64, pb=28, flex_gap=gap(40), pt_m=48, pb_m=96)
    sticky = html(open(os.path.join(HANDOFF, 'interactions', 'mobile-sticky-bar.html')).read()
                  .replace('href="/#quote"', 'href="/#quote"'))
    return [foot, stranded(), full(sticky, business_schema())]

# =============================================================================
# HOME PAGE
# =============================================================================
def quote_widget():
    src = open(os.path.join(HANDOFF, 'interactions', 'quote-widget.html')).read()
    pin = ('<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#101D32" '
           'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.5-7-12a7 7 0 0 1 '
           '14 0c0 5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg>')
    src = src.replace('<h2 class="wtq-title">Your price in 3 taps</h2>', '<p class="wtq-title">Your price in 3 taps</p>')
    # validation: a location (typed or shared) is required before step 2
    src = src.replace('<input id="wtq-addr" type="text" autocomplete="street-address" placeholder="e.g. Deerfoot Trail &amp; Glenmore">',
                      '<input id="wtq-addr" type="text" autocomplete="street-address" maxlength="120" aria-describedby="wtq-err" placeholder="e.g. Deerfoot Trail &amp; Glenmore">')
    src = src.replace('</label>\n    <button type="button" class="wtq-btn wtq-outline" data-wtq-next>',
                      '</label>\n    <p class="wtq-err" id="wtq-err" role="alert" hidden>Type a location (at least 3 characters) or tap “Use my location”.</p>\n    <button type="button" class="wtq-btn wtq-outline" data-wtq-next>')
    src = src.replace('$("[data-wtq-next]").addEventListener("click",function(){ go(2); });',
        '$("[data-wtq-next]").addEventListener("click",function(){ var a=$("#wtq-addr"), e=$("#wtq-err"), v=(a.value||"").trim(); '
        'if(!s.coords && v.length<3){ e.hidden=false; a.setAttribute("aria-invalid","true"); a.focus(); return; } '
        'e.hidden=true; a.removeAttribute("aria-invalid"); s.loc=v.slice(0,120); go(2); });')
    src = src.replace('$("#wtq-addr").addEventListener("input",function(e){ s.loc=e.target.value; });',
        '$("#wtq-addr").addEventListener("input",function(e){ s.loc=e.target.value.slice(0,120); if(e.target.value.trim().length>=3){ $("#wtq-err").hidden=true; e.target.removeAttribute("aria-invalid"); } });')
    src = src.replace('</style>', '.wtq-err{margin:-4px 0 0;font-size:13px;font-weight:600;color:#B3261E}.wtq-label input[aria-invalid=true]{border-color:#B3261E}</style>', 1)
    src = src.replace('data-wtq-geo>Use my location</button>', f'data-wtq-geo>{pin}<span>Use my location</span></button>')
    src = src.replace('btn.textContent="Finding you…";', 'btn.lastChild.textContent="Finding you…";')
    src = src.replace('btn.textContent="Use my location"; go(2);', 'btn.lastChild.textContent="Use my location"; go(2);')
    src = src.replace('btn.textContent="Use my location"; $("#wtq-addr")', 'btn.lastChild.textContent="Use my location"; $("#wtq-addr")')
    src = src.replace('class="wtq-btn wtq-outline" data-wtq-next', 'class="wtq-btn wtq-outline wtq-next" data-wtq-next')
    # match home.html exactly: 56px/16px primary, 48px/Inter next, 17px question
    src = src.replace('</style>', '.wtq{box-sizing:border-box;width:100%}'
        '.wtq-pane[data-wtq-pane="1"] .wtq-primary{min-height:56px;font-size:16px;gap:10px}'
        '.wtq-next{min-height:48px;border-radius:12px;font:700 15px Inter,sans-serif}'
        '.wtq-q{color:#101D32}.wtq-label input{box-sizing:border-box;width:100%}'
        '.wtq-label input:focus{outline:2px solid #FF6B00;outline-offset:1px}'
        '@media(max-width:767px){.wtq{padding:22px;border-radius:20px}}</style>')
    return src

def home(inline_band=False):
    S = SERVICE_URL
    # ---------------- 1. HERO ----------------
    trust = con(*[con(icon(n, ORANGE, 16, 2.2), span(t, '#D4DCE7', 14),
                      dir='row', flex_align_items='center', flex_gap=gap(6), width=px('auto'), width_mobile=px('auto'))
                  for n, t in [('tag', 'Upfront pricing'), ('shield', 'Licensed &amp; insured'),
                               ('map', 'Every corner of Calgary covered')]],
                dir='row', flex_wrap='wrap', flex_gap=gap(10, 22))
    hero_left = con(
        pill(icon('map', ORANGE, 16, 2.2),
             heading('Towing &amp; Roadside Assistance in Calgary', 'h1', WHITE, **typo(INTER, 700, 14, 'normal', 0.02)),
             bg=NAVY2),
        heading("Stuck? Breathe.<br><span style=\"color:#FF6B00\">We're already on our way.</span>", 'p', WHITE,
                **typo(MONT, 900, 'clamp(2.6rem, 5.6vw, 4.6rem)', 0.98, -0.015, style='italic')),
        body('Flat deck towing, battery boosts, flat tire changes, fuel delivery and winch-outs across Calgary. '
             'You get an upfront price and a live arrival time before the truck leaves the yard.',
             '#D4DCE7', 19, 1.55, _element_width='initial', _element_custom_width=px(540),
             typography_font_size_mobile=px(17)),
        con(button('Call now', PHONE_HREF, bg=ORANGE, color=NAVY, weight=800, size=18, height=60, padx=28,
                   icon_name='phone', icon_sw=2.4, icon_px=20),
            button("I'm stuck right now", '#', color=WHITE, weight=700, size=17, height=60, padx=22,
                   border_w=1.5, border_c='rgba(255,255,255,0.35)', icon_name='alert', icon_sw=2.2, icon_px=20,
                   attrs='data-wt-stranded|open'),
            dir='row', flex_wrap='wrap', flex_gap=gap(12)),
        trust,
        flex_gap=gap(24), width=px(480), _flex_size='custom', _flex_grow=1, _flex_shrink=1)
    hero = section(
        hero_left,
        html(quote_widget(), _element_id='', _css_classes='wt-quote-col',
             **flex_item(380, 1, 1)),
        lead_form('Home quote'),
        bg=NAVY, pt=72, pb=80, pt_m=40, pb_m=56, dir='row', flex_wrap='wrap', flex_align_items='center',
        flex_gap=gap(48), flex_gap_mobile=gap(36), overflow='hidden',
        # real photo behind the hero, navy overlay keeps the white text at AAA contrast
        background_image=media('home-hero2.webp'), background_position='center center',
        background_repeat='no-repeat', background_size='cover',
        background_image_mobile=media('home-hero3-m.webp'), background_position_mobile='center center',
        background_overlay_background='gradient', background_overlay_color='rgba(16,29,50,0.90)',
        background_overlay_color_stop=px(20, '%'), background_overlay_color_b='rgba(16,29,50,0.45)',
        background_overlay_color_b_stop=px(100, '%'), background_overlay_gradient_type='linear',
        background_overlay_gradient_angle={'unit': 'deg', 'size': 90, 'sizes': []},
        background_overlay_gradient_angle_mobile={'unit': 'deg', 'size': 180, 'sizes': []},
        background_overlay_color_stop_mobile=px(0, '%'), background_overlay_color_b_mobile='rgba(16,29,50,0.62)', background_overlay_opacity={'unit': 'px', 'size': 1, 'sizes': []},
        css_classes='wt-hero-photo')

    # ---------------- 2. DISPATCH BOARD ----------------
    rows = []
    for ic, problem, svc, key, eta in [
            ('battery', "My car won't start", 'Battery Boost', 'battery', '20–30 min'),
            ('tire', "I've got a flat", 'Tire Rescue', 'tire', '25–35 min'),
            ('fuel', 'I ran out of gas', 'Fuel Drop', 'fuel', '20–30 min'),
            ('key', "I'm locked out", 'Roadside Rescue', 'roadside', '20–30 min'),
            ('winch', "I'm stuck in snow, mud or a ditch", 'Ditch &amp; Snow Recovery', 'winch', '30–45 min'),
            ('truck', 'My car needs to go to a shop', 'Flatbed &amp; Wheel-Lift Towing', 'flatbed', '30–45 min'),
            ('bike', 'I need to move a bike', 'Motorcycle Transport', 'moto', '35–50 min'),
            ('prestige', 'My car is low, rare or valuable', 'Prestige &amp; Low-Clearance Towing', 'exotic', '40–60 min'),
            ('trailer', 'I need to move a trailer or equipment', 'Trailer &amp; Equipment Hauling', 'hauling', '45–60 min')]:
        rows.append(con(
            con(icon(ic, ORANGE, 24, 2), span(problem, WHITE, 18, 700, typography_font_size_mobile=px(17)),
                dir='row', flex_align_items='center', flex_gap=gap(14), width=px(280), flex_wrap_mobile='nowrap',
                _flex_size='custom', _flex_grow=2, _flex_shrink=1),
            span(svc, ORANGE, 16, 800, MONT, **flex_item(240, 2, 1)),
            span(eta, '#9FB0C8', 14, 600, **flex_item(120, 1, 1)),
            icon('arrow', NAVY, 18, 2.6, view='stacked', shape='circle', primary_color=ORANGE,
                 secondary_color=NAVY, icon_padding=px(11), _flex_size='none'),
            dir='row', flex_wrap='wrap', flex_align_items='center', flex_gap=gap(14, 20),
            padding=box(18, 6), border_border='dashed', border_width=box(0, 0, 1, 0), border_color='#2A3A57',
            html_tag='a', link={'url': S[key], 'is_external': '', 'nofollow': ''},
            background_hover_background='classic', background_hover_color='rgba(255,255,255,0.03)',
            css_classes='wt-drow', animation='fadeInUp', animation_duration='fast',
            animation_delay=60 * len(rows)))
    th = lambda t, b, g: span(t, '#7F92AE', 12, 700, typography_letter_spacing=px(0.12, 'em'),
                              **flex_item(b, g, 1))
    board = con(
        con(con(eyebrow('WHAT HAPPENED?', ORANGE),
                h2("Tell us what's wrong. We'll send the right truck.", WHITE),
                flex_gap=gap(10), width=px(640), _flex_size='custom', _flex_grow=0, _flex_shrink=1),
            pill(con(width=px(8), width_mobile=px(8), min_height=px(8), border_radius=box(99),
                     background_background='classic', background_color='#3DDC84'),
                 span('Dispatch board', '#CFE0F5', 13, 600), bg='#13203A', _flex_align_self='flex-end'),
            dir='row', flex_wrap='wrap', flex_justify_content='space-between', flex_align_items='flex-end',
            flex_gap=gap(16), padding=box(0, 0, 22, 0)),
        con(th('YOUR PROBLEM', 280, 2), th('WE SEND', 240, 2), th('TYPICAL ARRIVAL', 120, 1),
            dir='row', flex_wrap='wrap', flex_gap=gap(14, 20), padding=box(10, 66, 10, 6),
            border_border='solid', border_width=box(2, 0, 1, 0), border_color='#2A3A57',
            css_classes='wt-thead', hide_mobile='hidden-mobile'),
        *rows,
        background_background='classic', background_color=INK, border_radius=box(28),
        padding=box(36, 32, 20, 32), padding_mobile=box(28, 18, 12, 18),
        **shadow(0, 30, 60, -30, 'rgba(11,20,36,0.6)'))
    dispatch = section(board, bg=BG, pt_m=56, pb_m=56, _element_id='finder')

    # ---------------- 3. INTRO / SEO COPY ----------------
    links = [('flatbed towing', 'flatbed'), ('roadside assistance and car lockouts', 'roadside'),
             ('flat tire changes', 'tire'), ('fuel delivery', 'fuel'), ('battery boosts', 'battery'),
             ('winch-out recovery', 'winch'), ('local hauling', 'hauling'), ('motorcycle towing', 'moto'),
             ('exotic car towing', 'exotic')]
    L = {k: f'<a href="{S[v]}">{k}</a>' for k, v in links}
    p3 = (f'<p>Our services include {L["flatbed towing"]}, accident towing, {L["roadside assistance and car lockouts"]}, '
          f'{L["flat tire changes"]}, {L["fuel delivery"]}, {L["battery boosts"]}, {L["winch-out recovery"]}, '
          f'{L["local hauling"]}, {L["motorcycle towing"]} and {L["exotic car towing"]}.</p>')
    badge = lambda t: heading(t, 'span', WHITE, **typo(MONT, 800, 14, 'normal'), _padding=box(6, 12),
                              _background_background='classic', _background_color=NAVY, _border_radius=box(8),
                              _element_width='auto')
    intro = section(
        con(eyebrow('TOWING IN CALGARY'),
            heading('Every quadrant.<br>One call.', 'p', NAVY,
                    **typo(MONT, 900, 'clamp(2rem, 3.6vw, 3rem)', 1.05, style='italic'),
                    _padding=box(0, 0, 0, 22), _border_border='solid', _border_width=box(0, 0, 0, 6),
                    _border_color=ORANGE),
            con(badge('NW'), badge('NE'), badge('SW'), badge('SE'), dir='row', flex_gap=gap(8)),
            image('svc-flatbed.webp', width=px(100, '%'), image_border_radius=box(20), _margin=box(10, 0, 0, 0),
                  _css_classes='wt-home-photo'),
            flex_gap=gap(22), width=px(340), _flex_size='custom', _flex_grow=1, _flex_shrink=1),
        con(h2('A new kind of tow truck company in Calgary'),
            body('Wassi Towing Ltd. is a Calgary towing and roadside assistance company that covers every quadrant '
                 'of the city: NW, NE, SW, SE, Downtown and the Beltline. Whether you need a tow truck after a '
                 'breakdown on Deerfoot Trail, a battery boost on a minus-30 morning or a winch-out from a snowbank '
                 'on Stoney Trail, one call gets the right truck moving.', typography_font_size_mobile=px(17)),
            body("We run flat deck (flatbed) tow trucks and wheel-lift units, so your car, SUV, EV or motorcycle is "
                 "moved the safe way for its drivetrain and clearance. Every job starts with an upfront price you "
                 "approve, and you get a text with your driver's name and a live tracking link.",
                 typography_font_size_mobile=px(17)),
            text(p3, MUTED, link_color=ORANGE_TXT, link_hover_color=NAVY, _css_classes='wt-links',
                 **typo(INTER, 400, 18, 1.7, size_m=17)),
            flex_gap=gap(18), width=px(520), _flex_size='custom', _flex_grow=2, _flex_shrink=1),
        bg=WHITE, pt=88, pb=120, pt_m=56, pb_m=96, dir='row', flex_wrap='wrap', flex_gap=gap(56),
        flex_gap_mobile=gap(32), overflow='hidden', css_classes='wt-calgary')

    # ---------------- 4. HOW IT WORKS ----------------
    steps = []
    for n, ic, t, d in [('01', 'pin', 'Tell us where you are', 'Call, text your location or use the quote tool.'),
                        ('02', 'tag', 'Get your price and arrival time', 'You approve it before we dispatch. No surprises.'),
                        ('03', 'map', 'Track your driver', "A live link shows the truck on the map and your driver's name."),
                        ('04', 'check', 'Back on the road', 'Fixed on the spot, or delivered wherever you choose.')]:
        steps.append(con(
            con(con(span(n, ORANGE_TXT, 34, 900, MONT, 1, typography_font_style='italic'),
                    icon(ic, NAVY, 28, 2.2),
                    dir='row', flex_justify_content='space-between', flex_align_items='center'),
                heading(t, 'h3', NAVY, **typo(MONT, 800, 19, 'normal')),
                body(d, MUTED, 15, 1.55),
                background_background='classic', background_color=WHITE, border_radius=box(18),
                border_border='solid', border_width=box(8, 0, 0, 0), border_color=ORANGE,
                padding=box(22), flex_gap=gap(10), css_classes='wt-step',
                **shadow(0, 20, 40, -24, 'rgba(0,0,0,0.6)')),
            con(width=px(8), width_mobile=px(8), min_height=px(56), css_classes='wt-pole'),
            flex_align_items='center', css_classes='wt-stepcol'))
    grid = con(*steps, container_type='grid',
               grid_columns_grid={'unit': 'custom', 'size': 'repeat(auto-fit, minmax(230px, 1fr))', 'sizes': []},
               grid_columns_grid_tablet={'unit': 'custom', 'size': 'repeat(auto-fit, minmax(230px, 1fr))', 'sizes': []},
               grid_columns_grid_mobile={'unit': 'fr', 'size': 1, 'sizes': []},
               grid_rows_grid={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_tablet={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_mobile={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_gaps=gap(24), grid_align_items='end')
    how = full(
        con(con(eyebrow('HOW IT WORKS', ORANGE),
                h2('From “uh-oh” to “all good” in four steps', WHITE),
                flex_gap=gap(12), width=px(720), _flex_size='custom', _flex_grow=0, _flex_shrink=1),
            grid,
            content_width='boxed', boxed_width=px(1440), padding=box(88, 24, 0, 24),
            padding_mobile=box(56, 20, 0, 20), flex_gap=gap(40)),
        con(con(width=px(100, '%'), width_mobile=px(100, '%'), min_height=px(8), css_classes='wt-road-dash',
                position='absolute', _offset_orientation_h='start', _offset_x=px(0),
                _offset_orientation_v='start', _offset_y=px(56)),
            con(icon('truck', NAVY, 30, 2.4),
                width=px(86), width_mobile=px(86), min_height=px(44), border_radius=box(10),
                background_background='classic', background_color=ORANGE, flex_justify_content='center',
                flex_align_items='center', position='absolute', _offset_orientation_h='start',
                _offset_x=px(6, '%'), _offset_orientation_v='start', _offset_y=px(18), css_classes='wt-truck'),
            min_height=px(120), background_background='classic', background_color='#1B2433',
            border_border='solid', border_width=box(4, 0, 0, 0), border_color='#2C3A52', css_classes='wt-road'),
        background_background='classic', background_color=NAVY)

    # ---------------- 5. WHY WASSI BENTO ----------------
    tile = dict(border_radius=box(24), padding=box(30), padding_mobile=box(24), flex_gap=gap(12),
                animation='fadeInUp', animation_duration='normal')
    bento = con(
        con(con(icon('tag', NAVY, 40, 2.2),
                eyebrow('UPFRONT PRICES', NAVY),
                heading('The price we quote is the price you pay', 'h3', NAVY,
                        **typo(MONT, 900, 'clamp(1.8rem, 3.2vw, 2.6rem)', 1.05, style='italic')),
                body('Your quote includes the call-out, hook-up and the distance we discussed. If anything changes on '
                     'site, the driver tells you the new price before doing the work.', NAVY, 17, 1.6,
                     _element_width='initial', _element_custom_width=px(560)),
                flex_gap=gap(12)),
            button('Get my quote', '#quote', bg=NAVY, color=WHITE, weight=800, size=16, height=52, padx=22,
                   icon_name='arrow', icon_sw=2.6, icon_px=18, icon_end=True),
            width=px(480), _flex_size='custom', _flex_grow=2, _flex_shrink=1, min_height=px(340),
            min_height_mobile=px(0), flex_justify_content='space-between',
            background_background='classic', background_color=ORANGE, **tile),
        con(con(eyebrow('LIVE ARRIVAL TRACKING', ORANGE),
                heading("Watch your driver, don't wonder", 'h3', WHITE, **typo(MONT, 800, 22, 'normal')),
                flex_gap=gap(12)),
            con(con(span('Your driver', WHITE, 14, 600), span('[X] min away', ORANGE, 14, 600),
                    dir='row', flex_justify_content='space-between'),
                con(con(width=px(64, '%'), width_mobile=px(64, '%'), min_height=px(8), border_radius=box(99),
                        background_background='classic', background_color=ORANGE),
                    min_height=px(8), border_radius=box(99), background_background='classic',
                    background_color='#2A3A57'),
                con(icon('truck', '#9FB0C8', 16, 2), span('Flatbed · Plate [PLATE]', '#9FB0C8', 13),
                    dir='row', flex_align_items='center', flex_gap=gap(8)),
                background_background='classic', background_color='#13203A', border_radius=box(16),
                padding=box(16), flex_gap=gap(10)),
            width=px(280), _flex_size='custom', _flex_grow=1, _flex_shrink=1, min_height=px(340),
            min_height_mobile=px(0), flex_justify_content='space-between',
            background_background='classic', background_color=NAVY, **tile),
        con(icon('shield', ORANGE_TXT, 36, 2),
            heading('Damage-free gear', 'h3', NAVY, **typo(MONT, 800, 21, 'normal')),
            body('Flatbeds, soft straps and wheel-lifts matched to your vehicle. Photos at every pickup.', MUTED, 16, 1.55),
            image('svc-exotic2.webp', width=px(100, '%'), image_border_radius=box(16), _margin=box(6, 0, 0, 0),
                  _css_classes='wt-home-photo'),
            width=px(280), _flex_size='custom', _flex_grow=1, _flex_shrink=1,
            background_background='classic', background_color=BG, **tile),
        con(con(icon('user', ORANGE_TXT, 34, 2),
                heading('Real people answer', 'h3', NAVY, **typo(MONT, 800, 21, 'normal')),
                body('A dispatcher, not a phone menu, 9am–11pm daily.', MUTED, 16, 1.55),
                flex_gap=gap(8), width=px(420), _flex_size='custom', _flex_grow=0, _flex_shrink=1),
            heading('[PHONE]', 'span', NAVY, link=PHONE_HREF,
                    **typo(MONT, 900, 30, 'normal', style='italic')),
            dir='row', flex_wrap='wrap', flex_justify_content='space-between', flex_align_items='center',
            width=px(480), _flex_size='custom', _flex_grow=2, _flex_shrink=1,
            background_background='classic', background_color=WHITE,
            border_border='solid', border_width=box(2), border_color=NAVY, **tile),
        dir='row', flex_wrap='wrap', flex_gap=gap(16))
    why = section(
        con(eyebrow('WHY WASSI'), h2('Built for Calgary roads and Calgary winters'),
            flex_gap=gap(12), width=px(720), _flex_size='custom', _flex_grow=0, _flex_shrink=1),
        bento, bg=WHITE, pt_m=56, pb_m=56, flex_gap=gap(32))

    # ---------------- 6. SERVICE AREA ----------------
    chip = lambda t: con(icon('check', NAVY, 16, 2.4), span(t, NAVY, 15, 600),
                         dir='row', flex_align_items='center', flex_gap=gap(8), min_height=px(42),
                         padding=box(0, 16), border_radius=box(999), background_background='classic',
                         background_color=WHITE, border_border='solid', border_width=box(1), border_color=LINE,
                         width=px('auto'), width_mobile=px('auto'))
    area = section(
        con(eyebrow('SERVICE AREA'), h2('One city. Every quadrant.'),
            body("From downtown parkades and Beltline side streets to Deerfoot, Stoney Trail and Crowchild shoulders, "
                 "and the newest communities at the city's edge. If you're inside Calgary, we come to you.",
                 MUTED, 18, 1.6, typography_font_size_mobile=px(17)),
            con(*[chip(t) for t in ['NW Calgary', 'NE Calgary', 'SW Calgary', 'SE Calgary', 'Downtown &amp; Beltline']],
                dir='row', flex_wrap='wrap', flex_gap=gap(10)),
            flex_gap=gap(18), width=px(420), _flex_size='custom', _flex_grow=1, _flex_shrink=1),
        con(html(open(os.path.join(HERE, 'calgary-map.svg')).read().replace('<svg ', '<svg style="max-width:520px;display:block;margin:0 auto" ', 1),
                 _css_classes='wt-map', _animation='fadeIn', animation_duration='normal'),
            width=px(420), _flex_size='custom', _flex_grow=1, _flex_shrink=1, flex_justify_content='center'),
        bg=BG, pt_m=56, pb_m=56, dir='row', flex_wrap='wrap', flex_align_items='center', flex_gap=gap(48),
        flex_gap_mobile=gap(32))

    # ---------------- 7. LAUNCH PLEDGE ----------------
    pledge_rows = [con(
        con(icon('check', ORANGE_TXT, 18, 3), width=px(32), width_mobile=px(32), min_height=px(32),
            border_border='solid', border_width=box(2), border_color=NAVY, border_radius=box(6),
            flex_justify_content='center', flex_align_items='center', _flex_size='none'),
        span(t, NAVY, 17, 400, lh=1.5, typography_font_size_mobile=px(16)),
        dir='row', flex_align_items='flex-start', flex_gap=gap(14), padding=box(14, 0), flex_wrap_mobile='nowrap',
        border_border='solid', border_width=box(0, 0, 1, 0), border_color=LINE)
        for t in ['The price you approve is the price you pay',
                  "A live tracking link and your driver's name before arrival",
                  'Photos of your vehicle at pickup',
                  'Running late on our estimate? We tell you before you ask']]
    card = con(
        con(heading('NEW IN<br>CALGARY<br>2026', 'div', ORANGE_TXT, align='center',
                    **typo(MONT, 900, 13, 1.2, 0.06)),
            width=px(124), width_mobile=px(100), min_height=px(124), min_height_mobile=px(100),
            border_radius=box(999), border_border='solid', border_width=box(3), border_color=ORANGE,
            background_background='classic', background_color=WHITE, flex_justify_content='center',
            flex_align_items='center', position='absolute', _offset_orientation_h='end', _offset_x_end=px(-18),
            _offset_x_end_mobile=px(-6), _offset_orientation_v='start', _offset_y=px(-26), z_index=2,
            _transform_rotate_popover='transform', _transform_rotateZ_effect=px(12, 'deg'),
            css_classes='wt-stamp'),
        eyebrow('OUR LAUNCH PLEDGE', ls=0.16),
        h2('New on Calgary roads. Built the right way from day one.', size='clamp(1.8rem, 3.4vw, 2.5rem)',
           lh=1.08, ls=0, _margin=box(10, 0, 8, 0), _margin_mobile=box(10, 64, 8, 0)),
        body("We haven't earned your review yet. Here's what we promise every customer while we do.",
             MUTED, 17, 1.6, _margin=box(0, 0, 8, 0), typography_font_size_mobile=px(16)),
        con(*pledge_rows),
        con(con(heading('[Founder name]', 'span', NAVY, **typo(MONT, 700, 26, 'normal', style='italic'),
                        _padding=box(0, 30, 4, 0), _border_border='solid', _border_width=box(0, 0, 2, 0),
                        _border_color=NAVY, _element_width='auto'),
                span('Founder, Wassi Towing Ltd.', MUTED, 13),
                flex_gap=gap(4), width=px('auto')),
            image('symbol-navy.svg', width=px(111), _element_width='auto', alt=''),
            dir='row', flex_wrap='wrap', flex_justify_content='space-between', flex_align_items='flex-end',
            flex_gap=gap(16), margin=box(28, 0, 0, 0)),
        width=px(760), background_background='classic', background_color=WHITE, border_radius=box(10),
        animation='fadeInUp', animation_duration='slow',
        padding=box(48, 44, 40, 44), padding_mobile=box(40, 22, 32, 22),
        _transform_rotate_popover='transform', _transform_rotateZ_effect=px(-1, 'deg'),
        **shadow(0, 30, 60, -28, 'rgba(16,29,50,0.45)'))
    pledge = section(card, bg='#FFF3E8', pt=96, pb=96, pt_m=64, pb_m=64, dir='row',
                     flex_justify_content='center', css_classes='wt-dots', overflow='hidden')

    # ---------------- 8. CALL BAND (global template) ----------------
    if inline_band:
        return [hero, dispatch, intro, how, why, area, pledge] + callband()
    band = full(widget('template', template_id='{{CALLBAND_ID}}'))
    return [hero, dispatch, intro, how, why, area, pledge, band]


if __name__ == '__main__':
    save('out/header.json', header(), 'Wassi Header', 'header')
    save('out/callband.json', callband(), 'Wassi Call Band', 'container')
    foot = footer()
    save('out/footer.json', foot, 'Wassi Footer', 'footer')
    save('out/home.json', home(True), 'Home', 'page',
         {'template': 'elementor_header_footer', 'hide_title': 'yes'})
    print('icons:', len(os.listdir(os.path.join(HERE, 'icons'))))
    for f in sorted(os.listdir(OUT)):
        print(f, os.path.getsize(os.path.join(OUT, f)))
