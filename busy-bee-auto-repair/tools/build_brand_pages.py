"""Brand pages: /brands/ hub + /brands/<make>/ for the 34 makes in the reference design ("All brands").
Layout follows the reference brand page (hero → intro + model chips → repair services → before your visit → FAQ → other makes),
improved with: real Busy Bee photos (the make's own photo where we have one), a "what <make> owners should know" block with
make-specific service notes, the shared why-us / request / gallery / reviews sections, FAQPage schema and an
independent-shop disclaimer.  Native Elementor widgets only, so headings, text, images and alt text stay editable.
Usage: python3 build_brand_pages.py [hub] [slug …]   (no args = hub + all brands)"""
import json, sys
import el, wp
from build_globals import tpl
import build_home as home
import build_services as svc
import real_photos
from common import *
from sitemap import SERVICE_PAGES
from brands import BRANDS, BY_SLUG, URL, EU, AS, DO

DK2 = svc.DK2
MUTED = '#4B5558'
MEDIA = json.load(open('media.json'))
ALT = {k: v[1] for k, v in real_photos.REAL.items()}
LOGOS = {n: k for k, n in home.BRAND_LOGOS}


def P(*ps):
    return ''.join(f'<p>{p}</p>' for p in ps)


def wrap(name, kids, **kw):
    kw.setdefault('pad', (60, 32))
    kw.setdefault('pad_mobile', (40, 22))
    return C(name, kids, tag='section', w=cu('min(1300px, 100%)'), mar=(0, 'auto'), cls='bb-sys ' + kw.pop('cls', ''), **kw)


def eyebrow(text, color=DK2):
    return C('Eyebrow', [C('Dot', [], w=8, minh=8, bg=YEL, radius=8),
                         H(text, 'p', color, S(11, 800, 16.5, 1.76), name='Eyebrow', cls='bb-nowrap')],
             d='row', ai='center', gap=10, w='auto')


def call_btn(dark=False):
    if dark:
        return BTN('Call ' + PHONE, TEL, S(13, 800, 19.5), color=PAPER, bg=DK2, ic='phone', ic_pos='before', ic_size=16, pad=(14, 22),
                   radius=6, hover_bg='#000000', hover_color=PAPER, name='Call')
    return BTN('Call ' + PHONE, TEL, S(13, 800, 19.5), color=PAPER, bg='rgba(0,0,0,0)', ic='phone', ic_pos='before', ic_size=16,
               pad=(14, 22), radius=6, border=(1, 'rgba(255,255,255,0.5)'), hover_bg=PAPER, hover_color=DK2, name='Call')


# ------------------------------------------------------------------------------------------------ brand page sections
def hero(b):
    n = b['name']
    intro = (f'From everyday maintenance to a problem that needs a closer look, Busy Bee helps you understand what your {n} needs. '
             'Clear explanations, an estimate you approve, and a local team at 324 41 Ave NE.')
    return svc.hero(h1=f'{n} repair.<br><em>Calgary confidence.</em>', intro=intro, eyebrow='INDEPENDENT AUTO REPAIR · NE CALGARY',
                    slides=[(b['hero'], ALT.get(b['hero'], ''))],
                    actions=[svc.yellow_btn(f'Request {n} service', '#service-book', name='Request service'), call_btn()],
                    select=False, posn=hero_posn(b['hero']))


def hero_posn(key):
    # portrait phone photos: the car sits in the lower half of the frame, so crop towards it
    m = MEDIA.get(key, {})
    return 'center 72%' if m.get('h', 0) > m.get('w', 1) else 'center 55%'


