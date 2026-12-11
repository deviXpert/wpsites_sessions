"""Busy Bee home page v3 (Dec 2026): the ORIGINAL home design (build_home.py – vehicle-switcher hero, offers, brand grid,
'Why Busy Bee' bento, process stages, pricing cards …) carrying the new SEO copy from the homepage Google Doc
(1R66vb8XbbQoQSACrif-TZtnazaqw_mUvTmHRmpLWshc) and real Busy Bee photos (object-fit: cover everywhere).

Sections the old design never had (warning signs, dealer vs independent) are drawn in the same visual language.
Every block is a native Elementor container/heading/text/button/image/icon-list widget, so the SEO team can edit
headings (tag + text), paragraphs, images and alt text (Media Library) in Elementor.

Run: python3 build_home_v3.py [--force]   (refuses to overwrite edits made in WordPress since the last deploy unless --force)"""
import json
import sys

import el
import wp
from build_globals import tpl
import build_home as old
from build_home import (DK, eyebrow_dot, section_eyebrow, whatsapp_btn, google_card, vehicle_buttons, diag_block, abs_fill, filter_btn,
                        stage_book, stage_scan, stage_approval, stage_drive, form_field, popup_link, cta_chip)
from photo_plan import PLAN
from common import *
from el import uid

W1152 = cu('min(1152px, 100%)')
GOV_AB_WINTER = 'https://www.alberta.ca/safer-winter-highways'
GOV_CA_CONSUMER = 'https://ised-isde.canada.ca/site/office-consumer-affairs/en'


def walk(els):
    for e in els:
        yield e
        yield from walk(e.get('elements', []))


def P(*ps):
    return ''.join(f'<p>{p}</p>' for p in ps)


