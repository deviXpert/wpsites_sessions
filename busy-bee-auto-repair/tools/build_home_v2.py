"""Busy Bee home page (Dec 2026 content doc: docs.google.com/document/d/1R66vb8XbbQoQSACrif-TZtnazaqw_mUvTmHRmpLWshc).

Built for easy editing in Elementor by the SEO team – every section is ONE top-level container stacked top to bottom, named in
the Navigator ("02 · Services", "Service card · Oil change"…), and holds only native widgets:
  • Heading widget  → the tag (H1/H2/H3/p) is picked in the widget's "HTML Tag" dropdown
  • Text Editor     → paragraphs and bullet lists (normal WYSIWYG editing)
  • Image widget    → swap the image in the widget; alt text comes from Media Library → the image → "Alternative Text"
  • Button widget   → text + link
  • Accordion (FAQ, with FAQ schema), Google Maps, Template (shared global blocks), Form (booking)
No absolute positioning, no text inside code.  Styling lives in the widgets' Style tabs + the global "Busy Bee – Styles" snippet.

!! Once the SEO team edits the page in Elementor, the live page is the source of truth.  This script refuses to overwrite a page that
   was changed in WordPress after its last deploy (see __main__); pass --force only when you mean to throw those edits away.
Usage: python3 build_home_v2.py [--force]"""
import json
import sys

import el
import wp
from build_globals import tpl
import build_home as old
import build_services as svc
from common import *
from el import uid
from sitemap import SVC_URL

W1152 = cu('min(1152px, 100%)')
SOFT_BG = '#F6F7F3'
LIGHT_BG = '#FCFCFD'
GOV_AB_WINTER = 'https://www.alberta.ca/safer-winter-highways'  # doc linked alberta.ca/winter-driving (404 since moved)
GOV_CA_CONSUMER = 'https://ised-isde.canada.ca/site/office-consumer-affairs/en'


# ================================================================ building blocks (all native widgets)
def P(*ps):
    return ''.join(f'<p>{p}</p>' for p in ps)