def intro(b):
    n, m = b['name'], b['models']
    left = C('Copy', [
        eyebrow('YOUR VEHICLE. A CLEAR PLAN.'),
        H(f'Independent {n} service in <em>NE Calgary</em>', 'h2', DK2, S(40, 850, 1.06, -1.4, 'uppercase', size_m=30),
          mar=(16, 0, 18, 0), name='Title'),
        T(P(f'{n} owners drive {b["phrase"]} for all kinds of trips. Your model year, engine, mileage and service history decide the '
            f'right inspection. From the {m[0]} and {m[1]} to the {m[2]}, tell us what has changed and when you notice it.',
            'Calgary’s cold starts, seasonal tire changes and stop-and-go commutes make regular maintenance worth planning. Bring any '
            'previous repair records and describe noises, leaks or warning lights. We explain the findings and discuss the work '
            'before you decide.'), MUTED, S(15.5, 400, 27, size_m=15, lh_m=25), name='Text', cls='bb-rich'),
        T('<ul class="bb-chiplist bb-chiplist-light">' + ''.join(f'<li>{n} {x}</li>' for x in m) + '</ul>', DK2, S(12, 600, 16),
          mar=(8, 0, 0, 0), name='Models'),
    ], w='auto', cls='bb-shrink')
    photo = C('Photo card', [
        IMG(b['intro_photo'], w=pct(100), h=cu('100%'), fit='cover', alt=ALT.get(b['intro_photo'], ''), name='Photo',
            cls='bb-sm-card-img'),
        C('Overlay', [H('THE BUSY BEE APPROACH', 'p', YEL, S(11, 800, 16, 1.6), name='Label'),
                      H('Understand the problem.<br>Approve the plan.', 'p', PAPER, S(24, 850, 1.1, -0.6, 'uppercase', size_m=20),
                        mar=(8, 0, 0, 0), name='Text')], z=1),
    ], jc='flex-end', minh=440, minh_mobile=320, pad=30, pad_mobile=24, radius=16, ov=True, bg='#172024', cls='bb-sm-book-photo')
    return wrap('Intro', [C('Grid', [left, photo], grid='1.05fr 0.95fr', grid_tablet='1fr', grid_mobile='1fr', rows='auto',
                            rows_tablet='auto', rows_mobile='auto', gap=56, gap_tablet=28, ai='center')], pad=(80, 32, 40, 32),
                pad_mobile=(56, 22, 24, 22))


def owners(b):
    n = b['name']
    cards = []
    icons = ['scan-search', 'wrench', 'shield-check']
    for i, (t, txt) in enumerate(b['notes']):
        cards.append(C(t[:40], [
            C('Top', [ICON(icons[i % 3], 20, color=DK2, bg=YEL, box=42, radius=10, name='Icon', w='auto'),
                      H(f'{i + 1:02d}', 'span', '#9AA5A8', S(13, 850, 18, 1), name='Number', w='auto')],
              d='row', jc='space-between', ai='center'),
            H(t, 'h3', PAPER, S(18, 850, 24, -0.2, 'uppercase', size_m=16, lh_m=22), mar=(18, 0, 10, 0), name='Title'),
            T(P(txt), '#C6CDD0', S(14, 400, 23), name='Text'),
        ], pad=(26, 24), pad_mobile=22, bg='#1F282B', radius=14, border=(1, 'rgba(255,255,255,0.08)'), cls='bb-owner-card'))
    note = ('For imported, hybrid or electric variants, call first so we can confirm the work and equipment for your vehicle.'
            if not b['call_first'] else
            f'{n} models vary a lot, so please call before you visit. We will confirm the work, parts and equipment for your vehicle.')
    head = C('Head', [
        C('Left', [eyebrow('KNOW YOUR VEHICLE', PAPER),
                   H(f'What {n} owners <em>should know</em>', 'h2', PAPER, S(36, 850, 1.08, -1.1, 'uppercase', size_m=27),
                     mar=(14, 0, 0, 0), name='Title')], w='auto', cls='bb-shrink'),
        T(P(f'Every make has its own service quirks. These are the things we check most often on {n} vehicles in Calgary.'),
          '#C6CDD0', S(15, 400, 25), w=420, w_mobile=pct(100), name='Intro'),
    ], d='row', d_mobile='column', jc='space-between', ai='flex-end', ai_mobile='flex-start', gap=30, gap_mobile=14)
    foot = C('Note', [ICON('phone', 18, color=YEL, name='Icon', w='auto'), H(note, 'p', '#E0E5E7', S(13.5, 500, 21), name='Text')],
             d='row', ai='flex-start', gap=12, mar=(22, 0, 0, 0))
    inner = C('Board', [head, C('Cards', cards, grid='repeat(3, minmax(0, 1fr))', grid_tablet='1fr', grid_mobile='1fr', rows='auto',
                                rows_tablet='auto', rows_mobile='auto', gap=16, mar=(32, 0, 0, 0)), foot],
              pad=(48, 44), pad_mobile=(34, 22), bg=DK2, radius=20, cls='bb-owner-board')
    return wrap('Owners should know', [inner], pad=(30, 32), pad_mobile=(20, 16))