def UL(*items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def A(text, href, external=False):
    ext = ' target="_blank" rel="noopener"' if external else ''
    return f'<a href="{href}"{ext}>{text}</a>'


# ================================================================ HERO (old design, real photos, no hotspots)
HERO_SLIDES = [  # desktop: key, switcher label, alt
    ('busy-bee-auto-repair-storefront-calgary', 'Our shop', 'Busy Bee Auto Repair &amp; Tire Shop storefront at 324 41 Ave NE, Calgary'),
    ('ford-super-duty-repair-calgary', 'Pickup', 'Ford Super Duty pickup outside Busy Bee Auto Repair'),
    ('mercedes-on-lift-calgary', 'Mercedes', 'Mercedes-Benz raised on a lift with the hood open for service'),
    ('busy-bee-service-bays-wide-calgary', 'Service bays', 'Busy Bee Auto Repair service bays with vehicles on lifts'),
    ('mechanic-under-hood-calgary', 'At work', 'Mechanic working under the hood of a sedan at Busy Bee Auto Repair'),
]
MOBILE_SLIDES = [  # portrait-friendly photos for phones
    ('busy-bee-storefront-parking-calgary', 'Our shop', 'Our shop'),
    ('ford-f150-service-calgary', 'Pickup', 'Pickup truck'),
    ('mercedes-glk-service-calgary', 'Mercedes', 'Mercedes-Benz'),
    ('bmw-x7-service-calgary', 'BMW', 'BMW'),
    ('busy-bee-technician-workshop-calgary', 'At work', 'At work'),
]
HERO_EYEBROW = 'Family-owned auto repair shop <span aria-hidden="true">•</span> All makes &amp; models <span aria-hidden="true">•</span> NE Calgary'
HERO_P = ('Busy Bee Auto Repair &amp; Tire Shop is a family-owned automotive repair shop located at 324 41 Ave NE, Calgary, Alberta, '
          'near Deerfoot Trail. We provide professional car repair and maintenance services for domestic, Asian and European vehicles, '
          'including cars, SUVs and light trucks.')
HERO_P2 = ('Whether your vehicle needs an oil change, brake inspection, tire replacement, engine repair or computer diagnostics, our '
           'mechanics work to identify the underlying problem before recommending a repair. We explain our findings, provide a repair '
           'estimate and wait for your approval before starting any work.')
HERO_P3 = ('From routine vehicle maintenance to more complex mechanical problems, our goal is to make auto repair straightforward, '
           'transparent and convenient for Calgary drivers.')


def hero_badge(mobile=False):
    disc = C('Scan disc', [IMG('computer-diagnostics-indicator', w=18, name='Diagnostic indicator', alt='')],
             ai='center', jc='center', w=32, minh=32, bg=SOFT, radius=PILL, cls='bb-scan-glow')
    txt = H(HERO_EYEBROW, 'p', INK, M(11, 800, 11, 0.44, 'uppercase', size_m=9, lh_m=13), name='Eyebrow',
            cls='bb-nowrap' if not mobile else 'bb-wrap')
    return C('Badge', [disc, txt], d='row', ai='center', gap=10, w='auto', pad=(6, 16, 6, 6), bg=PAPER, radius=PILL,
             border=(1, ink(0.1)), shadow=shadow(0, 8, 22, -12, ink(0.55)), cls='bb-badge')


def h1(tag='h1', **kw):
    return H('Car mechanic in Calgary for <span class="bb-type" data-word="reliable">reliable</span> auto repair'
             '<span class="bb-h1-sub">– All makes &amp; models</span>', tag, PAPER,
             M(50, 800, 1.04, tt='uppercase', size_t=42, size_m=30), name='H1 – page title', mar=(24, 0, 0, 0), mar_mobile=(20, 0, 0, 0),
             w=680, w_tablet='full', cls='bb-h1', **kw)


def mini_card(name, ic, title, body, yellow):
    ibox = ICON(ic, 16, color=BEE if yellow else INK, bg=INK if yellow else SOFT, box=36, radius=10,
                border=None if yellow else (1, ink(0.1)), name='Icon', w='auto')
    return C(name, [ibox, H(title, 'p', INK, M(14, 800, 17.5, tt='uppercase'), mar=(12, 0, 0, 0), name='Title'),
                    T(f'<p>{body}</p>', INK if yellow else ink(0.7), M(12, 400, 16.5), mar=(8, 0, 0, 0), name='Text')],
             pad=16, bg=BEE if yellow else PAPER, radius=18, border=None if yellow else (1, ink(0.05)), shadow=SH_LG,
             w=cu('calc(50% - 6px)'))


def aside():
    return C('Trust indicators', [
        google_card(),
        C('Cards', [mini_card('Walk-ins', 'calendar-days', 'Walk-ins welcome', 'Monday to Friday<br>9 AM – 6 PM', True),
                    mini_card('Warranty', 'shield-check', 'Parts &amp; labour warranty', 'On most repairs', False)],
          d='row', gap=12, ai='stretch'),
    ], gap=12, cls='bb-aside')


def actions(mobile=False):
    if mobile:
        return C('Actions', [
            BTN('Book an Appointment', BOOK, S(14, 700, 20), color=PAPER, bg=INK, ic='calendar-days', ic_pos='before', ic_size=16,
                pad=(13, 16), radius=PILL, border=(1, INK), sh=SH_INK, name='Book an Appointment'),
            BTN('Call ' + PHONE, TEL, S(14, 500, 20), color=INK, bg=PAPER, ic='phone', ic_pos='before', ic_size=16, pad=(13, 16),
                radius=PILL, border=(1, ink(0.1)), sh=SH_SM, name='Call'),
            chat_wa(),
        ], d='column', ai='flex-start', gap=8, mar=(20, 0, 0, 0))
    return C('Actions', [
        BTN('Book an Appointment', BOOK, M(14, 700, 20), color=PAPER, bg=INK, ic='calendar-days', ic_pos='before', ic_gap=12,
            ic_size=16, radius=PILL, border=(1, INK), name='Book an Appointment', cls='bb-btn-disc bb-disc-bee bb-ring'),
        BTN('Call ' + PHONE, TEL, M(14, 700, 20), color=INK, bg=PAPER, ic='phone', ic_pos='before', ic_gap=12, ic_size=16,
            radius=PILL, border=(1, ink(0.1)), sh=SH_SM, name='Call', cls='bb-btn-disc bb-disc-ink'),
        chat_wa(),
    ], d='row', wrap='wrap', gap=12, mar=(24, 0, 0, 0))


def chat_wa():
    b = whatsapp_btn()
    b['settings']['text'] = 'Chat on WhatsApp'
    b['settings']['_title'] = 'Chat on WhatsApp'
    return b


def family(dark=True):
    return C('Family', [IMG('busy-bee-customer-avatars', w=75, h=36, fit='contain', alt='', name='Avatars'),
                        T('<p><strong>Family-owned in NE Calgary.</strong><br>Walk-ins welcome, every make and model.</p>',
                          PAPER if dark else INK, M(12, 400, 16.5), name='Text')], d='row', ai='center', gap=12,
             **({'mar': (20, 0, 0, 0)} if dark else {'pad': (8, 12), 'bg': wht(0.9), 'radius': PILL, 'mar': (0, 0, 20, 0)}))


def hero_desktop():
    slides = []
    for i, (key, label, alt) in enumerate(HERO_SLIDES):
        slides.append(abs_fill(f'Slide {i + 1} – {label}', [
            IMG(key, w=pct(100), h=cu('100%'), fit='cover', posn='center center', alt=alt if i == 0 else '', name='Photo',
                cls='bb-hero-photo')],
            z=0 if i == 0 else 10, ov=True,
            cls=('bb-slide bb-slide-1 is-active' if i == 0 else f'bb-slide bb-slide-n bb-slide-{i + 1}') + ' bb-real-slide',
            attrs={'data-slide': i}))
    left = C('Hero copy', [
        hero_badge(),
        h1(),
        T(f'<p>{HERO_P}</p>', wht(0.9), M(16, 400, 26), mar=(16, 0, 0, 0), w=560, w_tablet='full', name='Intro', cls='bb-hero-intro'),
        actions(),
        family(),
    ], cls='bb-hero-copy')
    content = C('Hero content', [
        C('Hero grid', [left, aside()], grid='minmax(0,1fr) 260px', gap=(80, 80), gap_tablet=(40, 40), ai='start', rows='auto',
          pad=(40, 0), minh=490, minh_tablet=470),
        vehicle_buttons([s[1] for s in HERO_SLIDES]),
        diag_block(),
    ], w=cu('min(1440px, 100vw - 64px)'), mar=(0, 'auto'), pad=(0, 20, 24, 20), z=20)  # same width as the header nav pill
    return C('01 · Hero', slides + [content], tag='section', cls='bb-hero bb-hero-real', ov=True, pad=(126, 0, 0, 0), bg=PITCH, hide='m',
             id_='top')


def hero_mobile():
    vh = dict(pos={'x': 0, 'y': 0}, w=pct(100), minh=cu('100svh'))
    slides = [C(f'Mobile slide {i + 1}', [IMG(key, w=pct(100), h=cu('100%'), fit='cover', alt='', name='Photo', cls='bb-mslide-photo')],
                ov=True, cls='bb-slide' + (' is-active bb-slide-1' if i == 0 else ' bb-slide-n'), attrs={'data-slide': i}, **vh)
              for i, (key, _, _) in enumerate(MOBILE_SLIDES)]
    overlays = [C('Overlay – base', [], cls='bb-mov bb-mov-1', **vh), C('Overlay – vehicles', [], cls='bb-mov bb-mov-2', **vh)]
    copy = C('Mobile hero copy', [
        hero_badge(mobile=True),
        h1('div', attrs={'role': 'heading', 'aria-level': '1'}),  # phone copy of the headline; the page keeps ONE <h1> (desktop hero)
        T(f'<p>{HERO_P}</p>', PAPER, M(14, 400, 22.75), mar=(16, 0, 0, 0), w=384, name='Intro', cls='bb-hero-intro'),
        actions(mobile=True),
        SPACER(28),
        family(dark=False),
        aside(),
        vehicle_buttons([m[1] for m in MOBILE_SLIDES], mobile=True, labels=[m[2] for m in MOBILE_SLIDES]),
        diag_block(mobile=True),
    ], pad=(96, 20, 24, 20), z=20)
    return C('01 · Hero (phones)', slides + overlays + [copy], tag='section', cls='bb-mhero bb-hero-real', bg=PITCH, ov=True, hide='dt')


def intro_band():
    """Hero paragraphs 2–3 of the doc: lead statement with a yellow rule on the left, a dark 'promise' card on the right
    with three icon steps (diagnose → estimate → your approval) that echo the paragraph."""
    steps = [('scan-search', 'Find the real problem'), ('clipboard-check', 'Clear estimate first'), ('badge-check', 'Work starts on your OK')]
    left = C('Lead statement', [
        eyebrow_dot('How we work'),
        T(f'<p>{HERO_P2}</p>', DK, S(cu('clamp(18px, 1.55vw, 22px)'), 600, 1.55, cu('-0.01em')), name='Paragraph 2',
          mar=(16, 0, 0, 0), cls='bb-intro-p2'),
    ], w=cu('min(660px, 100%)'), pad=(0, 0, 0, 28), pad_mobile=(0, 0, 0, 18), cls='bb-intro-lead')
    card = C('Promise card', [
        C('Card top', [ICON('shield-check', 24, color=INK, bg=BEE, box=48, radius=14, name='Icon', w='auto'),
                       H('No surprises', 'span', BEE, M(12, 800, 16, 0.6, 'uppercase'), name='Label')], d='row', ai='center', gap=12),
        T(f'<p>{HERO_P3}</p>', '#DDE3E4', S(15, 400, 25), mar=(16, 0, 18, 0), name='Paragraph 3'),
        C('Steps', [C(f'Step {n}', [ICON(ic, 16, color=BEE, name='Icon', w='auto'),
                                     H(lbl, 'span', PAPER, M(13, 700, 18), name='Label')], d='row', ai='center', gap=10,
                      pad=(10, 14), radius=12, bg='rgba(255,255,255,0.06)', border=(1, 'rgba(255,255,255,0.10)'))
                    for n, (ic, lbl) in enumerate(steps, 1)], gap=8),
    ], w=cu('min(400px, 100%)'), pad=28, pad_mobile=22, radius=24, bg='#192024', sh=SH_SM, cls='bb-intro-card')
    return C('01b · Hero – how we work', [C('Wrap', [left, card], d='row', d_tablet='column', jc='space-between', ai='center',
                                             ai_tablet='stretch', gap=56, gap_tablet=28, w=W1152, mar=(0, 'auto'))],
             tag='section', pad=(64, 32, 64, 32), pad_mobile=(40, 20), bg='#F5F6F4', cls='bb-intro-band')


# ================================================================ SERVICES (old grid: tires feature card + dark photo cards)
SERVICES = [  # key (photo plan), SVC slug, filter cat, icon, eyebrow, title, paragraphs, bullets, closing, price, CTA
    ('oil', 'oil-change', 'Maintenance', 'droplets', 'Routine care', 'Oil Change Service',
     ['Regular oil changes help protect engine components, reduce friction and support reliable engine performance. We offer Mobil 1 '
      'synthetic oil changes starting from $75.',
      'Our oil change service includes the appropriate oil and filter service for your vehicle, along with a free vehicle inspection. '
      "Our team can also help you understand the recommended oil grade and maintenance interval in your owner's manual."],
     [], None, 'From $75', 'Explore Oil Change Services'),
    ('brakes', 'brakes', 'Repair', 'disc-3', 'Safety system', 'Brake Repair and Inspection',
     ['Your braking system plays an essential role in vehicle safety. If you hear squealing, grinding or notice vibration when braking, '
      'it may indicate worn or damaged components.'],
     ['Brake pad inspection and replacement', 'Brake rotor inspection and replacement', 'Brake caliper servicing', 'Brake fluid service',
      'Brake noise and vibration diagnosis'],
     'We inspect the relevant braking components and explain what needs attention before recommending repairs.', None,
     'Explore Brake Repair'),
    ('engine', 'engine', 'Repair', 'settings-2', 'Powertrain', 'Engine Repair and Diagnostics',
     ['Engine problems can affect fuel efficiency, performance and reliability. A check engine light, unusual engine noise, misfiring or '
      'visible oil leaks may indicate an underlying mechanical issue.'],
     ['Check engine light diagnosis', 'Engine misfire investigation', 'Oil leak inspection', 'Spark plug replacement',
      'Timing belt service', 'Engine performance diagnosis'],
     "We investigate the symptoms and recommend repairs based on the vehicle's condition rather than replacing parts without proper "
     'diagnosis.', None, 'Explore Engine Repair'),
    ('electrical', 'diagnostics', 'Repair', 'circle-gauge', 'Fault finding', 'Electrical and Computer Diagnostics',
     ['Modern vehicles use electronic control modules, sensors and electrical circuits to manage many operating systems. An electrical '
      'fault can cause warning lights, starting difficulties or intermittent performance problems.'],
     ['Dashboard warning lights', 'Sensor-related faults', 'Electrical wiring issues', 'Starter problems', 'Charging system faults',
      'Intermittent electrical problems'],
     'Using professional diagnostic equipment, our mechanics investigate available fault codes and related symptoms to help identify '
     'the source of the problem.', None, 'Book a Diagnostic Inspection'),
    ('battery', 'battery', 'Maintenance', 'battery-charging', 'Starting &amp; charging', 'Battery and Alternator Services',
     ["A weak battery or charging-system fault can leave your vehicle unable to start, particularly during Calgary's colder months.",
      'Busy Bee offers a free battery test and charging-system check to help identify potential battery and alternator problems.',
      'Our team can inspect battery condition, starting performance and charging-system operation. If replacement is needed, we explain '
      'the available options and provide a separate estimate.'],
     [], None, 'Free battery test', 'Explore Battery Services'),
    ('suspension', 'suspension', 'Repair', 'waves', 'Ride &amp; handling', 'Suspension and Steering Repair',
     ['Your suspension and steering systems influence handling, stability, comfort and tire wear.',
      'If your vehicle clunks over bumps, pulls to one side or feels unstable while driving, an inspection can help identify worn '
      'components.'],
     ['Shock absorbers', 'Struts', 'Ball joints', 'Tie rods', 'Wheel bearings', 'Steering-related concerns'],
     'We assess the relevant components and explain the repairs needed to restore proper vehicle handling.', None,
     'Explore Suspension Services'),
    ('transmission', 'transmission', 'Repair', 'unplug', 'Driveline', 'Transmission Repair and Diagnosis',
     ['Transmission problems can affect how smoothly your vehicle accelerates, changes gears and responds to driving conditions.',
      'Common warning signs include delayed engagement, slipping, harsh shifts and unusual transmission noises.',
      'Our mechanics investigate transmission-related concerns, including fluid condition, shifting symptoms and possible mechanical '
      'faults. Recommended fluid services and repairs depend on the vehicle and diagnosis.'],
     [], None, None, 'Contact Us for Transmission Service'),
    ('cooling', 'cooling', 'Maintenance', 'thermometer', 'Temperature control', 'Radiator and Cooling System Repair',
     ['The cooling system regulates engine temperature and helps prevent overheating. A coolant leak, faulty thermostat or damaged '
      'radiator can affect engine operation.'],
     ['Radiator inspection and repair', 'Water pump replacement', 'Thermostat service', 'Coolant leak diagnosis', 'Coolant flushes',
      'Cooling system inspections'],
     'If your temperature gauge rises unusually or you notice coolant leaking, arrange an inspection promptly. Continuing to drive an '
     'overheating vehicle can cause serious engine damage.', None, 'Explore Radiator Repair'),
    ('maintenance', 'maintenance', 'Maintenance', 'clipboard-check', 'Preventive care', 'Car Maintenance and Scheduled Servicing',
     ['Preventive maintenance helps identify developing problems before they become more expensive repairs.'],
     ['Scheduled maintenance', 'Fluid inspections', 'Filter replacement', 'Spark plug servicing', 'General vehicle inspections',
      'Seasonal maintenance checks'],
     "Maintenance requirements vary by vehicle, mileage, age and driving conditions. We recommend following the manufacturer's service "
     'schedule.', None, 'Explore Car Maintenance'),
]
TIRES = dict(
    title='Tire Shop and Wheel Alignment',
    paras=['Tires affect traction, handling, braking and overall driving comfort. Busy Bee provides tire-related services for Calgary '
           'drivers throughout the year.'],
    bullets=['New and used tire options', 'Seasonal tire changeovers', 'Tire puncture repair for eligible tires up to 16 inches',
             'Tire balancing', 'Tire rotation', 'Wheel alignment'],
    after=['We also help identify uneven tire wear, pressure issues and alignment concerns that may affect tire life.',
           "Tire repairs are available from $84 for eligible tires up to 16 inches. Final suitability depends on the tire's condition "
           'and damage.'])
LEADIN = {  # doc lead-in line shown above each service's list
    'brakes': 'Our brake services include:', 'engine': 'Our engine-related services include:',
    'diagnostics': 'Our diagnostic services help investigate:', 'suspension': 'Our suspension and steering services cover:',
    'cooling': 'Our cooling system services include:', 'maintenance': 'Our car maintenance services can include:'}
SERVICE_CTA_URL = {'diagnostics': BOOK, 'transmission': '/contact-us/'}


def chips(items):
    return T('<ul class="bb-chiplist">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>', '#E0E5E6', M(12, 600, 16),
             mar=(14, 0, 0, 0), name='Services list', cls='bb-svc-chips')


def feature_card():
    top = C('Top', [
        C('Label', [ICON('gauge', 28, color=INK, bg=BEE, box=56, radius=18, name='Icon', w='auto'),
                    H('Most booked', 'span', BEE, M(12, 800, 16, 0.6, 'uppercase'), name='Most booked')], d='row', ai='center', gap=12,
          w='auto'),
        H('Tire repair from $84', 'span', BEE, M(12, 700, 16), name='Pill', pad=(8, 12), w='auto',
          _background_background='classic', _background_color='rgba(247,215,16,0.15)', _border_radius=dims(PILL)),
    ], d='row', wrap='wrap', jc='space-between', ai='center', gap=16)
    lst = C('Our tire services include', [ILIST([('check', c, None)], t=M(14, 400, 24), color=PAPER, ic_color=BEE, ic_size=20, gap_=8,
                                                name='Check', cls='bb-check') for c in TIRES['bullets']],
            grid='repeat(3, minmax(0, 1fr))', grid_tablet='repeat(2, minmax(0, 1fr))', grid_mobile='1fr', gap=(16, 16), rows='auto',
            rows_tablet='auto', rows_mobile='auto', mar=(24, 0))
    btns = C('Buttons', [
        BTN('Explore Tire Services', SVC['tires'], M(14, 700, 20), color=INK, bg=BEE, ic='arrow-right', ic_size=16, pad=(12, 20),
            radius=PILL, border=(1, ink(0.2)), sh=SH_BEE, name='Explore Tire Services', w_mobile=pct(100), align_mobile='justify'),
        BTN('Wheel alignment', SVC['alignment'], M(14, 700, 20), color=PAPER, bg='rgba(0,0,0,0)', pad=(11, 20), radius=PILL,
            border=(1, wht(0.25)), sh=SH_SM, name='Wheel alignment', w_mobile=pct(100), align_mobile='justify'),
    ], d='row', d_mobile='column', wrap='wrap', gap=12, pad=(8, 0, 0, 0), cls='bb-push-bottom')
    return C('Service – Tires (feature)', [
        ICON('circle-dot', 320, color=BEE, name='Decorative ring', hide='d', pos={'x': -64, 'y': -64, 'h': 'end', 'v': 'end'},
             cls='bb-feature-ring', w='auto', z=0),
        top,
        H('3 · ' + TIRES['title'] if False else TIRES['title'], 'h3', PAPER, M(36, 800, 45, tt='uppercase', size_m=26, lh_m=32),
          mar=(28, 0, 0, 0), name='Title'),
        T(P(*TIRES['paras']), '#E3E7E8', M(16, 400, 28, size_m=14), mar=(14, 0, 0, 0), w=760, w_mobile='full', name='Text'),
        T(P('Our tire services include:'), PAPER, M(14, 700, 22), mar=(20, 0, 0, 0), name='List intro'),
        lst,
        T(P(*TIRES['after']), '#E3E7E8', M(14, 400, 24), mar=(0, 0, 20, 0), w=760, w_mobile='full', name='Text – after list'),
        btns,
    ], tag='article', pad=40, pad_mobile=28, bg='#192024', radius=28, ov=True, bgimg=PLAN['tires']['card'], bgpos='center 40%',
        cls='bb-svc-feature bb-svc-feature-wide', attrs={'data-cat': 'Tires'})


def service_card(key, slug, cat, ic, eyebrow, title, paras, bullets, closing, price, cta):
    body = [
        H(eyebrow, 'p', '#F6DA4F', M(10, 800, 20, 0.5, 'uppercase'), mar=(20, 0, 0, 0), name='Eyebrow', cls='bb-svc-eyebrow'),
        H(title, 'h3', PAPER, M(20, 800, 27.5, tt='uppercase', size_m=18, lh_m=24), mar=(8, 0, 0, 0), name='Title', cls='bb-svc-title'),
        T(P(*paras), '#E0E5E6', M(14, 400, 23), mar=(12, 0, 0, 0), name='Text', cls='bb-svc-text'),
    ]
    if bullets:
        if slug in LEADIN:
            body.append(T(P(LEADIN[slug]), PAPER, M(13, 700, 20), mar=(14, 0, 0, 0), name='List intro', cls='bb-svc-leadin'))
        body.append(chips(bullets))
    if closing:
        body.append(T(P(closing), '#C9D0D2', M(13, 400, 21), mar=(14, 0, 0, 0), name='Text – after list', cls='bb-svc-text'))
    href = SERVICE_CTA_URL.get(slug, SVC[slug])
    foot = C('Footer', [H(cta, 'span', PAPER, M(13, 800, 18), name='CTA', cls='bb-svc-price'),
                        ICON('arrow-right', 20, color=BEE, bg=INK, box=44, name='Arrow', w='auto')],
             d='row', jc='space-between', ai='center', gap=8, pad=(16, 0, 0, 0), mar=(24, 0, 0, 0), z=1,
             border=(dims(1, 0, 0, 0), 'rgba(255,255,255,0.19)'), cls='bb-svc-foot bb-push-bottom')
    top = [ICON(ic, 24, color=INK, bg='#F3D832', box=52, radius=18, name='Icon', w='auto', cls='bb-svc-icon')]
    if price:
        top.append(H(price, 'span', BEE, M(12, 700, 16), name='Price badge', pad=(4, 12), w='auto',
                     _background_background='classic', _background_color=INK, _border_radius=dims(PILL)))
    return C('Service – ' + title, [
        IMG(PLAN[key]['card'], w=pct(100), h=200, fit='cover', posn='center center', alt='', name='Photo',
            pos={'x': 0, 'y': 0}, cls='bb-svc-photo', z=0),
        C('Top', top, d='row', jc='space-between', ai='center', gap=8, pos={'x': 18, 'y': 15}, w=cu('calc(100% - 36px)'), z=1,
          cls='bb-svc-top'),
        C('Body', body, z=1, grow=True, cls='bb-svc-body'),
        foot,
    ], href=href, pad=(165, 26, 26, 26), bg='#192024', radius=22, border=(1, 'rgba(255,255,255,0.082)'),
        shadow=shadow(0, 8, 25, 0, 'rgba(21,33,38,0.07)'), ov=True, tag='article', cls='bb-svc-card-v3', attrs={'data-cat': cat})


def services():
    head = C('Head', [
        C('Intro', [eyebrow_dot('Services · NE Calgary'),
                    H('Complete Auto Repair Services at Our Calgary Auto Shop', 'h2', INK, M(46, 800, 1.06, tt='uppercase', size_m=28),
                      mar=(12, 0, 0, 0), name='Title'),
                    T(P('Finding a reliable auto shop in Calgary means having access to the right services when your vehicle needs '
                        'attention. Busy Bee Auto Repair provides a range of automotive repair and maintenance solutions under one roof.',
                        'Our mechanics inspect vehicle components, investigate reported symptoms and explain the recommended work so you '
                        'can make an informed decision.'), ink(0.68), M(16, 400, 28, size_m=14), mar=(16, 0, 0, 0), w=640,
                      w_mobile='full', name='Intro')],
          w=720, w_tablet=pct(100)),
        C('Filters', [filter_btn(x, x == 'All') for x in ('All', 'Maintenance', 'Repair', 'Tires')], d='row', wrap='wrap', gap=8,
          w='auto', cls='bb-filters'),
    ], d='row', d_tablet='column', jc='space-between', ai='flex-end', ai_tablet='flex-start', gap=28, cls='bb-svc-head')
    grid = C('Service grid', [feature_card()] + [service_card(*sv) for sv in SERVICES],
             grid='repeat(3, minmax(0, 1fr))', grid_tablet='repeat(2, minmax(0, 1fr))', grid_mobile='1fr', gap=20, rows='auto',
             rows_tablet='auto', rows_mobile='auto', mar=(32, 0, 0, 0), cls='bb-svc-grid bb-svc-grid-v3')
    closing = C('Closing CTA', [
        ICON('wrench', 180, color='rgba(247,215,16,0.08)', name='Decorative wrench', pos={'x': -30, 'y': -50, 'h': 'end', 'v': 'end'},
             w='auto', z=0, cls='bb-cost-deco', hide='m'),
        ICON('scan-search', 24, color=INK, bg=BEE, box=56, radius=18, name='Icon', w='auto', cls='bb-cta-ic'),
        C('Text', [H('Not sure which service your vehicle needs?', 'p', PAPER, M(19, 800, 26), name='Title'),
                   T(P('Tell us what you are experiencing. Our mechanics can inspect the issue, explain the findings and provide a '
                       f'repair estimate before work begins. Call {A(PHONE, TEL)} to speak with Busy Bee Auto Repair.'),
                     '#C9D0D2', M(14, 400, 24), mar=(6, 0, 0, 0), name='Text')], cls='bb-cta-text'),
        BTN('Call ' + PHONE, TEL, M(14, 700, 20), color=INK, bg=BEE, ic='phone', ic_pos='before', ic_size=18, pad=(14, 22),
            radius=PILL, border=(1, BEE), sh=SH_BEE, name='Call', w='auto', w_tablet=pct(100), align_tablet='justify',
            cls='bb-nowrap bb-cta-btn'),
    ], d='row', d_tablet='column', jc='space-between', ai='center', ai_tablet='flex-start', gap=24, pad=(28, 32), pad_mobile=(24, 20),
        mar=(32, 0, 0, 0), bg='#192024', radius=24, ov=True, cls='bb-cta-bar')
    return C('02 · Services', [C('Inner', [head, grid, closing], w=W1152, mar=(0, 'auto'))],
             tag='section', id_='services', pad=(96, 32), pad_mobile=(40, 20), bg='#FCFCFD', cls='bb-services')


# ================================================================ WINTER BANNER + OFFERS (old design; banner title is not a heading)
def winter_offers():
    sec = old.winter()
    for e in walk([sec]):
        s = e.get('settings', {})
        if e.get('widgetType') == 'heading' and s.get('header_size') == 'h2':
            s['header_size'] = 'p'   # keeps the doc's heading outline clean
    sec['settings']['_title'] = '— Winter offers (promotions)'
    return sec


# ================================================================ BRANDS (doc section 3)
GROUPS = [
    ('European Vehicle Repair', 'We provide mechanical service and diagnostic support for European vehicle brands, including:',
     ['Audi', 'BMW', 'Mercedes-Benz', 'Porsche', 'Volkswagen', 'Volvo', 'Land Rover'],
     ['European vehicles can have manufacturer-specific maintenance requirements and electronic systems. Our mechanics use professional '
      'diagnostic equipment to investigate vehicle faults and determine the appropriate repair approach.',
      'When a vehicle requires specific components, dealer-sourced parts can be arranged where necessary.'], 'audi-q7-engine-bay-calgary'),
    ('Domestic Vehicle Repair', 'We also work on a range of North American vehicle brands, including:',
     ['Ford', 'GMC', 'Chevrolet', 'Dodge', 'RAM'],
     ['From routine maintenance to mechanical inspections, our team can help address common vehicle repair requirements.'],
     'busy-bee-shop-gmc-calgary'),
    ('Asian Vehicle Repair', 'Our automotive services also cover popular Asian manufacturers, including:',
     ['Toyota', 'Honda', 'Hyundai', 'Kia', 'Nissan', 'Subaru'],
     ['Whether you drive a daily commuter, family SUV or light truck, contact our team to confirm service availability for your '
      'particular model.'], 'mechanic-honda-on-lift-calgary'),
]


from brands import URL as BRAND_URL


def brands():
    intro = C('Intro', [
        C('Left', [section_eyebrow('Domestic &amp; import specialists'),
                   H('European Car Repair in Calgary and Service for All Major Makes', 'h2', DK,
                     S(cu('clamp(30px, 3.4vw, 46px)'), 800, 1.06, cu('-0.04em'), 'uppercase'), mar=(25, 0, 0, 0), w=620, w_mobile='full',
                     name='Title')], w='auto', cls='bb-shrink'),
        C('Right', [T(P("Different vehicle manufacturers use different engine designs, electronic systems, components and maintenance "
                        "schedules. Choosing a mechanic familiar with your vehicle's requirements is important when arranging repairs.",
                        'Busy Bee Auto Repair works with domestic, Asian and European vehicles, including a range of cars, SUVs and light '
                        'trucks.'), '#5A6569', S(14, 400, 25), name='Text')],
          w=420, w_mobile=pct(100), mar_mobile=(22, 0, 0, 0), cls='bb-side-col'),
    ], d='row', d_mobile='column', jc='space-between', ai='flex-end', ai_mobile='flex-start', gap=50, gap_mobile=0, mar=(0, 0, 42, 0))
    cells = [C('Brand – ' + n, [IMG(k, w=115, h=62, fit='contain', alt=n + ' logo', name='Logo', width_mobile=px(75),
                                    height_mobile=px(48)),
                                H(n, 'span', '#5B6467', S(10, 600, 1.5, 0.6, size_m=9), name='Name')],
               ai='center', jc='center', gap=16, minh=155, minh_mobile=120, bg='#FBFCFB', href=BRAND_URL[n], cls='bb-brand-cell')
             for k, n in old.BRAND_LOGOS]
    gallery = C('Brand logos', cells, grid='repeat(3, minmax(0, 1fr))', gap=0, rows='auto', radius=20, border=(1, '#E8EBEA'), ov=True,
                cls='bb-brand-gallery')
    cols = []
    for title, lead, brands_, after, photo in GROUPS:
        cols.append(C(title, [
            IMG(photo, w=pct(100), h=190, fit='cover', posn='center center', alt='', name='Photo', cls='bb-group-photo'),
            C('Body', [
                H(title, 'h3', DK, S(18, 800, 23.4, -0.54, 'uppercase'), name='Title'),
                T(P(lead), '#5A6569', S(13, 400, 22), mar=(10, 0, 0, 0), name='Lead'),
                T('<ul class="bb-chiplist bb-chiplist-light bb-chiplinks">' + ''.join(
                    f'<li><a href="{BRAND_URL[b]}">{b}</a></li>' if b in BRAND_URL else f'<li>{b}</li>' for b in brands_) + '</ul>',
                  DK, S(12, 600, 16),
                  mar=(14, 0, 14, 0), name='Brands'),
                T(P(*after), '#5A6569', S(13, 400, 22), name='Text'),
            ], pad=(22, 22, 24, 22)),
        ], bg=PAPER, radius=20, border=(1, '#E8EBEA'), ov=True, cls='bb-group-card'))
    groups = C('Brand groups', cols, grid='repeat(3, minmax(0, 1fr))', grid_tablet='1fr', grid_mobile='1fr', gap=20, rows='auto',
               rows_tablet='auto', rows_mobile='auto', mar=(32, 0, 28, 0))
    bottom = C('Bottom', [
        ILIST([('badge-check', 'All makes. All models. One trusted shop.', None)], t=S(11, 400, 16.5), color='#343F42',
              ic_color='#343F42', ic_size=18, gap_=8, name='Promise'),
        ILIST([('phone', f"Call {PHONE} to confirm your vehicle's service requirements", TEL)], t=S(12, 800, 18), color=DK,
              ic_color=DK, ic_size=16, gap_=8, name='CTA'),
    ], d='row', d_mobile='column', jc='space-between', ai_mobile='flex-start', gap=20, gap_mobile=12)
    return C('03 · Makes we service', [C('Wrap', [intro, gallery, groups, bottom], w=W1152, mar=(0, 'auto'))],
             tag='section', id_='vehicle-brands', pad=(90, 32, 60, 32), pad_mobile=(56, 20), bg=PAPER, cls='bb-brands bb-sys')


# ================================================================ WHY (doc section 4) – old bento board + reasons
WHY_POINTS = [
    ('Diagnosis Before Parts Replacement', 'Replacing components without investigating the actual cause can lead to unnecessary expenses. '
     'Our approach is to examine the reported symptoms, investigate the relevant systems and explain the findings before recommending '
     'parts or repairs.'),
    ('Estimates Before Repair Work', 'We believe customers should understand the expected cost before approving a repair. Our team '
     'explains the recommended work and provides an estimate. Additional work should be discussed and approved before proceeding.'),
    ('Parts and Labour Warranty', 'Most repairs include a parts and labour warranty, subject to the terms of the specific job and parts '
     'used. We explain the applicable warranty coverage so customers understand what is included.'),
    ('Parts Sourced for Your Vehicle', 'The correct parts matter for fitment, compatibility and reliable operation. We source automotive '
     'parts through suppliers such as NAPA, Lordco, PartSource and Auto Value. Dealer-sourced parts can also be arranged when required.'),
    ('Customer Feedback and Reputation', 'Customer experiences are an important part of choosing a local mechanic. Busy Bee has a '
     'reported Google rating of 4.8 stars from 376 reviews. Customers have highlighted their experiences with pricing, communication and '
     f'service turnaround. {A("View Busy Bee Auto Repair on Google", REVIEWS, True)}'),
]


def why():
    sec = old.why()
    board, _reasons = sec['elements']
    for e in walk([board]):
        s = e.get('settings', {})
        t = s.get('_title')
        if e.get('widgetType') == 'heading' and t == 'Title' and s.get('header_size') == 'h2':
            s['title'] = 'Why Calgary Drivers Choose Busy Bee as Their Local Mechanic'
        elif e.get('widgetType') == 'text-editor' and t == 'Text' and 'Family-owned' in s.get('editor', ''):
            s['editor'] = P('Choosing an auto repair shop involves more than finding someone who can replace a damaged component. Drivers '
                            'want clear communication, accurate diagnosis, fair estimates and confidence in the work being performed.')
        elif e.get('widgetType') == 'heading' and 'Honest diagnosis first' in s.get('title', ''):
            s['title'] = ('Busy Bee Auto Repair is a family-owned business serving Calgary drivers with a practical approach to automotive '
                          'maintenance and repair.')
        elif e.get('widgetType') == 'image':
            # bento photos → real shop photos (cover)
            name = {'bb-why-quotes-img': 'brake-repair-technician-calgary', 'bb-why-fix-img': 'computer-diagnostics-scan-tool-calgary',
                    'bb-why-makes-img': 'audi-q7-engine-bay-calgary'}.get(s.get('_css_classes', '').split()[0] if s.get('_css_classes') else '')
            if name:
                s['image'] = el.img(name)
                s['object-fit'] = 'cover'
    reasons = C('Why reasons', [C(t, [ICON('check', 16, color='#141615', bg=YEL, box=30, name='Tick', w='auto'),
                                      C('Text', [H(t, 'h3', '#141615', S(16, 800, 22), name='Title'),
                                                 T(P(d), '#4B5558', S(14, 400, 22), mar=(4, 0, 0, 0), name='Text')], w='auto', grow=True,
                                        cls='bb-shrink')], d='row', ai='flex-start', gap=14)
                                for t, d in WHY_POINTS],
                grid='repeat(3, minmax(0, 1fr))', grid_tablet='repeat(2, minmax(0, 1fr))', grid_mobile='1fr', rows='auto',
                rows_tablet='auto', rows_mobile='auto', gap=(28, 32), mar=(40, 0, 0, 0), pad=(0, 8), cls='bb-why-reasons')
    sec['elements'] = [board, reasons]
    sec['settings']['_title'] = '04 · Why Busy Bee'
    return sec


# ================================================================ PROCESS (doc section 5) – old stage cards
def process_card(n, title, text, inner, last=False):
    kids = [old.stage(n, inner)]
    if not last:
        kids.append(ICON('arrow-right', 20, color='#929B9E', name='Connector', pos={'x': -24, 'y': 114, 'h': 'end'}, z=2,
                         cls='bb-connector', w='auto'))
    kids += [H(title, 'h3', DK, S(17, 800, 22.1, -0.5, 'uppercase'), mar=(24, 14, 12, 14), name='Title', cls='bb-proc-title'),
             T(text, '#596569', S(13, 400, 23), mar=(0, 14), name='Text')]
    return C('Step ' + str(n), kids, pad=(10, 10, 28, 10), bg=PAPER, radius=20, border=(1, '#E8E9E9'), cls='bb-proc-card')


def process():
    head = C('Heading', [
        C('Left', [section_eyebrow('The Busy Bee way'),
                   H('How Auto Repair Works at Busy Bee in Calgary', 'h2', DK,
                     S(cu('clamp(32px, 3.6vw, 48px)'), 800, 1.06, cu('-0.045em'), 'uppercase'), mar=(25, 0, 0, 0), w=640, w_mobile='full',
                     name='Title')], w='auto', cls='bb-shrink'),
        T(P('We want customers to understand what happens after they bring their vehicle to our workshop. Our repair process focuses on '
            'communication, diagnosis and approval.'), '#525C60', S(14, 400, 26.6), w=360, w_mobile='full', mar_mobile=(22, 0, 0, 0),
          name='Intro', cls='bb-side-col'),
    ], d='row', d_mobile='column', jc='space-between', ai='flex-end', ai_mobile='flex-start', gap=50, gap_mobile=0, mar=(0, 0, 42, 0))
    grid = C('Steps', [
        process_card(1, 'Book an Appointment or Visit Our Shop',
                     P('Contact us by phone, use the online booking option or visit our NE Calgary location during business hours.',
                       "Tell us your vehicle's make, model, year and the symptoms you have noticed. This helps our team understand the "
                       'reason for your visit.'), stage_book()),
        process_card(2, 'Vehicle Inspection and Diagnosis',
                     P('Our mechanic reviews the reported concern and inspects the relevant vehicle components. Depending on the issue, '
                       'this may involve a visual inspection, diagnostic scan or additional testing.'), stage_scan()),
        process_card(3, 'Review the Findings and Estimate',
                     P('We explain what we found, discuss the recommended repair and provide an estimate. You have the opportunity to '
                       'review the proposed work and ask questions before approving it.'), stage_approval()),
        process_card(4, 'Repair and Final Communication',
                     P('Once approved, our team proceeds with the agreed work. After the repair, we explain what was completed, discuss '
                       'any additional observations and provide relevant warranty information.'), stage_drive(), last=True),
    ], grid='repeat(4, minmax(0, 1fr))', grid_tablet='repeat(2, minmax(0, 1fr))', grid_mobile='1fr', gap=24, gap_mobile=16,
        rows='auto', rows_tablet='auto', rows_mobile='auto', cls='bb-proc-grid')
    note = C('Note', [
        ILIST([('shield-check', 'Your approval comes before every repair.', None)], t=S(11, 400, 16.5), color='#6C777B',
              ic_color='#6C777B', ic_size=18, gap_=9, name='Note'),
        BTN('Schedule Your Vehicle Inspection', BOOK, S(13, 750, 19.5), color='#172024', bg=YEL, ic='arrow-up-right', ic_size=18,
            ic_gap=16, pad=(14, 20), radius=PILL, name='CTA'),
    ], d='row', wrap='wrap', jc='space-between', ai='center', gap=16, mar=(28, 0, 0, 0))
    return C('05 · Our process', [C('Wrap', [head, grid, note], w=W1152, mar=(0, 'auto'))], tag='section',
             id_='how-it-works', pad=(90, 32), pad_mobile=(48, 20), bg=PAPER, cls='bb-process bb-sys')


# ================================================================ PRICING (doc section 6) – old price cards
PRICES = [
    ('battery-charging', 'Battery Test', 'Free', 'Battery and charging-system check.',
     ['Free battery test', 'Charging-system check', 'Replacement quoted separately'], False),
    ('droplets', 'Mobil 1 Synthetic Oil Change', 'From $75', 'Includes free vehicle inspection.',
     ['Mobil 1 synthetic oil', 'Oil and filter service', 'Free vehicle inspection'], True),
    ('wrench', 'Tire Repair', '$84', 'Eligible tires up to 16 inches.',
     ['Puncture repair', 'Eligible tires up to 16 inches', "Suitability depends on the tire's condition"], False),
]
COST_FACTORS = ['Vehicle make, model and production year.', 'Type and severity of the mechanical issue.',
                'Parts availability and replacement requirements.', 'Labour involved in accessing and repairing the component.',
                'Additional testing required to confirm the underlying fault.']


def pricing():
    sec = old.pricing()
    wrap = sec['elements'][0]
    head, toggle, cards, foot = wrap['elements']
    head['elements'][0]['settings']['title'] = 'Straightforward Pricing from Your Calgary Mechanic'
    head['elements'][1]['settings']['editor'] = P(
        "Repair costs vary according to the vehicle's make, model, year, parts requirements and condition. Some issues can be identified "
        'through an initial inspection, while others require additional diagnostic testing.',
        'Busy Bee aims to explain the expected costs before proceeding with repairs.')
    sub = H('Published Service Prices', 'h3', INK, M(14, 800, 20, 1.4, 'uppercase'), align='center', name='Subheading')
    cards = C('Price cards', [old.price_card(i, *p) for i, p in enumerate(PRICES)], grid='repeat(3, minmax(0, 1fr))', grid_mobile='1fr',
              gap=0, gap_mobile=16, rows='auto', rows_mobile='auto', ai='center', cls='bb-price-grid')
    for e in walk([cards]):
        if e.get('widgetType') == 'button':
            e['settings']['text'] = 'Request a Repair Estimate'
            e['settings']['link'] = link(BOOK)
    foot['settings']['editor'] = P('Prices supplied by Busy Bee, last checked November 2026.')
    def example(ic, text):
        return C('Example', [ICON(ic, 18, color=INK, bg=BEE, box=40, radius=12, name='Icon', w='auto'),
                             T(P(text), ink(0.72), M(15, 400, 25), name='Text', w=cu('calc(100% - 56px)'))],
                 d='row', ai='flex-start', gap=16)
    factors = C('What determines the cost', [
        C('Left – yellow panel', [
            ICON('wrench', 220, color='rgba(18,22,25,0.07)', name='Decorative wrench', pos={'x': -40, 'y': -40, 'h': 'end', 'v': 'end'},
                 w='auto', z=0, cls='bb-cost-deco'),
            ICON('clipboard-check', 24, color=BEE, bg=INK, box=52, radius=16, name='Icon', w='auto'),
            H('What Determines the Cost of a Repair?', 'h3', INK, M(26, 800, 1.15, tt='uppercase', size_m=22), mar=(18, 0, 0, 0),
              name='Title'),
            T(P('Several factors influence the final repair estimate:'), ink(0.78), M(15, 500, 26), mar=(10, 0, 0, 0), name='Lead'),
            ILIST([('check', c, None) for c in COST_FACTORS], t=M(14, 600, 22), color=INK, ic_color=INK, ic_size=16, gap_=10,
                  space=12, mar=(18, 0, 0, 0), name='Factors', cls='bb-price-list'),
        ], pad=(36, 36), pad_mobile=(26, 22), bg=BEE, radius=22, ov=True, cls='bb-cost-panel'),
        C('Right', [
            example('disc-3', 'For example, a brake pad replacement may have a different cost from a complete brake service involving '
                              'rotors and calipers.'),
            example('circle-gauge', 'Similarly, a check engine light does not automatically mean an engine component needs replacing. '
                                    'The underlying fault must be investigated first.'),
            T(P('Our team explains the recommended work and estimated cost before you approve the repair.'), INK, M(15, 600, 25),
              pad=(16, 0, 0, 0), border=(dims(1, 0, 0, 0), ink(0.1)), name='Promise'),
            BTN('Request a Repair Estimate', BOOK, M(14, 700, 20), color=PAPER, bg=INK, ic='arrow-right', ic_size=16, pad=(14, 22),
                radius=PILL, border=(1, INK), sh=SH_INK, name='CTA', w='auto'),
        ], gap=20, jc='center', pad=(28, 32, 28, 8), pad_tablet=(4, 8, 8, 8)),
    ], grid='1fr 1fr', grid_tablet='1fr', grid_mobile='1fr', rows='auto', rows_tablet='auto', rows_mobile='auto', gap=24,
        pad=12, pad_mobile=10, mar=(48, 0, 0, 0), bg=PAPER, radius=30, border=(1, ink(0.08)), sh=SH_SM)
    wrap['elements'] = [head, toggle, sub, SPACER(20), cards, foot, factors]
    wrap['settings']['width'] = cu('min(1100px, 100%)')
    sec['settings']['_title'] = '06 · Pricing'
    return sec


# ================================================================ SIGNS (doc section 7) – process-card language
SIGNS = [
    ('Check Engine Light', 'circle-gauge', 'A check engine light indicates that the vehicle\'s engine management system has detected a fault. '
     'A steady light should be investigated promptly. A flashing light can indicate a more serious misfire that may damage the catalytic '
     'converter. Reduce driving and arrange urgent professional assessment.'),
    ('Squealing or Grinding Brakes', 'disc-3', 'Brake squealing can indicate worn pads or other braking-system issues. Grinding may suggest '
     'that metal components are contacting each other. Have the braking system inspected rather than waiting for the noise to disappear.'),
    ('Vehicle Pulling to One Side', 'navigation', 'If your vehicle drifts or pulls while driving on a level road, possible causes '
     'include uneven tire pressure, alignment problems or a sticking brake component. An inspection can help distinguish between these '
     'issues.'),
    ('Slow Engine Cranking', 'battery-charging', 'A vehicle that takes longer than usual to start may have a weak battery, poor electrical '
     'connections or a charging-system problem. A battery and alternator test can help identify the cause.'),
    ('Engine Temperature Rising', 'thermometer', 'An unusually high temperature reading can indicate coolant loss, restricted circulation, '
     'a thermostat problem or radiator trouble. Stop safely if the vehicle is overheating and do not open a hot cooling system.'),
    ('Unusual Transmission Behaviour', 'unplug', 'Delayed gear engagement, slipping or harsh shifting may indicate a transmission-related '
     'problem. Early diagnosis can help identify whether the issue involves fluid condition, electronic controls or mechanical '
     'components.'),
    ('Clunking Sounds Over Bumps', 'waves', 'Knocking or clunking from underneath the vehicle can be associated with worn suspension '
     'components, ball joints, tie rods or other loose parts. These concerns should be inspected because they can affect handling and '
     'tire wear.'),
]


def signs():
    head = C('Heading', [
        C('Left', [section_eyebrow('Helpful information for Calgary drivers'),
                   H('Seven Signs Your Vehicle Needs a Mechanic', 'h2', DK,
                     S(cu('clamp(32px, 3.6vw, 48px)'), 800, 1.06, cu('-0.045em'), 'uppercase'), mar=(25, 0, 0, 0), w=640, w_mobile='full',
                     name='Title')], w='auto', cls='bb-shrink'),
        T(P('Vehicle problems often begin with small changes in sound, performance or handling. Recognizing these warning signs can help '
            'you arrange an inspection before the issue becomes more serious.'), '#525C60', S(14, 400, 26.6), w=380, w_mobile='full',
          mar_mobile=(22, 0, 0, 0), name='Intro', cls='bb-side-col'),
    ], d='row', d_mobile='column', jc='space-between', ai='flex-end', ai_mobile='flex-start', gap=50, gap_mobile=0, mar=(0, 0, 42, 0))
    cards = []
    for n, (title, ic, text) in enumerate(SIGNS, start=1):
        cards.append(C('Sign ' + str(n), [
            C('Top', [H(f'0 {n}', 'span', '#5B6366', S(12, 800, 18, 2), name='Number'),
                      ICON(ic, 20, color=INK, bg=BEE, box=40, radius=12, name='Icon', w='auto')], d='row', jc='space-between',
              ai='center'),
            H(title, 'h3', DK, S(16, 800, 21, -0.4, 'uppercase'), mar=(22, 0, 10, 0), name='Title'),
            T(P(text), '#596569', S(13, 400, 22), name='Text'),
        ], pad=(20, 20, 24, 20), bg=PAPER, radius=20, border=(1, '#E8E9E9'), cls='bb-proc-card bb-sign-card'))
    links = ' '.join(f'<a href="{SVC[s]}">{t}</a>' for s, t in (('brakes', 'Brake Repair'), ('engine', 'Engine Repair'),
                                                               ('battery', 'Battery Testing'), ('suspension', 'Suspension Repair')))
    cards.append(C('Sign – book', [
        ICON('scan-search', 26, color=INK, bg=PAPER, box=52, radius=16, name='Icon', w='auto'),
        H('Noticed one of these signs?', 'p', INK, S(20, 800, 25, -0.5, 'uppercase'), mar=(22, 0, 10, 0), name='Title'),
        T(f'<p class="bb-related">Related services: {links}</p>', INK, S(13, 500, 22), name='Related services'),
        BTN('Book an inspection', BOOK, S(13, 750, 19.5), color=PAPER, bg=INK, ic='arrow-up-right', ic_size=16, pad=(12, 18), radius=PILL,
            name='CTA', mar=(18, 0, 0, 0), cls='bb-push-bottom'),
    ], pad=(22, 22, 24, 22), bg=BEE, radius=20, cls='bb-sign-cta'))
    grid = C('Signs', cards, grid='repeat(4, minmax(0, 1fr))', grid_tablet='repeat(2, minmax(0, 1fr))', grid_mobile='1fr', gap=20,
             gap_mobile=14, rows='auto', rows_tablet='auto', rows_mobile='auto')
    return C('07 · Warning signs', [C('Wrap', [head, grid], w=W1152, mar=(0, 'auto'))], tag='section', id_='warning-signs',
             pad=(90, 32), pad_mobile=(48, 20), bg='#F6F7F3', cls='bb-process bb-sys')


# ================================================================ WINTER (doc) – old winter_ready layout
WINTER = [
    ('Check Battery Condition Before Cold Weather', [
        "Low temperatures reduce a battery's available starting power. A battery that performs adequately in mild weather may struggle "
        'when temperatures fall.',
        'A battery and charging-system inspection can help identify a weak battery or alternator issue before it leaves you unable to '
        'start your vehicle.',
        'Busy Bee offers a free battery test to help Calgary drivers check their battery condition.']),
    ('Choose Tires Suitable for Winter Driving', [
        'Winter tires use rubber compounds and tread designs intended to maintain grip in cold conditions. They can provide better traction '
        'on snow and ice than many all-season tires.',
        'Alberta does not generally require private passenger vehicles to use winter tires by law. However, selecting suitable tires for '
        'winter conditions is an important safety consideration.',
        'Many drivers consider changing to winter tires when temperatures consistently approach 7°C.',
        'Our tire shop provides seasonal tire changeovers, balancing, tire inspections and eligible tire repairs.']),
    ('Check Engine Oil and Other Fluids', [
        "Cold weather affects fluid behaviour and vehicle starting performance. Follow your manufacturer's recommendations for engine oil "
        'grade and service intervals.',
        'Also check coolant condition, windshield washer fluid and other fluids specified in your maintenance schedule.']),
    ('Inspect Brakes and Tire Condition', [
        'Snowy and icy roads require careful braking and handling. Have worn brake components and damaged tires inspected before winter '
        'driving conditions become severe.']),
    ('Keep Up With Scheduled Maintenance', [
        'Regular inspections can identify developing issues with belts, hoses, lights, suspension and other vehicle systems.']),
]


def winter_care():
    left = C('Heading', [
        eyebrow_dot('Winter in Calgary'),
        H('Preparing Your Vehicle for Calgary Winter', 'h2', INK, M(42, 800, 1.06, tt='uppercase', size_m=28), mar=(12, 0, 0, 0),
          name='Title'),
        T(P("Calgary's winter conditions can affect batteries, tires, fluids and vehicle handling. Preparing your vehicle before "
            'temperatures drop can help reduce unexpected problems during the colder months.'), ink(0.7), M(16, 400, 28, size_m=15),
          mar=(16, 0, 0, 0), name='Intro'),
        IMG('new-winter-tires-calgary', w=pct(100), h=300, height_mobile=px(220), fit='cover', posn='center center', name='Photo', mar=(24, 0, 0, 0),
            cls='bb-winter-photo'),
        C('Buttons', [
            BTN('Get Your Vehicle Ready for Winter', BOOK, M(14, 700, 20), color=INK, bg=BEE, ic='arrow-right', ic_size=16,
                pad=(14, 22), radius=PILL, border=(1, ink(0.2)), sh=SH_BEE, name='CTA', w_mobile=pct(100), align_mobile='justify'),
            BTN('Free battery test', SVC['battery'], M(14, 700, 20), color=INK, bg=PAPER, ic='battery-charging', ic_pos='before',
                ic_size=16, pad=(14, 22), radius=PILL, border=(1, ink(0.2)), name='Battery test', w_mobile=pct(100), align_mobile='justify'),
        ], d='row', d_mobile='column', wrap='wrap', gap=12, mar=(24, 0, 0, 0)),
        T(f'<p class="bb-ext">External resource: {A("Government of Alberta – Winter Driving", GOV_AB_WINTER, True)}</p>', ink(0.75),
          M(12, 400, 20), mar=(18, 0, 0, 0), name='External resource'),
    ], cls='bb-sticky-col')
    right = C('Checklist', [
        C(t, [ICON('check', 16, color=INK, bg=BEE, box=30, name='Tick', w='auto'),
              C('Text', [H(t, 'h3', INK, M(17, 800, 23, tt='uppercase'), name='Title'),
                         T(P(*ps), ink(0.7), M(15, 400, 25.5), mar=(8, 0, 0, 0), name='Text')], w='auto', grow=True, cls='bb-shrink')],
          d='row', ai='flex-start', gap=16, pad=(0, 0, 24, 0), mar=(0, 0, 24, 0), border=(dims(0, 0, 1, 0), ink(0.1)))
        for t, ps in WINTER])
    return C('08 · Winter care', [C('Grid', [left, right], grid='0.9fr 1.1fr', grid_tablet='1fr', grid_mobile='1fr', rows='auto',
                                    rows_tablet='auto', rows_mobile='auto', gap=56, gap_tablet=28, w=W1152, mar=(0, 'auto'))],
             tag='section', id_='winter-care', pad=(88, 32), pad_mobile=(44, 20), bg=PAPER, cls='bb-winter-ready')


# ================================================================ DEALER vs INDEPENDENT (doc)
def dealer():
    def card(title, ic, text, dark):
        return C(title, [
            ICON(ic, 22, color=INK if dark else INK, bg=BEE if dark else '#F3D832', box=48, radius=14, name='Icon', w='auto'),
            H(title, 'h3', PAPER if dark else DK, S(20, 800, 26, -0.5, 'uppercase'), mar=(22, 0, 12, 0), name='Title'),
            T(P(text), '#C9D0D2' if dark else '#596569', S(14, 400, 24), name='Text'),
        ], pad=(30, 30, 32, 30), bg='#192024' if dark else PAPER, radius=22, border=None if dark else (1, '#E8E9E9'))
    cards = C('Comparison', [
        card('Independent Auto Repair Shops', 'wrench', 'Independent workshops can provide maintenance and repair for multiple vehicle '
             'makes. Customers may also benefit from direct communication with the service team and a wider choice of aftermarket or '
             'original-equipment parts.', True),
        C('VS', [H('VS', 'span', INK, S(13, 900, 13), name='VS')], ai='center', jc='center', w=52, minh=52, bg=BEE, radius=PILL,
          cls='bb-vs'),
        card('Dealership Service Departments', 'building-2', 'Dealerships have manufacturer-specific service information and may be '
             'particularly useful for manufacturer recalls, certain warranty claims and specialized brand-specific repairs.', False),
    ], grid='1fr auto 1fr', grid_tablet='1fr', grid_mobile='1fr', gap=20, ai='center', rows='auto', rows_tablet='auto',
        rows_mobile='auto', cls='bb-compare')
    warranty = C('Warranty note', [
        ICON('shield-check', 26, color=INK, bg=PAPER, box=56, radius=16, name='Icon', w='auto'),
        C('Text', [H('Does Independent Maintenance Affect Your Factory Warranty?', 'h3', INK, S(20, 800, 26, -0.4, 'uppercase'),
                     name='Title'),
                   T(P('In Canada, vehicle owners generally have the right to choose where they have routine maintenance performed. Using '
                       'an independent repair shop does not automatically void a factory warranty.',
                       "However, maintenance must follow the manufacturer's requirements, and warranty coverage can be affected by damage "
                       'caused by improper maintenance or unsuitable parts.',
                       "Keep your service records and receipts, and review your vehicle's warranty documentation.",
                       f'Official resource: {A("Government of Canada – Consumer Information", GOV_CA_CONSUMER, True)}'),
                     INK, S(14, 400, 24), mar=(10, 0, 0, 0), name='Text', cls='bb-dark-links')], w='auto', grow=True, cls='bb-shrink'),
    ], d='row', d_mobile='column', ai='flex-start', gap=24, pad=(30, 32), pad_mobile=24, mar=(24, 0, 0, 0), bg=BEE, radius=22)
    head = C('Heading', [
        C('Left', [section_eyebrow('Independent shop or dealer?'),
                   H('Independent Auto Repair Shop vs Dealership: What Should You Choose?', 'h2', DK,
                     S(cu('clamp(28px, 3.2vw, 42px)'), 800, 1.08, cu('-0.04em'), 'uppercase'), mar=(25, 0, 0, 0), w=680, w_mobile='full',
                     name='Title')], w='auto', cls='bb-shrink'),
        T(P('Both independent repair shops and vehicle dealerships can provide automotive maintenance and repair. The right choice '
            'depends on your vehicle, warranty requirements and the type of service needed.'), '#525C60', S(14, 400, 26.6), w=380,
          w_mobile='full', mar_mobile=(22, 0, 0, 0), name='Intro', cls='bb-side-col'),
    ], d='row', d_mobile='column', jc='space-between', ai='flex-end', ai_mobile='flex-start', gap=50, gap_mobile=0, mar=(0, 0, 36, 0))
    return C('09 · Dealer vs independent', [C('Wrap', [head, cards, warranty], w=W1152, mar=(0, 'auto'))], tag='section',
             id_='dealer-vs-independent', pad=(88, 32), pad_mobile=(44, 20), bg='#F6F7F3', cls='bb-sys')


# ================================================================ FAQ (doc section 8) – old FAQ layout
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
    ('How much does a car diagnostic service cost?', 'The diagnostic fee depends on the issue and the testing required. Contact Busy Bee for '
     'an upfront quote before diagnostic work begins. Our team explains the findings and provides a separate repair estimate.'),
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
     'system. Driving conditions, short trips, cold starts and frequent towing can affect the recommended interval.'),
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
    old.FAQS = FAQS
    sec = old.faq()
    for e in walk([sec]):
        s = e.get('settings', {})
        if e.get('widgetType') == 'heading' and s.get('header_size') == 'h2':
            s['title'] = 'Frequently Asked Questions About Busy Bee Auto Repair'
            s['typography_font_size'] = px(40)
    for e in walk([sec]):   # the column holding the H2 stays in view while the questions scroll (desktop)
        if e.get('elType') == 'container' and any(c.get('widgetType') == 'heading' and c['settings'].get('header_size') == 'h2'
                                                  for c in e.get('elements', [])):
            e['settings']['css_classes'] = (e['settings'].get('css_classes', '') + ' bb-sticky-col').strip()
    sec['settings']['_title'] = '10 · FAQ (15 questions, FAQ schema on)'
    return sec