def UL(*items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def A(text, href, external=False):
    ext = ' target="_blank" rel="noopener"' if external else ''
    return f'<a href="{href}"{ext}>{text}</a>'


def section(name, kids, id_, bg=PAPER, pad=(96, 32), cls=''):
    """One top-level section = one container; content sits in a centred 1152px column."""
    return C(name, [C('Content', kids, w=W1152, mar=(0, 'auto'), gap=0)], tag='section', id_=id_, pad=pad, pad_mobile=(52, 20),
             bg=bg, cls=('bb-hs ' + cls).strip())


def eyebrow(text):
    return old.eyebrow_dot(text)


def h2(text, color=INK, align=None, **kw):
    return H(text, 'h2', color, M(44, 800, 1.06, tt='uppercase', size_m=28), align=align, mar=(12, 0, 0, 0), name='Heading (H2)', **kw)


def h3(text, color=INK, size=20, **kw):
    return H(text, 'h3', color, M(size, 800, 1.25, tt='uppercase', size_m=17), name='Heading (H3)', **kw)


def text(html, color=ink(0.72), size=16, **kw):
    return T(html, color, M(size, 400, 28 if size >= 16 else 24, size_m=15, lh_m=26), name=kw.pop('name', 'Text'), cls='bb-rich', **kw)


def head(eyebrow_txt, title, intro_html=None, center=False, w=820):
    kids = [eyebrow(eyebrow_txt), h2(title, align='center' if center else None)]
    if intro_html:
        kids.append(text(intro_html, align='center' if center else None, mar=(16, 0, 0, 0), name='Intro text'))
    return C('Section heading', kids, w=cu(f'min({w}px, 100%)'), mar=(0, 'auto' if center else 0, 40, 'auto' if center else 0),
             mar_mobile=(0, 0, 28, 0), ai='center' if center else 'flex-start')


def btn_yellow(label, href, ic='arrow-right', **kw):
    return BTN(label, href, M(14, 700, 20), color=INK, bg=BEE, ic=ic, ic_size=16, pad=(14, 22), radius=PILL, border=(1, ink(0.2)),
               sh=SH_BEE, hover_bg='#E9CB0A', hover_color=INK, name=kw.pop('name', 'Button · ' + label[:30]), **kw)


def btn_dark(label, href, ic='phone', ic_pos='before', **kw):
    return BTN(label, href, M(14, 700, 20), color=PAPER, bg=INK, ic=ic, ic_pos=ic_pos, ic_size=16, pad=(14, 22), radius=PILL,
               border=(1, INK), hover_bg='#000000', hover_color=PAPER, name=kw.pop('name', 'Button · ' + label[:30]), **kw)


def btn_light(label, href, ic=None, ic_pos='before', **kw):
    return BTN(label, href, M(14, 700, 20), color=INK, bg=PAPER, ic=ic, ic_pos=ic_pos, ic_size=16, pad=(14, 22), radius=PILL,
               border=(1, ink(0.2)), hover_bg=INK, hover_color=PAPER, name=kw.pop('name', 'Button · ' + label[:30]), **kw)


def btn_link(label, href, **kw):
    """Text link with arrow (card CTAs)."""
    return BTN(label, href, M(14, 800, 20), color=INK, bg='rgba(0,0,0,0)', ic='arrow-right', ic_size=16, ic_gap=10, pad=(0, 0),
               hover_color=INK, name=kw.pop('name', 'Link · ' + label[:30]), cls='bb-card-link', **kw)


def buttons(*btns, mar=(28, 0, 0, 0), center=False, cls=''):
    return C('Buttons', list(btns), d='row', wrap='wrap', gap=12, jc='center' if center else 'flex-start', mar=mar,
             cls=('bb-btn-row ' + cls).strip())


def card(name, kids, bg=PAPER, pad=(28, 28), **kw):
    return C(name, kids, pad=pad, pad_mobile=22, bg=bg, radius=22, border=(1, ink(0.08)), gap=14,
             shadow=shadow(0, 14, 34, -26, 'rgba(26,32,36,0.35)'), cls=('bb-hcard ' + kw.pop('cls', '')).strip(), **kw)


def grid(name, items, cols=3, cols_t=2, gap=20, **kw):
    return C(name, items, grid=f'repeat({cols}, minmax(0, 1fr))', grid_tablet=f'repeat({cols_t}, minmax(0, 1fr))', grid_mobile='1fr',
             rows='auto', rows_tablet='auto', rows_mobile='auto', gap=gap, gap_mobile=16, **kw)


def split(name, left, right, gap=48):
    """Two columns, top-aligned (left text + right list/map); stacks on tablet/mobile."""
    return grid(name, [left, right], cols=2, cols_t=1, gap=gap, ai='start')


def number(n):
    return H(f'{n:02d}', 'p', INK, M(12, 800, 16, 1), name='Number', w='auto', cls='bb-card-num')


def photo(key, h=220):
    """Image widget – alt text is the Media Library alt of that image (edit it there)."""
    return IMG(key, w=pct(100), h=h, fit='cover', radius=16, name='Image')


# ================================================================ 01 · HERO
# Hero copy from the doc, laid out like a designer would: one lead paragraph beside the H1, the "how we work" paragraphs in a
# frosted card on the right (stacked with the Google rating), so the hero stays balanced instead of a wall of text.
HERO_LEAD = ('Busy Bee Auto Repair &amp; Tire Shop is a family-owned automotive repair shop located at 324 41 Ave NE, Calgary, Alberta, '
             'near Deerfoot Trail. We provide professional car repair and maintenance services for domestic, Asian and European '
             'vehicles, including cars, SUVs and light trucks.')
HERO_CARD = P('Whether your vehicle needs an oil change, brake inspection, tire replacement, engine repair or computer diagnostics, our '
              'mechanics work to identify the underlying problem before recommending a repair. We explain our findings, provide a repair '
              'estimate and wait for your approval before starting any work.',
              'From routine vehicle maintenance to more complex mechanical problems, our goal is to make auto repair straightforward, '
              'transparent and convenient for Calgary drivers.')
HERO_TRUST = [('star', '4.8-Star Google Rating from 376 Reviews'), ('badge-check', 'Family-Owned Automotive Repair Shop'),
              ('calendar-check', 'Walk-Ins Welcome'), ('clock-3', 'Monday to Friday, 9 AM – 6 PM'),
              ('shield-check', 'Parts and Labour Warranty on Most Repairs')]


def hero():
    glass = C('How we work (glass card)', [
        C('Label', [ICON('clipboard-check', 18, color=INK, bg=BEE, box=36, radius=10, name='Icon', w='auto'),
                    H('Diagnosis first · Estimate before work', 'p', YEL, S(11, 800, 16, 1.4, 'uppercase'), name='Label')],
          d='row', ai='center', gap=10),
        T(HERO_CARD, PAPER, S(14.5, 400, 24), name='Card text', cls='bb-rich'),
    ], gap=14, pad=(22, 22), radius=20, cls='bb-hero-glass')
    aside = C('Hero side', [old.google_card(), glass], gap=14, w=pct(100))
    h = svc.hero(
        h1='Car Mechanic in Calgary for Reliable Auto Repair – All Makes &amp; Models',
        intro=HERO_LEAD,
        eyebrow='Family-Owned Auto Repair Shop | All Makes &amp; Models | NE Calgary',
        slides=[('busy-bee-auto-repair-storefront-calgary', 'Busy Bee Auto Repair & Tire Shop storefront at 324 41 Ave NE, Calgary'),
                ('busy-bee-auto-repair-calgary-workshop-hero', ''), ('busy-bee-service-bays-calgary', '')],
        labels=('Our shop', 'Workshop', 'Service bays'),
        actions=[svc.yellow_btn('Book an Appointment', BOOK, ic='calendar-days', name='Button · Book an Appointment'),
                 BTN('Call ' + PHONE, TEL, S(13, 800, 19.5), color=PAPER, bg='rgba(0,0,0,0)', ic='phone', ic_pos='before', ic_size=16,
                     pad=(14, 22), radius=6, border=(1, 'rgba(255,255,255,0.5)'), hover_bg=PAPER, hover_color=INK,
                     name='Button · Call'),
                 BTN('Chat on WhatsApp', WHATSAPP, S(13, 750, 16.9), color=PAPER, bg='#0E7A45', ic='whatsapp', ic_pos='before',
                     ic_size=22, ic_gap=9, pad=(12, 19), radius=30, border=(1, '#0E7A45'), hover_bg='#096D3C', hover_color=PAPER,
                     name='Button · WhatsApp', cls='bb-wa')],
        aside=aside, trust=HERO_TRUST)
    h['settings']['_title'] = '01 · Hero'
    h['settings']['_element_id'] = 'top'

    def tune(els):  # the doc's H1 is long → a size that fits ~3 lines; intro paragraphs get normal paragraph spacing
        for e in els:
            st = e.get('settings', {})
            if e.get('widgetType') == 'heading' and st.get('header_size') == 'h1':
                st['typography_font_size'] = cu('clamp(32px, 3.7vw, 54px)')
                st['_title'] = 'Heading (H1)'
            if e.get('widgetType') == 'heading' and st.get('_title') == 'Eyebrow':
                st['typography_text_transform'] = 'uppercase'
            if e.get('widgetType') == 'text-editor' and st.get('_title') == 'Text':
                st['_css_classes'] = (st.get('_css_classes', '') + ' bb-rich bb-hero-lead').strip()
                st['_title'] = 'Lead paragraph'
            if st.get('_title') == 'Layout':  # wider right column for the glass card
                st['grid_columns_grid'] = cu('minmax(0, 1fr) 380px')
                st['grid_columns_grid_tablet'] = cu('1fr')
                st['grid_columns_grid_mobile'] = cu('1fr')
            tune(e.get('elements', []))
    tune([h])
    return h


# ================================================================ 02 · SERVICES
SERVICES = [  # (image, title, html, cta label, cta link)
    ('mobil-1-synthetic-oil-change-calgary', 'Oil Change Service', P(
        'Regular oil changes help protect engine components, reduce friction and support reliable engine performance. We offer Mobil 1 '
        'synthetic oil changes starting from $75.',
        "Our oil change service includes the appropriate oil and filter service for your vehicle, along with a free vehicle inspection. "
        "Our team can also help you understand the recommended oil grade and maintenance interval in your owner's manual."),
     'Explore Oil Change Services', SVC_URL['oil']),
    ('brake-repair-calgary', 'Brake Repair and Inspection', P(
        'Your braking system plays an essential role in vehicle safety. If you hear squealing, grinding or notice vibration when braking, '
        'it may indicate worn or damaged components.', 'Our brake services include:') + UL(
        'Brake pad inspection and replacement', 'Brake rotor inspection and replacement', 'Brake caliper servicing', 'Brake fluid service',
        'Brake noise and vibration diagnosis') + P(
        'We inspect the relevant braking components and explain what needs attention before recommending repairs.'),
     'Explore Brake Repair', SVC_URL['brakes']),
    ('winter-tire-change-calgary', 'Tire Shop and Wheel Alignment', P(
        'Tires affect traction, handling, braking and overall driving comfort. Busy Bee provides tire-related services for Calgary '
        'drivers throughout the year.', 'Our tire services include:') + UL(
        'New and used tire options', 'Seasonal tire changeovers', 'Tire puncture repair for eligible tires up to 16 inches',
        'Tire balancing', 'Tire rotation', 'Wheel alignment') + P(
        'We also help identify uneven tire wear, pressure issues and alignment concerns that may affect tire life.',
        "Tire repairs are available from $84 for eligible tires up to 16 inches. Final suitability depends on the tire's condition and "
        "damage."),
     'Explore Tire Services', SVC_URL['tires']),
    ('engine-repair-audi-calgary', 'Engine Repair and Diagnostics', P(
        'Engine problems can affect fuel efficiency, performance and reliability. A check engine light, unusual engine noise, misfiring '
        'or visible oil leaks may indicate an underlying mechanical issue.', 'Our engine-related services include:') + UL(
        'Check engine light diagnosis', 'Engine misfire investigation', 'Oil leak inspection', 'Spark plug replacement',
        'Timing belt service', 'Engine performance diagnosis') + P(
        "We investigate the symptoms and recommend repairs based on the vehicle's condition rather than replacing parts without proper "
        "diagnosis."),
     'Explore Engine Repair', SVC_URL['engine']),
    ('computer-diagnostics-calgary', 'Electrical and Computer Diagnostics', P(
        'Modern vehicles use electronic control modules, sensors and electrical circuits to manage many operating systems. An electrical '
        'fault can cause warning lights, starting difficulties or intermittent performance problems.',
        'Our diagnostic services help investigate:') + UL(
        'Dashboard warning lights', 'Sensor-related faults', 'Electrical wiring issues', 'Starter problems', 'Charging system faults',
        'Intermittent electrical problems') + P(
        'Using professional diagnostic equipment, our mechanics investigate available fault codes and related symptoms to help identify '
        'the source of the problem.'),
     'Book a Diagnostic Inspection', BOOK),
    ('battery-alternator-service-calgary', 'Battery and Alternator Services', P(
        "A weak battery or charging-system fault can leave your vehicle unable to start, particularly during Calgary's colder months.",
        'Busy Bee offers a free battery test and charging-system check to help identify potential battery and alternator problems.',
        'Our team can inspect battery condition, starting performance and charging-system operation. If replacement is needed, we '
        'explain the available options and provide a separate estimate.'),
     'Explore Battery Services', SVC_URL['battery']),
    ('pickup-truck-repair-calgary', 'Suspension and Steering Repair', P(
        'Your suspension and steering systems influence handling, stability, comfort and tire wear.',
        'If your vehicle clunks over bumps, pulls to one side or feels unstable while driving, an inspection can help identify worn '
        'components.', 'Our suspension and steering services cover:') + UL(
        'Shock absorbers', 'Struts', 'Ball joints', 'Tie rods', 'Wheel bearings', 'Steering-related concerns') + P(
        'We assess the relevant components and explain the repairs needed to restore proper vehicle handling.'),
     'Explore Suspension Services', SVC_URL['suspension']),
    ('busy-bee-repair-bay-calgary', 'Transmission Repair and Diagnosis', P(
        'Transmission problems can affect how smoothly your vehicle accelerates, changes gears and responds to driving conditions.',
        'Common warning signs include delayed engagement, slipping, harsh shifts and unusual transmission noises.',
        'Our mechanics investigate transmission-related concerns, including fluid condition, shifting symptoms and possible mechanical '
        'faults. Recommended fluid services and repairs depend on the vehicle and diagnosis.'),
     'Contact Us for Transmission Service', SVC_URL['transmission']),
    ('bmw-repair-calgary', 'Radiator and Cooling System Repair', P(
        'The cooling system regulates engine temperature and helps prevent overheating. A coolant leak, faulty thermostat or damaged '
        'radiator can affect engine operation.', 'Our cooling system services include:') + UL(
        'Radiator inspection and repair', 'Water pump replacement', 'Thermostat service', 'Coolant leak diagnosis', 'Coolant flushes',
        'Cooling system inspections') + P(
        'If your temperature gauge rises unusually or you notice coolant leaking, arrange an inspection promptly. Continuing to drive an '
        'overheating vehicle can cause serious engine damage.'),
     'Explore Radiator Repair', SVC_URL['cooling']),
    ('busy-bee-service-bays-calgary', 'Car Maintenance and Scheduled Servicing', P(
        'Preventive maintenance helps identify developing problems before they become more expensive repairs.',
        'Our car maintenance services can include:') + UL(
        'Scheduled maintenance', 'Fluid inspections', 'Filter replacement', 'Spark plug servicing', 'General vehicle inspections',
        'Seasonal maintenance checks') + P(
        "Maintenance requirements vary by vehicle, mileage, age and driving conditions. We recommend following the manufacturer's service "
        "schedule."),
     'Explore Car Maintenance', SVC_URL['maintenance']),
]


# Tab label + icon per service (the long doc title is the H3 inside each panel)
SERVICE_TABS = ['Oil Change', 'Brakes', 'Tires & Alignment', 'Engine', 'Electrical & Diagnostics', 'Battery & Alternator',
                'Suspension & Steering', 'Transmission', 'Radiator & Cooling', 'Car Maintenance']
SERVICE_ICONS = ['droplets', 'disc-3', 'circle-dashed', 'settings-2', 'scan-search', 'battery-charging', 'waves', 'cog', 'thermometer',
                 'clipboard-check']


def tabs(name, items, cls, vertical=True):
    """Native Elementor Nested Tabs.  items = [(tab label, icon or None, panel container)].
    Editing: click a tab in the editor, edit its panel like any container; add/rename tabs in the widget's Content tab.
    Below 768px the tabs turn into an accordion (Elementor's own breakpoint setting)."""
    rep, kids = [], []
    for label, ic, panel in items:
        it = {'_id': uid(), 'tab_title': label}
        if ic:
            it['tab_icon'] = icon(ic)
            it['tab_icon_active'] = icon(ic)
        rep.append(it)
        panel['isInner'] = True
        panel['settings']['_title'] = f'Tab panel · {label}'
        kids.append(panel)
    return {'id': uid(), 'elType': 'widget', 'widgetType': 'nested-tabs', 'elements': kids, 'settings': {
        '_title': name, 'tabs': rep, 'tabs_direction': 'inline-start' if vertical else 'block-start',
        'tabs_justify_horizontal': 'start', 'tabs_justify_vertical': 'start', 'breakpoint_selector': 'mobile',
        '_css_classes': cls}}


HOME_TAB_PHOTO = ['oil', 'brakes', 'tires', 'engine', 'electrical', 'battery', 'suspension', 'transmission', 'cooling', 'maintenance']


def service_panel(n, img, title, html, cta, href):
    from photo_plan import PLAN
    img = PLAN[HOME_TAB_PHOTO[n - 1]]['home']
    return C('Panel', [
        C('Photo', [IMG(img, w=pct(100), h=cu('100%'), fit='cover', radius=18, name='Image')], minh=360, minh_tablet=300,
          minh_mobile=220, cls='bb-tab-photo bb-photo-fill'),
        C('Details', [
            C('Title row', [number(n), h3(title, size=22)], d='row', ai='center', gap=12),
            text(html, size=15, mar=(6, 0, 0, 0)),
            buttons(btn_yellow(cta, href), mar=(8, 0, 0, 0)),
        ], gap=10, jc='center', cls='bb-tab-details'),
    ], grid='0.92fr 1.08fr', grid_tablet='1fr', grid_mobile='1fr', rows='1fr', rows_tablet='auto', rows_mobile='auto', gap=34,
        gap_mobile=18, pad=18, pad_mobile=14, bg=PAPER, radius=24, border=(1, ink(0.08)),
        shadow=shadow(0, 30, 60, -40, 'rgba(26,32,36,0.45)'), cls='bb-tab-panel')


def services():
    closing = C('Closing call to action', [
        C('Text', [h3('Not sure which service your vehicle needs?', PAPER, size=22),
                   text(P('Tell us what you are experiencing. Our mechanics can inspect the issue, explain the findings and provide a repair '
                          'estimate before work begins.',
                          f'Call {A(PHONE, TEL)} to speak with Busy Bee Auto Repair.'), wht(0.78), mar=(10, 0, 0, 0))],
          cls='bb-dark-text'),
        buttons(btn_yellow('Call ' + PHONE, TEL, ic='phone', ic_pos='before'), btn_light('Book an Appointment', BOOK, ic='calendar-days'),
                mar=(0, 0, 0, 0)),
    ], gap=22, pad=(34, 38), pad_mobile=24, bg=INK, radius=22, mar=(32, 0, 0, 0), cls='bb-glow-card')
    items = [(SERVICE_TABS[i - 1], SERVICE_ICONS[i - 1], service_panel(i, *s)) for i, s in enumerate(SERVICES, 1)]
    return section('02 · Services', [
        head('Services · NE Calgary', 'Complete Auto Repair Services at Our Calgary Auto Shop', P(
            'Finding a reliable auto shop in Calgary means having access to the right services when your vehicle needs attention. Busy Bee '
            'Auto Repair provides a range of automotive repair and maintenance solutions under one roof.',
            'Our mechanics inspect vehicle components, investigate reported symptoms and explain the recommended work so you can make an '
            'informed decision.')),
        tabs('Services (tabs – edit each panel)', items, 'bb-svc-tabs'),
        closing,
    ], 'services', bg=LIGHT_BG)


# ================================================================ 03 · MAKES WE SERVICE
MAKE_GROUPS = [
    ('European', 'European Vehicle Repair',
     P('We provide mechanical service and diagnostic support for European vehicle brands, including:'),
     ['Audi', 'BMW', 'Mercedes-Benz', 'Porsche', 'Volkswagen', 'Volvo', 'Land Rover'],
     P('European vehicles can have manufacturer-specific maintenance requirements and electronic systems. Our mechanics use professional '
       'diagnostic equipment to investigate vehicle faults and determine the appropriate repair approach.',
       'When a vehicle requires specific components, dealer-sourced parts can be arranged where necessary.'),
     [('audi-logo', 'Audi'), ('bmw-logo', 'BMW'), ('mercedes-benz-logo', 'Mercedes-Benz'), ('porsche-logo', 'Porsche')],
     'mercedes-glk-service-calgary'),
    ('Domestic', 'Domestic Vehicle Repair',
     P('We also work on a range of North American vehicle brands, including:'),
     ['Ford', 'GMC', 'Chevrolet', 'Dodge', 'RAM'],
     P('From routine maintenance to mechanical inspections, our team can help address common vehicle repair requirements.'),
     [('ford-logo', 'Ford'), ('gmc-logo', 'GMC'), ('dodge-logo', 'Dodge')],
     'ford-f150-service-calgary'),
    ('Asian', 'Asian Vehicle Repair',
     P('Our automotive services also cover popular Asian manufacturers, including:'),
     ['Toyota', 'Honda', 'Hyundai', 'Kia', 'Nissan', 'Subaru'],
     P('Whether you drive a daily commuter, family SUV or light truck, contact our team to confirm service availability for your '
       'particular model.'),
     [('toyota-logo', 'Toyota'), ('hyundai-logo', 'Hyundai')],
     'mechanic-honda-on-lift-calgary'),
]


def make_panel(label, title, intro, makes, outro, logos, img):
    logo_row = C('Logos', [IMG(k, w=pct(100), h=40, fit='contain', name=f'Logo · {n}') for k, n in logos],
                 grid=f'repeat({len(logos)}, minmax(0, 1fr))', grid_mobile='repeat(2, minmax(0, 1fr))', rows='auto', rows_mobile='auto',
                 gap=18, ai='center', pad=(18, 22), bg=PAPER, radius=16, border=(1, ink(0.08)))
    return C('Panel', [
        C('Copy', [h3(title, size=22), text(intro, size=15, mar=(6, 0, 0, 0)),
                   T(UL(*makes), INK, M(14, 700, 20), name='Brand chips (bullet list)', cls='bb-rich bb-chips'),
                   text(outro, size=15), logo_row], gap=12),
        C('Photo', [IMG(img, w=pct(100), h=cu('100%'), fit='cover', radius=18, name='Image')], minh=360, minh_tablet=260,
          minh_mobile=200, cls='bb-tab-photo'),
    ], grid='1.15fr 0.85fr', grid_tablet='1fr', grid_mobile='1fr', rows='auto', rows_tablet='auto', rows_mobile='auto', gap=34,
        gap_mobile=18, pad=26, pad_mobile=16, bg=SOFT_BG, radius=24, border=(1, ink(0.06)), cls='bb-tab-panel')


def brands():
    items = [(f'{g[0]} vehicles', 'car-front', make_panel(*g)) for g in MAKE_GROUPS]
    return section('03 · Makes we service', [
        head('Domestic, Asian & European', 'European Car Repair in Calgary and Service for All Major Makes', P(
            "Different vehicle manufacturers use different engine designs, electronic systems, components and maintenance schedules. "
            "Choosing a mechanic familiar with your vehicle's requirements is important when arranging repairs.",
            'Busy Bee Auto Repair works with domestic, Asian and European vehicles, including a range of cars, SUVs and light trucks.')),
        tabs('Vehicle makes (tabs – edit each panel)', items, 'bb-make-tabs', vertical=False),
        buttons(btn_dark(f"Call {PHONE} to Confirm Your Vehicle's Service Requirements", TEL), mar=(28, 0, 0, 0), center=True),
    ], 'makes', bg=PAPER)


# ================================================================ 05 · WHY BUSY BEE
REASONS = [
    ('clipboard-check', 'Diagnosis Before Parts Replacement',
     P('Replacing components without investigating the actual cause can lead to unnecessary expenses. Our approach is to examine the '
       'reported symptoms, investigate the relevant systems and explain the findings before recommending parts or repairs.')),
    ('scan-search', 'Estimates Before Repair Work',
     P('We believe customers should understand the expected cost before approving a repair. Our team explains the recommended work and '
       'provides an estimate. Additional work should be discussed and approved before proceeding.')),
    ('shield-check', 'Parts and Labour Warranty',
     P('Most repairs include a parts and labour warranty, subject to the terms of the specific job and parts used. We explain the '
       'applicable warranty coverage so customers understand what is included.')),
    ('wrench', 'Parts Sourced for Your Vehicle',
     P('The correct parts matter for fitment, compatibility and reliable operation. We source automotive parts through suppliers such as '
       'NAPA, Lordco, PartSource and Auto Value. Dealer-sourced parts can also be arranged when required.')),
    ('star', 'Customer Feedback and Reputation',
     P('Customer experiences are an important part of choosing a local mechanic. Busy Bee has a reported Google rating of 4.8 stars from '
       '376 reviews. Customers have highlighted their experiences with pricing, communication and service turnaround.')),
]


def why():
    cards = []
    for ic, title, html in REASONS:
        kids = [ICON(ic, 22, color=INK, bg=BEE, box=48, radius=14, name='Icon', w='auto'), h3(title, size=18), text(html, size=15)]
        if title.startswith('Customer'):
            kids.append(btn_link('View Busy Bee Auto Repair on Google', REVIEWS, name='Link · Google profile'))
        cards.append(card(f'Reason · {title}', kids))
    return section('05 · Why Busy Bee', [
        head('Why Busy Bee', 'Why Calgary Drivers Choose Busy Bee as Their Local Mechanic', P(
            'Choosing an auto repair shop involves more than finding someone who can replace a damaged component. Drivers want clear '
            'communication, accurate diagnosis, fair estimates and confidence in the work being performed.',
            'Busy Bee Auto Repair is a family-owned business serving Calgary drivers with a practical approach to automotive maintenance '
            'and repair.')),
        grid('Reason cards', cards, cols=3, cols_t=2),
    ], 'why', bg=SOFT_BG)


# ================================================================ 07 · PROCESS
STEPS = [
    ('Step 1: Book an Appointment or Visit Our Shop', P(
        'Contact us by phone, use the online booking option or visit our NE Calgary location during business hours.',
        "Tell us your vehicle's make, model, year and the symptoms you have noticed. This helps our team understand the reason for your "
        "visit.")),
    ('Step 2: Vehicle Inspection and Diagnosis', P(
        'Our mechanic reviews the reported concern and inspects the relevant vehicle components. Depending on the issue, this may involve '
        'a visual inspection, diagnostic scan or additional testing.')),
    ('Step 3: Review the Findings and Estimate', P(
        'We explain what we found, discuss the recommended repair and provide an estimate. You have the opportunity to review the proposed '
        'work and ask questions before approving it.')),
    ('Step 4: Repair and Final Communication', P(
        'Once approved, our team proceeds with the agreed work. After the repair, we explain what was completed, discuss any additional '
        'observations and provide relevant warranty information.')),
]


STEP_ICONS = ['calendar-days', 'scan-search', 'clipboard-check', 'badge-check']


def process():
    steps = []
    for i, (t, html) in enumerate(STEPS, 1):
        steps.append(C(f'Step {i}', [
            C('Marker', [ICON(STEP_ICONS[i - 1], 24, color=INK, bg=BEE, box=64, radius=PILL, name='Icon', w='auto')],
              d='row', ai='center', gap=14, cls='bb-tl-marker'),
            h3(t, PAPER, size=17, mar=(8, 0, 0, 0)),
            text(html, wht(0.74), size=15),
        ], gap=12, pad=(26, 24, 28, 24), radius=20, bg='rgba(255,255,255,0.04)', border=(1, 'rgba(255,255,255,0.09)'),
            cls='bb-tl-step bb-dark-text'))
    head_ = C('Section heading', [
        old.eyebrow_dot('The Busy Bee way', color=wht(0.75)),
        h2('How Auto Repair Works at Busy Bee in Calgary', PAPER, align='center'),
        text(P('We want customers to understand what happens after they bring their vehicle to our workshop. Our repair process focuses on '
               'communication, diagnosis and approval.'), wht(0.75), align='center', mar=(16, 0, 0, 0), name='Intro text'),
    ], w=cu('min(820px, 100%)'), mar=(0, 'auto', 48, 'auto'), mar_mobile=(0, 0, 30, 0), ai='center', cls='bb-dark-text')
    return section('07 · How it works', [
        head_,
        C('Timeline', steps, grid='repeat(4, minmax(0, 1fr))', grid_tablet='repeat(2, minmax(0, 1fr))', grid_mobile='1fr', rows='auto',
          rows_tablet='auto', rows_mobile='auto', gap=22, gap_mobile=16, cls='bb-timeline'),
        buttons(btn_yellow('Schedule Your Vehicle Inspection', BOOK), mar=(40, 0, 0, 0), center=True),
    ], 'process', bg=INK, cls='bb-process-dark')


# ================================================================ 08 · PRICING
PRICES = [('droplets', 'Mobil 1 Synthetic Oil Change', 'From $75', 'Includes free vehicle inspection'),
          ('circle-dashed', 'Tire Repair', '$84', 'Eligible tires up to 16 inches'),
          ('battery-charging', 'Battery Test', 'Free', 'Battery and charging-system check')]


def pricing():
    cards = [card(f'Price · {svc_}', [
        ICON(ic, 20, color=INK, bg=BEE, box=44, radius=PILL, name='Icon', w='auto'),
        h3(svc_, size=16),
        H(price, 'p', INK, M(36, 800, 1.1, tt='uppercase', size_m=30), name='Starting price'),
        text(P(detail), size=15),
    ], ai='center', cls='bb-price-card') for ic, svc_, price, detail in PRICES]
    for c_ in cards:
        for w_ in c_['elements']:
            if w_.get('widgetType') in ('heading', 'text-editor'):
                w_['settings']['align'] = 'center'
    factors = card('What determines the cost', [
        h3('What Determines the Cost of a Repair?'),
        text(P('Several factors influence the final repair estimate:') + UL(
            'Vehicle make, model and production year.', 'Type and severity of the mechanical issue.',
            'Parts availability and replacement requirements.', 'Labour involved in accessing and repairing the component.',
            'Additional testing required to confirm the underlying fault.') + P(
            'For example, a brake pad replacement may have a different cost from a complete brake service involving rotors and calipers.',
            'Similarly, a check engine light does not automatically mean an engine component needs replacing. The underlying fault must be '
            'investigated first.',
            'Our team explains the recommended work and estimated cost before you approve the repair.'), size=15),
        buttons(btn_yellow('Request a Repair Estimate', BOOK), mar=(6, 0, 0, 0)),
    ], bg=SOFT_BG, pad=(32, 34))
    return section('08 · Pricing', [
        head('Transparent pricing', 'Straightforward Pricing from Your Calgary Mechanic', P(
            "Repair costs vary according to the vehicle's make, model, year, parts requirements and condition. Some issues can be "
            "identified through an initial inspection, while others require additional diagnostic testing.",
            'Busy Bee aims to explain the expected costs before proceeding with repairs.')),
        h3('Published Service Prices', mar=(0, 0, 18, 0)),
        grid('Price cards', cards, cols=3, cols_t=3),
        text(P('Prices supplied by Busy Bee, last checked November 2026.'), ink(0.68), size=13, mar=(14, 0, 32, 0), name='Price note'),
        factors,
    ], 'pricing', bg=LIGHT_BG)


# ================================================================ 09 · WARNING SIGNS
SIGNS = [
    ('1. Check Engine Light', "A check engine light indicates that the vehicle's engine management system has detected a fault. A steady "
     "light should be investigated promptly. A flashing light can indicate a more serious misfire that may damage the catalytic converter. "
     "Reduce driving and arrange urgent professional assessment."),
    ('2. Squealing or Grinding Brakes', 'Brake squealing can indicate worn pads or other braking-system issues. Grinding may suggest that '
     'metal components are contacting each other. Have the braking system inspected rather than waiting for the noise to disappear.'),
    ('3. Vehicle Pulling to One Side', 'If your vehicle drifts or pulls while driving on a level road, possible causes include uneven tire '
     'pressure, alignment problems or a sticking brake component. An inspection can help distinguish between these issues.'),
    ('4. Slow Engine Cranking', 'A vehicle that takes longer than usual to start may have a weak battery, poor electrical connections or a '
     'charging-system problem. A battery and alternator test can help identify the cause.'),
    ('5. Engine Temperature Rising', 'An unusually high temperature reading can indicate coolant loss, restricted circulation, a thermostat '
     'problem or radiator trouble. Stop safely if the vehicle is overheating and do not open a hot cooling system.'),
    ('6. Unusual Transmission Behaviour', 'Delayed gear engagement, slipping or harsh shifting may indicate a transmission-related problem. '
     'Early diagnosis can help identify whether the issue involves fluid condition, electronic controls or mechanical components.'),
    ('7. Clunking Sounds Over Bumps', 'Knocking or clunking from underneath the vehicle can be associated with worn suspension components, '
     'ball joints, tie rods or other loose parts. These concerns should be inspected because they can affect handling and tire wear.'),
]


SIGN_ICONS = ['triangle-alert', 'disc-3', 'navigation', 'battery-charging', 'thermometer', 'cog', 'waves']


def signs():
    rows = []
    for (t, body), ic in zip(SIGNS, SIGN_ICONS):
        rows.append(C(f'Sign · {t[3:]}', [
            ICON(ic, 22, color=INK, bg=BEE, box=52, radius=16, name='Icon', w='auto'),
            C('Text', [h3(t, size=17), text(P(body), size=15, mar=(6, 0, 0, 0))], w='auto', grow=True, cls='bb-shrink'),
        ], d='row', ai='flex-start', gap=18, pad=(22, 24), pad_mobile=18, bg=PAPER, radius=18, border=(1, ink(0.08)),
            cls='bb-sign-row'))
    related = ' | '.join(A(t, SVC_URL[k]) for t, k in (('Brake Repair', 'brakes'), ('Engine Repair', 'engine'),
                                                         ('Battery Testing', 'battery'), ('Suspension Repair', 'suspension')))
    left = C('Intro (sticky)', [
        eyebrow('Helpful information'),
        h2('Seven Signs Your Vehicle Needs a Mechanic'),
        text(P('Vehicle problems often begin with small changes in sound, performance or handling. Recognizing these warning signs can help '
               'you arrange an inspection before the issue becomes more serious.'), mar=(16, 0, 0, 0)),
        C('Related services card', [
            ICON('wrench', 20, color=BEE, bg=INK, box=44, radius=PILL, name='Icon', w='auto'),
            text(P(f'<strong>Related services:</strong> {related}'), INK, size=15, name='Related services'),
        ], d='row', d_mobile='column', ai='center', ai_mobile='flex-start', gap=14, pad=(18, 20), bg=SOFT_BG, radius=18,
            mar=(24, 0, 0, 0)),
        buttons(btn_yellow('Book a Diagnostic Inspection', BOOK)),
    ], cls='bb-sticky-side')
    return section('09 · Warning signs', [split('Signs layout', left, C('Sign rows', rows, gap=12), gap=56)], 'warning-signs', bg=PAPER)


# ================================================================ 10 · WINTER
WINTER = [
    ('Check Battery Condition Before Cold Weather', P(
        "Low temperatures reduce a battery's available starting power. A battery that performs adequately in mild weather may struggle "
        "when temperatures fall.",
        'A battery and charging-system inspection can help identify a weak battery or alternator issue before it leaves you unable to '
        'start your vehicle.',
        'Busy Bee offers a free battery test to help Calgary drivers check their battery condition.')),
    ('Choose Tires Suitable for Winter Driving', P(
        'Winter tires use rubber compounds and tread designs intended to maintain grip in cold conditions. They can provide better traction '
        'on snow and ice than many all-season tires.',
        'Alberta does not generally require private passenger vehicles to use winter tires by law. However, selecting suitable tires for '
        'winter conditions is an important safety consideration.',
        'Many drivers consider changing to winter tires when temperatures consistently approach 7°C.',
        'Our tire shop provides seasonal tire changeovers, balancing, tire inspections and eligible tire repairs.')),
    ('Check Engine Oil and Other Fluids', P(
        "Cold weather affects fluid behaviour and vehicle starting performance. Follow your manufacturer's recommendations for engine oil "
        "grade and service intervals.",
        'Also check coolant condition, windshield washer fluid and other fluids specified in your maintenance schedule.')),
    ('Inspect Brakes and Tire Condition', P(
        'Snowy and icy roads require careful braking and handling. Have worn brake components and damaged tires inspected before winter '
        'driving conditions become severe.')),
    ('Keep Up With Scheduled Maintenance', P(
        'Regular inspections can identify developing issues with belts, hoses, lights, suspension and other vehicle systems.')),
]


WINTER_ICONS = ['battery-charging', 'snowflake', 'droplets', 'disc-3', 'calendar-check']


def winter():
    rows = []
    for i, ((t, html), ic) in enumerate(zip(WINTER, WINTER_ICONS), 1):
        rows.append(C(f'Winter tip · {t}', [
            C('Badge', [ICON(ic, 20, color=PAPER, bg=INK, box=48, radius=14, name='Icon', w='auto'),
                        H(f'{i:02d}', 'p', INK, M(12, 800, 16, 1), name='Number', w='auto', cls='bb-card-num')],
              d='column', ai='center', gap=10, w='auto'),
            C('Text', [h3(t, size=17), text(html, size=15, mar=(6, 0, 0, 0))], w='auto', grow=True, cls='bb-shrink'),
        ], d='row', ai='flex-start', gap=18, pad=(22, 24), pad_mobile=18, bg=PAPER, radius=18, border=(1, ink(0.08)),
            cls='bb-sign-row'))
    left = C('Winter photo (sticky)', [
        IMG('winter-tire-change-calgary', w=pct(100), h=440, fit='cover', radius=22, name='Image', cls='bb-winter-photo'),
        C('Resource card', [
            text(P('External resource: ' + A('Government of Alberta – Winter Driving', GOV_AB_WINTER, True)), INK, size=15,
                 name='External resource'),
            buttons(btn_yellow('Get Your Vehicle Ready for Winter', BOOK), mar=(4, 0, 0, 0)),
        ], gap=10, pad=(20, 22), bg=PAPER, radius=18, border=(1, ink(0.08)), mar=(14, 0, 0, 0)),
    ], cls='bb-sticky-side')
    return section('10 · Winter preparation', [
        head('Winter in Calgary', 'Preparing Your Vehicle for Calgary Winter', P(
            "Calgary's winter conditions can affect batteries, tires, fluids and vehicle handling. Preparing your vehicle before "
            "temperatures drop can help reduce unexpected problems during the colder months.")),
        split('Winter layout', left, C('Winter tips', rows, gap=12), gap=40),
    ], 'winter', bg=SOFT_BG)


# ================================================================ 11 · INDEPENDENT VS DEALERSHIP
def dealer():
    def side(name, ic, title, body, accent):
        return C(name, [
            ICON(ic, 24, color=INK if accent else PAPER, bg=BEE if accent else INK, box=58, radius=18, name='Icon', w='auto'),
            h3(title, size=19, mar=(6, 0, 0, 0)), text(P(body), size=15),
        ], gap=12, pad=(30, 30), pad_mobile=22, bg=PAPER, radius=22, border=(1, ink(0.08)),
            cls='bb-vs-card' + (' bb-vs-accent' if accent else ''))
    vs = C('Versus', [H('VS', 'p', BEE, M(16, 800, 16, 1), align='center', name='VS badge')], jc='center', ai='center', w=64, minh=64,
           bg=INK, radius=PILL, cls='bb-vs-badge')
    compare = C('Comparison', [
        side('Independent shops', 'wrench', 'Independent Auto Repair Shops',
             'Independent workshops can provide maintenance and repair for multiple vehicle makes. Customers may also benefit from direct '
             'communication with the service team and a wider choice of aftermarket or original-equipment parts.', True),
        vs,
        side('Dealerships', 'building-2', 'Dealership Service Departments',
             'Dealerships have manufacturer-specific service information and may be particularly useful for manufacturer recalls, certain '
             'warranty claims and specialized brand-specific repairs.', False),
    ], grid='minmax(0, 1fr) 64px minmax(0, 1fr)', grid_tablet='minmax(0, 1fr) 64px minmax(0, 1fr)', grid_mobile='1fr', rows='auto',
        rows_tablet='auto', rows_mobile='auto', gap=18, ai='center', cls='bb-vs')
    warranty = C('Factory warranty banner', [
        ICON('shield-check', 28, color=INK, bg=BEE, box=64, radius=20, name='Icon', w='auto'),
        C('Text', [
            h3('Does Independent Maintenance Affect Your Factory Warranty?', PAPER, size=20),
            text(P('In Canada, vehicle owners generally have the right to choose where they have routine maintenance performed. Using an '
                   'independent repair shop does not automatically void a factory warranty.',
                   "However, maintenance must follow the manufacturer's requirements, and warranty coverage can be affected by damage "
                   "caused by improper maintenance or unsuitable parts.",
                   "Keep your service records and receipts, and review your vehicle's warranty documentation.",
                   'Official resource: ' + A('Government of Canada – Consumer Information', GOV_CA_CONSUMER, True)), wht(0.78), size=15,
                 mar=(8, 0, 0, 0)),
        ], w='auto', grow=True, cls='bb-shrink bb-dark-text'),
    ], d='row', d_mobile='column', ai='flex-start', gap=24, pad=(34, 38), pad_mobile=24, bg=INK, radius=24, mar=(28, 0, 0, 0),
        cls='bb-glow-card')
    return section('11 · Independent shop vs dealership', [
        head('Good to know', 'Independent Auto Repair Shop vs Dealership: What Should You Choose?', P(
            'Both independent repair shops and vehicle dealerships can provide automotive maintenance and repair. The right choice depends '
            'on your vehicle, warranty requirements and the type of service needed.'), center=True),
        compare, warranty,
    ], 'independent-vs-dealership', bg=PAPER)


# ================================================================ 12 · FAQ
FAQS = [
    ('Where can I find a reliable mechanic in NE Calgary?', 'Busy Bee Auto Repair is located at 324 41 Ave NE, Calgary, AB T2E 2N3, near '
     'Deerfoot Trail. We provide automotive repair and maintenance services for domestic, Asian and European vehicles.'),
    ('What automotive services does Busy Bee Auto Repair offer?', 'We offer oil changes, brake repair, tire services, wheel alignment, '
     'engine repair, computer diagnostics, battery testing, suspension work, transmission services, radiator repair and scheduled vehicle '
     'maintenance.'),
    ('Do I need an appointment before visiting your Calgary auto shop?', 'No, walk-ins are welcome Monday to Friday, from 9 AM to 6 PM. '
     'However, booking ahead is recommended during busy periods, particularly winter tire season.'),
    ('How much does a mechanic charge in Calgary?', 'The cost depends on the vehicle and the type of repair required. Busy Bee offers '
     'Mobil 1 synthetic oil changes from $75, eligible tire repairs for $84 and free battery testing. Other repairs are quoted according to '
     'the inspection and parts required.'),
    ('How much does a car diagnostic service cost?', 'The diagnostic fee depends on the issue and the testing required. Contact Busy Bee '
     'for an upfront quote before diagnostic work begins. Our team explains the findings and provides a separate repair estimate.'),
    ('Do you provide European car repair in Calgary?', 'Yes. Busy Bee works on European vehicle brands including Audi, BMW, Mercedes-Benz, '
     'Porsche, Volkswagen, Volvo and Land Rover. Contact our workshop to confirm the service requirements for your specific model.'),
    ('Do you repair domestic and Asian vehicles?', 'Yes. Our workshop services a range of domestic and Asian vehicles, including Ford, GMC, '
     'Chevrolet, Toyota, Honda, Hyundai, Kia, Nissan and Subaru.'),
    ('Does Busy Bee provide a warranty on repairs?', 'Most repairs include a parts and labour warranty. The applicable coverage depends on '
     'the work performed and the parts used. Ask our team about the specific warranty terms for your repair.'),
    ('Is the battery test at Busy Bee really free?', 'Yes. Busy Bee offers a free battery test and charging-system check. If a replacement '
     'is recommended, we provide a separate estimate for your approval.'),
    ('Do I need winter tires in Calgary?', 'Winter tires are not generally mandatory for private passenger vehicles in Alberta. However, '
     'they are recommended for improved traction in cold, snowy and icy conditions. Many drivers consider switching when temperatures '
     'consistently approach 7°C.'),
    ('How often should I change my engine oil?', "Follow the oil-change interval specified in your owner's manual or vehicle maintenance "
     "system. Driving conditions, short trips, cold starts and frequent towing can affect the recommended interval."),
    ('What should I do if my check engine light comes on?', 'Arrange a diagnostic inspection to identify the stored fault codes and '
     'investigate the underlying problem. If the light flashes, reduce driving and seek urgent professional assistance because a serious '
     'misfire may damage the catalytic converter.'),
    ('Can I get my tires repaired at Busy Bee?', 'Yes. Busy Bee offers eligible tire puncture repairs for tires up to 16 inches for $84. '
     'Repair suitability depends on the puncture location, tire construction and overall condition.'),
    ('Where is Busy Bee Auto Repair located in Calgary?', 'Busy Bee Auto Repair is located at 324 41 Ave NE, Calgary, Alberta, T2E 2N3, near '
     'Deerfoot Trail. You can call (403) 930-5888 for directions and appointment information.'),
    ('What are your opening hours?', 'Busy Bee Auto Repair is open Monday to Friday, 9 AM to 6 PM. The workshop is closed on Saturday and '
     'Sunday.'),
]


def faq():
    left = C('FAQ intro', [
        eyebrow('Questions, answered'),
        H('Frequently Asked Questions About Busy Bee Auto Repair', 'h2', INK, M(36, 800, 1.08, tt='uppercase', size_m=26),
          mar=(12, 0, 0, 0), name='Heading (H2)'),
        text(P("If you have a different question, call the shop and we'll help you plan the next step."), mar=(16, 0, 0, 0)),
        buttons(btn_yellow(PHONE, TEL, ic='phone', ic_pos='before')),
    ], cls='bb-sticky-side')
    acc = W('accordion', 'FAQ (edit questions here)', tabs=[{'_id': uid(), 'tab_title': q, 'tab_content': f'<p>{a}</p>'} for q, a in FAQS],
            selected_icon=icon('plus'), selected_active_icon=icon('minus'), icon_align='right', title_html_tag='h3', faq_schema='yes',
            border_width=px(0), title_color=INK, tab_active_color=INK, icon_color=INK, icon_active_color=INK,
            title_padding=dims(20, 22), content_padding=dims(0, 22, 22, 22), content_color=ink(0.7),
            **{('title_' + k): v for k, v in M(16, 800, 24, tt='uppercase', size_m=15, lh_m=22).items()},
            **{('content_' + k): v for k, v in M(15, 400, 26).items()}, cls='bb-faq bb-faq-cards')
    return section('12 · FAQ', [split('FAQ layout', left, C('Questions', [acc]))], 'faq', bg=LIGHT_BG)


# ================================================================ 13 · LOCATION
def location():
    left = C('Location text', [
        eyebrow('Find us'),
        h2('Visit Busy Bee Auto Repair in NE Calgary'),
        text(P('Looking for a car mechanic near Deerfoot Trail or an auto repair shop in Northeast Calgary? Busy Bee Auto Repair is '
               'conveniently located at 324 41 Ave NE, Calgary, AB T2E 2N3.',
               'Our location provides access for drivers travelling from different parts of Calgary who need vehicle maintenance, '
               'diagnostics or mechanical repairs.',
               'We welcome customers from nearby communities and surrounding areas, including:') +
             UL('Renfrew', 'Bridgeland', 'Mayland Heights', 'Marlborough', 'Downtown Calgary', 'Airdrie') +
             P('If you are travelling from outside NE Calgary, contact us before your visit to confirm the service you need and arrange a '
               'suitable time.'), mar=(16, 0, 0, 0)),
        card('Contact details', [
            h3('Contact Busy Bee Auto Repair', size=18),
            text(P('<strong>Business Name:</strong> Busy Bee Auto Repair &amp; Tire Shop<br>'
                   f'<strong>Address:</strong> {A("324 41 Ave NE, Calgary, AB T2E 2N3, Canada", MAPS, True)}<br>'
                   f'<strong>Phone:</strong> {A(PHONE, TEL)}<br>'
                   f'<strong>Additional Phone:</strong> {A(PHONE2, TEL2)}<br>'
                   f'<strong>Email:</strong> {A(EMAIL, "mailto:" + EMAIL)}',
                   '<strong>Opening Hours:</strong><br>Monday to Friday: 9 AM – 6 PM<br>Saturday: Closed<br>Sunday: Closed'), size=15),
        ], mar=(24, 0, 0, 0), bg=SOFT_BG),
        buttons(btn_yellow('Get Directions', MAPS, ic='navigation', ic_pos='before', name='Button · Get Directions'),
                btn_dark('Call Now', TEL), btn_light('Book an Appointment', BOOK, ic='calendar-days'),
                BTN('WhatsApp Us', WHATSAPP, M(14, 700, 20), color=PAPER, bg='#0E7A45', ic='whatsapp', ic_pos='before', ic_size=18,
                    pad=(14, 22), radius=PILL, border=(1, '#0E7A45'), hover_bg='#096D3C', hover_color=PAPER, name='Button · WhatsApp',
                    cls='bb-wa')),
    ])
    gmap = W('google_maps', 'Google map', address='Busy Bee Auto Repair, 324 41 Ave NE, Calgary, AB T2E 2N3', zoom={'unit': 'px', 'size': 15},
             height=px(620), height_tablet=px(420), height_mobile=px(320), cls='bb-sm-map')
    return section('13 · Location', [split('Location layout', left, C('Map', [gmap], cls='bb-sticky-side'))],
                   'visit', bg=PAPER)


# ================================================================ 14 · FINAL CTA + BOOKING
def final_cta():
    intro = C('Final call to action', [
        eyebrow('Book your visit'),
        h2('Need a Trusted Mechanic in Calgary?'),
        text(P('Whether your vehicle needs routine maintenance, brake repairs, a new set of tires or help diagnosing an unexpected problem, '
               'Busy Bee Auto Repair is ready to help.',
               "Visit our NE Calgary workshop to discuss your vehicle's needs. Our team will explain the inspection findings, recommend "
               "suitable repairs and provide an estimate before starting the work.",
               'You stay informed throughout the process and decide which repairs to approve.',
               f'Call {A(PHONE, TEL)} today or visit Busy Bee Auto Repair at 324 41 Ave NE, Calgary.'), mar=(16, 0, 0, 0)),
        buttons(btn_yellow('Book Your Appointment Today', BOOK, ic='calendar-days', ic_pos='before'),
                btn_dark('Call Our Auto Repair Shop', TEL)),
    ], w=cu('min(820px, 100%)'), mar=(0, 0, 40, 0))
    return section('14 · Book your appointment', [intro, old.booking_card(shadow=shadow(0, 24, 60, -30, 'rgba(23,23,23,0.6)'))],
                   'book', bg=SOFT_BG)


# ================================================================ PAGE
def build():
    el.seed('home-v2')
    body = [hero(), C('Spacer below hero', [], minh=40, minh_mobile=32), tpl('suppliers'), services(), brands(), old.checker(), why(), tpl('gallery'), tpl('reviews'), process(), pricing(), signs(),
            winter(), dealer(), faq(), location(), final_cta()]
    # Navigator labels for the reused blocks
    for b, name in ((body[2], '— Parts suppliers (global block, edit in Templates)'), (body[5], '04 · Symptom checker (tool, no SEO text)'),
                    (body[7], '06 · Google reviews (global block, edit in Templates)')):
        b['settings']['_title'] = name
    return el.book_popup(body, json.load(open('ids.json'))['popup_book'])


SEO = {'seo_title': 'Mechanic Calgary | Auto Repair & Car Mechanic | Busy Bee',
       'meta_description': 'Looking for a mechanic in Calgary? Busy Bee offers auto repair, brake service, tires and diagnostics for all makes. '
                           'Family-owned shop in NE Calgary.'}

if __name__ == '__main__':
    ids = json.load(open('ids.json'))
    pid = ids['home']
    cur = wp.get(f'wp/v2/pages/{pid}?context=edit&_fields=modified_gmt')
    last = ids.get('home_v2_deployed_modified')
    if last and cur['modified_gmt'] != last and '--force' not in sys.argv:
        raise SystemExit(f'STOP: the home page was edited in WordPress after the last deploy ({cur["modified_gmt"]} ≠ {last}).\n'
                         'Those are the SEO team\'s edits – make changes in Elementor, or rerun with --force to overwrite them.')
    el.save('pages', pid, build(), page_settings=old.PAGE_SETTINGS, extra={'template': 'elementor_header_footer'})
    el.regen(pid)
    # Elementor enqueues a widget's stylesheet only when the page's saved asset list (written by the editor's Save button) names it.
    # Pages saved over the API never get nested-tabs on that list, so load Elementor's own (breakpoint-aware) tabs CSS here.
    code = ('<!-- Busy Bee – home page: Elementor Nested Tabs stylesheet (the Services and Makes tabs). Harmless if Elementor also '
            'loads it after an editor save. -->\n'
            '<link rel="stylesheet" id="bb-nested-tabs-css" href="/wp-content/uploads/elementor/css/custom-widget-nested-tabs.min.css">')
    body = {'title': 'Busy Bee – Home: tabs stylesheet', 'status': 'publish',
            'meta': {'_elementor_location': 'elementor_head', '_elementor_priority': 5, '_elementor_code': code}}
    d = wp.post(f"wp/v2/elementor_snippet/{ids['snippet_home_tabs']}", body) if 'snippet_home_tabs' in ids else \
        wp.post('wp/v2/elementor_snippet', body)
    ids['snippet_home_tabs'] = d['id']
    wp.req('PUT', f'elementor/v1/site-editor/templates-conditions/{d["id"]}',
           {'conditions': [{'type': 'include', 'name': 'singular', 'sub_name': 'front_page', 'sub_id': ''}]})
    r = wp.mcp('yoast-seo/update-post-seo-data', {'post_id': pid, **SEO})
    print('yoast', r.get('success'))
    ids['home_v2_deployed_modified'] = wp.get(f'wp/v2/pages/{pid}?context=edit&_fields=modified_gmt')['modified_gmt']
    json.dump(ids, open('ids.json', 'w'), indent=1)
    print('home', pid, 'deployed')