def services(b):
    n = b['name']
    cards = [svc.card(l, ic, sm, ph, href=u) for _, l, u, ic, sm, ph in SERVICE_PAGES] + [svc.cta_card()]
    head = C('Head', [eyebrow('MAINTENANCE &amp; REPAIR'),
                      H(f'{n} repair services in <em>Calgary</em>', 'h2', DK2, S(38, 850, 1.08, -1.2, 'uppercase', size_m=28),
                        mar=(14, 0, 10, 0), name='Title'),
                      T(P(f'Choose a service to see what’s included. Every job on your {n} starts with an inspection and an '
                          'estimate you approve.'), MUTED, S(15, 400, 25), w=640, w_mobile=pct(100), name='Intro')],
             mar=(0, 0, 28, 0))
    return wrap('Services', [head, C('Grid', cards, grid='repeat(3, minmax(0, 1fr))', grid_tablet='repeat(2, minmax(0, 1fr))',
                                     grid_mobile='1fr', rows='auto', rows_tablet='auto', rows_mobile='auto', gap=20)],
                pad=(60, 32), pad_mobile=(40, 22), id_='brand-services')


def visit(b):
    n = b['name']
    text = (f'Share the model year, mileage, dashboard messages and when the symptoms started. Tell us about any recent repairs. '
            + ('For imported, hybrid or electric variants, call first so we can confirm the work and equipment required for your '
               'vehicle.' if not b['call_first'] else 'Please call first so we can confirm parts and equipment for your model.'))
    card = C('Card', [
        eyebrow('BEFORE YOUR VISIT'),
        H(f'Tell us what your {n} <em>is doing.</em>', 'h2', DK2, S(38, 850, 1.06, -1.2, 'uppercase', size_m=28), mar=(14, 0, 16, 0),
          name='Title', cls='bb-hl-dark'),
        T(P(text), DK2, S(15, 400, 25), name='Text'),
        ILIST([('map-pin', '324 41 Ave NE, Calgary, AB T2E 2N3', MAPS), ('clock-3', 'Monday–Friday · 9 AM–6 PM', None),
               ('phone', PHONE, TEL)], t=S(14, 700, 21), color=DK2, ic_color=DK2, ic_size=17, gap_=12, mar=(18, 0, 0, 0),
              name='Details'),
        C('Actions', [call_btn(dark=True), svc.wa_btn()], d='row', wrap='wrap', ai='center', gap=12, mar=(24, 0, 0, 0)),
    ], pad=(40, 40), pad_mobile=(30, 24), bg=YEL, radius=20, cls='bb-visit-card')
    gmap = W('google_maps', 'Map', address='324 41 Ave NE, Calgary, AB T2E 2N3', zoom={'unit': 'px', 'size': 15}, height=px(440),
             height_mobile=px(300), cls='bb-sm-map bb-visit-map')
    return wrap('Before your visit', [C('Grid', [card, gmap], grid='1fr 1fr', grid_tablet='1fr', grid_mobile='1fr', rows='auto',
                                        rows_tablet='auto', rows_mobile='auto', gap=24, ai='stretch')], id_='brand-visit')