# ================================================================ LOCATION (doc section 9) – old visit layout
def visit():
    details = T(P('Looking for a car mechanic near Deerfoot Trail or an auto repair shop in Northeast Calgary? Busy Bee Auto Repair is '
                  'conveniently located at 324 41 Ave NE, Calgary, AB T2E 2N3.',
                  'Our location provides access for drivers travelling from different parts of Calgary who need vehicle maintenance, '
                  'diagnostics or mechanical repairs.',
                  'We welcome customers from nearby communities and surrounding areas, including:')
                + '<ul class="bb-chiplist bb-chiplist-light">' + ''.join(f'<li>{c}</li>' for c in (
                    'Renfrew', 'Bridgeland', 'Mayland Heights', 'Marlborough', 'Downtown Calgary', 'Airdrie')) + '</ul>'
                + P('If you are travelling from outside NE Calgary, contact us before your visit to confirm the service you need and '
                    'arrange a suitable time.'), INK, M(15, 400, 26, size_m=15), mar=(20, 0, 0, 0), name='Text', cls='bb-visit-text')
    def tile(ic, label, html, wide=False):
        return C(label, [ICON(ic, 18, color=INK, bg=BEE, box=40, radius=12, name='Icon', w='auto'),
                         C('Text', [H(label, 'p', '#9AA5A8', M(11, 800, 14, 0.8, 'uppercase'), name='Label'),
                                    T(html, PAPER, M(14, 600, 22), mar=(4, 0, 0, 0), name='Details', cls='bb-contact-val')],
                           cls='bb-shrink', grow=True, w='auto')],
                 d='row', ai='flex-start', gap=14, pad=16, radius=14, bg='rgba(255,255,255,0.05)', border=(1, 'rgba(255,255,255,0.08)'),
                 cls='bb-tile-wide' if wide else '')
    contact = C('Contact details', [
        C('Card head', [H('Contact Busy Bee Auto Repair', 'h3', PAPER, M(16, 800, 22, 0.6, 'uppercase'), name='Title'),
                        H('Busy Bee Auto Repair &amp; Tire Shop', 'p', '#C9D0D2', M(13, 500, 20), name='Business name')],
          gap=4),
        C('Tiles', [
            tile('map-pin', 'Address', P(A('324 41 Ave NE, Calgary, AB T2E 2N3, Canada', MAPS, True))),
            tile('phone', 'Phone', P(f'{A(PHONE, TEL)}<br><span class="bb-muted">Additional:</span> {A(PHONE2, TEL2)}')),
            tile('mail', 'Email', P(A(EMAIL, 'mailto:' + EMAIL)), wide=True),
            tile('clock-3', 'Opening hours', P('Monday to Friday: 9 AM – 6 PM<br>Saturday: Closed<br>Sunday: Closed'), wide=True),
        ], grid='1fr 1fr', grid_mobile='1fr', rows='auto', rows_mobile='auto', gap=10, mar=(18, 0, 0, 0)),
    ], pad=(26, 26), pad_mobile=(22, 18), mar=(28, 0, 0, 0), bg='#192024', radius=22, ov=True, cls='bb-contact-card')
    btns = C('Buttons', [
        BTN('Get Directions', MAPS, M(14, 700, 20), color=INK, bg=BEE, ic='navigation', ic_pos='before', ic_size=16, pad=(14, 22),
            radius=PILL, border=(1, ink(0.2)), name='Get Directions'),
        BTN('Call Now', TEL, M(14, 700, 20), color=PAPER, bg=INK, ic='phone', ic_pos='before', ic_size=16, pad=(14, 22), radius=PILL,
            border=(1, INK), name='Call Now'),
        BTN('Book an Appointment', BOOK, M(14, 700, 20), color=INK, bg=PAPER, ic='calendar-days', ic_pos='before', ic_size=16,
            pad=(14, 22), radius=PILL, border=(1, ink(0.2)), name='Book an Appointment'),
        chat_wa(),
    ], d='row', wrap='wrap', gap=10, mar=(24, 0, 0, 0))
    left = C('Text', [eyebrow_dot('Find us'),
                      H('Visit Busy Bee Auto Repair in NE Calgary', 'h2', INK, M(42, 800, 1.06, tt='uppercase', size_m=28),
                        mar=(12, 0, 0, 0), name='Title'),
                      details, contact, btns])
    right = C('Map + photo', [
        IMG('busy-bee-auto-repair-sign-calgary', w=pct(100), h=260, height_mobile=px(200), fit='cover', posn='center center', name='Photo',
            cls='bb-visit-photo'),
        W('google_maps', 'Map', address='Busy Bee Auto Repair, 324 41 Ave NE, Calgary, AB T2E 2N3', zoom={'unit': 'px', 'size': 15},
          height=px(380), height_mobile=px(280), cls='bb-sm-map'),
        H(f'Get Directions to Busy Bee Auto Repair – Google Maps ↗', 'p', INK, M(13, 800, 20, deco='underline'), href=MAPS,
          name='Directions link', cls='bb-underline'),
    ], gap=16)
    return C('11 · Location', [C('Grid', [left, right], grid='1.05fr 0.95fr', grid_tablet='1fr', grid_mobile='1fr', rows='auto',
                                 rows_tablet='auto', rows_mobile='auto', gap=48, gap_tablet=28, w=W1152, mar=(0, 'auto'))],
             tag='section', id_='visit', pad=(80, 32), pad_mobile=(44, 20), bg=PAPER, cls='bb-visit')


# ================================================================ FINAL CTA (doc section 10) – old booking block
def book():
    head = C('Head', [
        ICON('sparkles', 28, color=BEE, name='Sparkles', w='auto', cls='bb-sparkles'),
        H('Need a Trusted Mechanic in Calgary?', 'h2', INK, M(46, 800, 1.05, tt='uppercase', size_m=30), mar=(12, 0, 0, 0), name='Title'),
        T(P('Whether your vehicle needs routine maintenance, brake repairs, a new set of tires or help diagnosing an unexpected problem, '
            'Busy Bee Auto Repair is ready to help.',
            "Visit our NE Calgary workshop to discuss your vehicle's needs. Our team will explain the inspection findings, recommend "
            'suitable repairs and provide an estimate before starting the work.',
            'You stay informed throughout the process and decide which repairs to approve.',
            f'Call {A(PHONE, TEL)} today or visit Busy Bee Auto Repair at 324 41 Ave NE, Calgary.'),
          ink(0.65), M(16, 400, 26, size_m=14), mar=(16, 0, 0, 0), w=720, w_mobile='full', name='Text'),
        C('Buttons', [
            BTN('Book Your Appointment Today', BOOK, M(14, 700, 20), color=INK, bg=BEE, ic='calendar-days', ic_pos='before', ic_size=16,
                pad=(14, 22), radius=PILL, border=(1, ink(0.2)), sh=SH_BEE, name='Primary CTA'),
            BTN('Call Our Auto Repair Shop', TEL, M(14, 700, 20), color=PAPER, bg=INK, ic='phone', ic_pos='before', ic_size=16,
                pad=(14, 22), radius=PILL, border=(1, INK), name='Secondary CTA'),
        ], d='row', wrap='wrap', gap=10, mar=(24, 0, 0, 0)),
    ], mar=(0, 0, 40, 0), mar_mobile=(0, 0, 32, 0))
    card = old.booking_card(shadow=shadow(0, 24, 60, -30, 'rgba(23,23,23,0.6)'))
    return C('12 · Final call to action + booking form', [C('Wrap', [head, card], w=W1152, mar=(0, 'auto'))], tag='section', id_='book',
             pad=(64, 32), pad_mobile=(40, 20), bg=PAPER, cls='bb-book')