def faqs(b):
    n, m = b['name'], b['models']
    models_a = (f'We service popular {n} models such as the {m[0]}, {m[1]} and {m[2]}, plus other {n} cars, SUVs and trucks. Tell us '
                'your model year and engine when you book.' + (' Please call first so we can confirm parts and equipment for your '
                                                                'model.' if b['call_first'] else ''))
    return [
        (f'Where can I book {n} repair in Calgary?', f'At Busy Bee Auto Repair, 324 41 Ave NE, Calgary. Call {PHONE}, send a WhatsApp '
         'request or book online. We are open Monday to Friday, 9 AM to 6 PM.'),
        (f'Which {n} models can I ask about?', models_a),
        (f'How much does {n} repair cost?', 'It depends on the model, the fault and the parts needed. We inspect first, explain the '
         'findings and give you an estimate to approve before any work starts.'),
        (f'Do I need an appointment for {n} service?', 'Booking ahead is the fastest way to be seen. Walk-ins are welcome Monday to '
         'Friday, 9 AM to 6 PM, depending on workshop availability.'),
        (f'Is Busy Bee an authorized {n} dealership?', f'No. Busy Bee is an independent auto repair shop and is not affiliated with '
         f'{n}. We service {n} vehicles, explain your parts options and keep clear records of the work for your service history.'),
        (f'Is there a warranty on {n} repairs?', 'Most repairs include a parts and labour warranty. Terms depend on the repair and the '
         'parts used, so ask us about the coverage for your job.'),
    ]


def other_makes(current):
    links = ''.join(f'<li><a href="{URL[x["name"]]}">{x["name"]}</a></li>' for x in BRANDS if x['slug'] != current)
    return wrap('Other makes', [
        C('Head', [eyebrow('ALL MAKES. ONE SHOP.'),
                   H('Explore other <em>makes</em>', 'h2', DK2, S(34, 850, 1.08, -1.1, 'uppercase', size_m=26), mar=(14, 0, 0, 0),
                     name='Title')], gap=0),
        T(f'<ul class="bb-make-links">{links}</ul>', DK2, S(13, 700, 18), mar=(26, 0, 0, 0), name='Makes'),
        H('See every brand we service ↗︎', 'p', DK2, S(13, 800, 20), href='/brands/', mar=(22, 0, 0, 0), name='All brands',
          cls='bb-underline-link'),
    ], pad=(50, 32, 60, 32), pad_mobile=(36, 22, 44, 22))


def build_brand(b):
    el.seed('brand-' + b['slug'])
    n = b['name']
    body = [hero(b), C('Spacer', [], minh=24), intro(b), owners(b), services(b), tpl('reasons'),
            svc.book(heading=f'Need your {n} checked <em>today?</em>', photo_key=b['hero']),
            visit(b),
            svc.faq(faqs(b), eyebrow=f'{n.upper()} FAQS', heading=f'{n} service: <em>your questions answered</em>', id_='brand-faq'),
            other_makes(b['slug']), tpl('gallery'), tpl('reviews')]
    return el.book_popup(body, json.load(open('ids.json'))['popup_book'])


# ------------------------------------------------------------------------------------------------ hub page
GROUP_INTRO = {
    EU: ('European makes', 'German, Swedish, Italian and British engineering, from sport sedans to luxury SUVs.', 'mercedes-e-class-busy-bee-calgary'),
    AS: ('Asian makes', 'Japanese and Korean cars, SUVs and hybrids that Calgary drivers rely on every day.', 'toyota-4runner-busy-bee-calgary'),
    DO: ('Domestic makes', 'North American trucks, SUVs, vans and family cars, including work trucks and towing rigs.',
         'ram-1500-busy-bee-calgary'),
}