# ================================================================ PAGE
def build():
    el.seed('home-v3')
    sup, rev, gal = tpl('suppliers'), tpl('reviews'), tpl('gallery')
    sup['settings']['_title'] = '— Parts suppliers (global block, edit in Templates)'
    rev['settings']['_title'] = '— Google reviews (global block, edit in Templates)'
    gal['settings']['_title'] = '— Work gallery (global block, edit in Templates)'
    chk = old.checker()
    chk['settings']['_title'] = '— Symptom checker (tool)'
    body = [hero_mobile(), hero_desktop(), intro_band(), sup, services(), old.ribbon(), winter_offers(), brands(), why(), gal, rev,
            process(), pricing(), signs(), chk, winter_care(), dealer(), faq(), visit(), book()]
    return el.book_popup(body, json.load(open('ids.json'))['popup_book'])


SEO = {'seo_title': 'Mechanic Calgary | Auto Repair & Car Mechanic | Busy Bee',
       'meta_description': 'Looking for a mechanic in Calgary? Busy Bee offers auto repair, brake service, tires and diagnostics for all makes. '
                           'Family-owned shop in NE Calgary.'}


def deploy(pid, force=False, guard_key=None, noindex=False):
    ids = json.load(open('ids.json'))
    if guard_key:
        cur = wp.get(f'wp/v2/pages/{pid}?context=edit&_fields=modified_gmt')
        last = ids.get(guard_key)
        if last and cur['modified_gmt'] != last and not force:
            raise SystemExit(f'STOP: page {pid} was edited in WordPress after the last deploy ({cur["modified_gmt"]} ≠ {last}). '
                             'Rerun with --force to overwrite those edits.')
    el.save('pages', pid, build(), page_settings=old.PAGE_SETTINGS, extra={'template': 'elementor_header_footer'})
    el.regen(pid)
    seo = dict(SEO, noindex=True, seo_title='Home – v3 preview (private)') if noindex else SEO
    print('yoast', wp.mcp('yoast-seo/update-post-seo-data', {'post_id': pid, **seo}).get('success'))
    if guard_key:
        ids = json.load(open('ids.json'))
        ids[guard_key] = wp.get(f'wp/v2/pages/{pid}?context=edit&_fields=modified_gmt')['modified_gmt']
        json.dump(ids, open('ids.json', 'w'), indent=1)


if __name__ == '__main__':
    ids = json.load(open('ids.json'))
    if '--preview' in sys.argv:   # private noindex preview page
        pid = ids.get('page_home_v3_preview')
        if not pid:
            pid = ids['page_home_v3_preview'] = wp.req('POST', 'wp/v2/pages', {'title': 'Home – v3 preview', 'slug': 'home-v3-preview',
                                                                               'status': 'publish', 'template': 'elementor_header_footer'})['id']
            json.dump(ids, open('ids.json', 'w'), indent=1)
        deploy(pid, noindex=True)
    else:
        deploy(ids['home'], force='--force' in sys.argv, guard_key='home_v2_deployed_modified')
    print('done', pid if '--preview' in sys.argv else ids['home'])