def brand_tile(b):
    from build_inner import brand_logo
    logo = brand_logo(b, size=26, box=48)
    kids = ([logo] if logo else []) + [H(b['name'], 'h3', DK2, S(17, 850, 22, -0.2, 'uppercase'), name='Name'),
             H(' · '.join(b['models']), 'p', '#667074', S(12, 500, 18), name='Models'),
             C('Link', [H(f'{b["name"]} repair', 'span', DK2, S(11, 800, 16), name='Label'),
                        ICON('arrow-up-right', 14, color=DK2, name='Arrow', w='auto')], d='row', ai='center', gap=8, mar=(6, 0, 0, 0))]
    return C(b['name'], kids, gap=6, pad=(20, 20), bg=PAPER, radius=14, border=(1, '#E4E7E3'), href=URL[b['name']],
             cls='bb-brand-tile')


def hub_group(g):
    title, lead, photo = GROUP_INTRO[g]
    items = [b for b in BRANDS if b['group'] == g]
    side = C('Side', [
        IMG(photo, w=pct(100), h=220, fit='cover', alt=ALT.get(photo, ''), name='Photo', cls='bb-group-photo'),
        C('Copy', [H(title.split()[0] + ' <em>' + title.split()[1] + '</em>', 'h2', DK2, S(30, 850, 1.08, -1, 'uppercase', size_m=26),
                     name='Title'),
                   T(P(lead), MUTED, S(14.5, 400, 24), mar=(10, 0, 0, 0), name='Text')], pad=(22, 22, 24, 22)),
    ], bg=PAPER, radius=18, border=(1, '#E4E7E3'), ov=True, cls='bb-sticky-col')
    grid = C('Tiles', [brand_tile(b) for b in items], grid='repeat(3, minmax(0, 1fr))', grid_tablet='repeat(2, minmax(0, 1fr))',
             grid_mobile='repeat(2, minmax(0, 1fr))', rows='auto', rows_tablet='auto', rows_mobile='auto', gap=14)
    return wrap(title, [C('Grid', [side, grid], grid='0.75fr 1.6fr', grid_tablet='1fr', grid_mobile='1fr', rows='auto',
                                  rows_tablet='auto', rows_mobile='auto', gap=32, gap_tablet=20, ai='start')],
                pad=(40, 32), pad_mobile=(28, 16), id_='brands-' + g.lower())


HUB_FAQS = [
    ('Do you work on all makes and models?', 'Yes. We service domestic, Asian and European cars, SUVs and light trucks. For specialty, '
     'exotic, hybrid or electric vehicles, call first so we can confirm we can help.'),
    ('Are you a dealership?', 'No. Busy Bee is an independent auto repair shop and is not affiliated with any vehicle manufacturer. We '
     'service all major makes and explain your parts options.'),
    ('Will I get a price before repairs begin?', 'Yes. We explain our findings and give you an estimate to approve before starting any '
     'work.'),
    ('Do repairs include a warranty?', 'Most repairs include a parts and labour warranty. Ask us about the coverage for your job.'),
    ('Where is Busy Bee located?', 'At 324 41 Ave NE, Calgary, AB T2E 2N3. We are open Monday to Friday, 9 AM to 6 PM.'),
]


def build_hub():
    el.seed('brands-hub')
    h = svc.hero(h1='Every make.<br><em>One trusted shop.</em>',
                 intro='Busy Bee services 34 domestic, Asian and European brands in NE Calgary. Pick your make to see the services we '
                       'offer, what owners should know and how to book.',
                 eyebrow='VEHICLE BRANDS WE SERVICE · CALGARY',
                 slides=[('busy-bee-service-bays-wide-calgary', ALT['busy-bee-service-bays-wide-calgary'])],
                 actions=[svc.yellow_btn('Request a service', '#service-book', name='Request'), call_btn()], select=False)
    jump = wrap('Jump', [C('Links', [BTN(t, f'#brands-{g.lower()}', S(12, 800, 16), color=DK2, bg=PAPER, pad=(10, 18), radius=30,
                                         border=(1, '#DCE0DD'), hover_bg=YEL, hover_color=DK2, name=t)
                                     for g, (t, _, _) in GROUP_INTRO.items()], d='row', wrap='wrap', jc='center', gap=10)],
                pad=(36, 32, 0, 32), pad_mobile=(30, 16, 0, 16))
    body = [h, C('Spacer', [], minh=24), jump] + [hub_group(g) for g in (EU, AS, DO)] + [
        tpl('reasons'), svc.book(), svc.faq(HUB_FAQS, eyebrow='BRAND FAQS', heading='Questions about <em>your make?</em>'),
        tpl('gallery'), tpl('location'), tpl('reviews')]
    return el.book_popup(body, json.load(open('ids.json'))['popup_book'])


# ------------------------------------------------------------------------------------------------ publish
def _page(key, title, slug, parent=0):
    ids = json.load(open('ids.json'))
    if key not in ids:
        d = wp.post('wp/v2/pages', {'title': title, 'slug': slug, 'status': 'publish', 'parent': parent,
                                    'template': 'elementor_header_footer'})
        ids[key] = d['id']
        json.dump(ids, open('ids.json', 'w'), indent=1)
    return ids[key]


def publish_hub():
    pid = _page('page_brands', 'Vehicle Brands We Service', 'brands')
    el.save('pages', pid, build_hub(), page_settings=svc.PAGE_SETTINGS,
            extra={'template': 'elementor_header_footer', 'title': 'Vehicle Brands We Service', 'slug': 'brands', 'parent': 0,
                   'excerpt': 'Independent repair for 34 domestic, Asian and European makes in NE Calgary.'})
    el.regen(pid)
    wp.mcp('yoast-seo/update-post-seo-data', {
        'post_id': pid, 'seo_title': 'Vehicle Brands We Service in Calgary | Busy Bee Auto Repair',
        'meta_description': 'Independent repair for 34 makes in NE Calgary, from Audi and BMW to Ford, Honda, Toyota and RAM. '
                            'Clear estimates before any work. Call (403) 930-5888.', 'is_cornerstone': True})
    print('hub', pid, wp.get(f'wp/v2/pages/{pid}?_fields=link')['link'])
    return pid


def publish_brand(slug):
    b = BY_SLUG[slug]
    n, m = b['name'], b['models']
    hub = json.load(open('ids.json'))['page_brands']
    pid = _page('page_brand_' + slug, f'{n} Repair Calgary', slug, hub)
    el.save('pages', pid, build_brand(b), page_settings=svc.PAGE_SETTINGS,
            extra={'template': 'elementor_header_footer', 'title': f'{n} Repair Calgary', 'slug': slug, 'parent': hub,
                   'excerpt': f'Independent {n} repair and maintenance in NE Calgary.'})
    el.regen(pid)
    desc = (f'Independent {n} repair in NE Calgary: diagnostics, brakes, oil changes, tires and more for the {m[0]}, {m[1]} and '
            f'{m[2]}. Clear estimates first. Call {PHONE}.')
    if len(desc) > 158:
        desc = f'Independent {n} repair in NE Calgary: diagnostics, brakes, oil changes and tires. Clear estimates first. Call {PHONE}.'
    wp.mcp('yoast-seo/update-post-seo-data', {'post_id': pid, 'seo_title': f'{n} Repair Calgary | Busy Bee Auto Repair',
                                              'meta_description': desc})
    print(slug, pid, wp.get(f'wp/v2/pages/{pid}?_fields=link')['link'])


if __name__ == '__main__':
    args = sys.argv[1:] or ['hub'] + [b['slug'] for b in BRANDS]
    for a in args:
        publish_hub() if a == 'hub' else publish_brand(a)
