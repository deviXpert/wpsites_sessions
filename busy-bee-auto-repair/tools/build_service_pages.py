"""The 11 service pages (URLs, copy and SEO from design/content-seo.md), built in the /services/ design language:
hero (inner header floats over it) → page sections → why-us strip → request form → FAQ (FAQPage schema) → related services →
location → reviews.  Every page links to 2–3 related services, the services hub and the booking popup.
Usage: python3 build_service_pages.py [key …]   (no args = all pages)"""
import json, sys
import el, wp
from build_globals import tpl
import build_home as home
import build_services as svc
from common import *
from sitemap import SERVICE_PAGES
from service_content import PAGES
import svc_layouts as L

DK2 = svc.DK2
META = {k: dict(label=l, url=u, icon=ic, summary=sm, photo=ph) for k, l, u, ic, sm, ph in SERVICE_PAGES}


def wrap(name, kids, **kw):
    kw.setdefault('pad', (60, 32))
    kw.setdefault('pad_mobile', (40, 22))
    return C(name, kids, tag='section', w=cu('min(1300px, 100%)'), mar=(0, 'auto'), cls='bb-sys ' + kw.pop('cls', ''), **kw)


def sec_list(head, em, items):
    cards = [C(t, [ICON('check', 18, color=DK2, bg=YEL, box=32, radius=8, name='Tick', w='auto'),
                   C('Text', [H(t, 'h3', DK2, S(15, 800, 21, tt='uppercase'), name='Title')] +
                     ([H(d, 'p', '#667074', S(13, 400, 20), mar=(6, 0, 0, 0), name='Text')] if d else []), w='auto', grow=True,
                     cls='bb-shrink')],
               d='row', ai='flex-start', gap=14, pad=20, bg=PAPER, radius=10, border=(1, '#E4E7E3'), cls='bb-svc-item')
             for t, d in items]
    return wrap(head, [svc.title(head, em),
                       C('Grid', cards, grid='repeat(3, minmax(0, 1fr))', grid_tablet='repeat(2, minmax(0, 1fr))', grid_mobile='1fr',
                         rows='auto', rows_tablet='auto', rows_mobile='auto', gap=14)])


def sec_signs(head, items, photo, ic='triangle-alert', flip=False):
    left = C('Photo', [
        IMG(photo, w=pct(100), h=cu('100%'), fit='cover', alt='', name='Photo', cls='bb-sm-card-img'),
        C('Copy', [H('KNOW THE SIGNS' if ic != 'check' else 'WHAT YOU GET', 'p', YEL, S(11, 800, 16.5, 1.76), name='Eyebrow'),
                   H(head, 'h2', PAPER, S(34, 850, 1.08, -1.2, 'uppercase', size_m=28, ls_m=-0.8), mar=(12, 0, 0, 0), name='Title')],
          z=1),
    ], jc='flex-end', minh=380, minh_mobile=260, pad=34, pad_mobile=26, radius=12, ov=True, bg='#172024', cls='bb-sm-book-photo')
    lst = C('Checklist', [
        C(t[:30], [ICON('check' if ic == 'check' else 'circle-alert', 20, color=DK2 if ic == 'check' else '#B42318', name='Icon',
                        w='auto'),
                   H(t, 'p', DK2, S(15, 600, 23), name='Text', cls='bb-shrink')],
          d='row', ai='flex-start', gap=14, pad=(16, 0), border=(dims(0, 0, 1, 0), '#DCE0D0'))
        for t in items] + [BTN('Book an inspection', '#book', S(13, 800, 19.5), color=DK2, bg=YEL, ic='arrow-up-right', ic_size=16,
                               pad=(14, 22), radius=6, mar=(24, 0, 0, 0), name='Book')],
        pad=(30, 34), pad_mobile=(20, 22), bg='#F3F3E7', radius=12, jc='center')
    return wrap(head, [L._grid2(left, lst, flip, ratio=('0.9fr', '1.1fr'), gap=20, ai='stretch')])


def sec_steps(head, em, items):
    def step(i, t, p):
        return C(t, [H(f'{i:02d}', 'span', '#5E6763', S(12, 800, 18, 1.44), name='Number'),
                     H(t, 'h3', DK2, S(17, 800, 24, tt='uppercase'), mar=(10, 0, 10, 0), name='Title'),
                     H(p, 'p', '#667074', S(13, 400, 21), name='Text')], pad=(20, 0, 0, 0), border=(dims(2, 0, 0, 0), YEL))
    n = len(items)
    return wrap(head, [svc.title(head, em),
                       C('Steps', [step(i + 1, *s) for i, s in enumerate(items)], grid=f'repeat({min(n, 4)}, minmax(0, 1fr))',
                         grid_tablet='repeat(2, minmax(0, 1fr))', grid_mobile='1fr', rows='auto', rows_tablet='auto',
                         rows_mobile='auto', gap=24)])


def sec_text(head, paras, photo, flip=False):
    return wrap(head, [L._grid2(*[
        C('Copy', [H(head, 'h2', DK2, S(34, 850, 1.08, -1.2, 'uppercase', size_m=28, ls_m=-0.8), name='Title')] +
          [T(f'<p>{p}</p>', '#4B5558', S(15, 400, 26), mar=(16, 0, 0, 0), name='Text') for p in paras] +
          [C('Actions', [svc.yellow_btn('Call ' + PHONE, TEL, ic='phone', name='Call'),
                         BTN('Book online', '#book', S(13, 800, 19.5), color=DK2, bg='rgba(0,0,0,0)', pad=(14, 22), radius=6,
                             border=(1, DK2), hover_bg=DK2, hover_color=PAPER, name='Book')],
             d='row', wrap='wrap', gap=12, mar=(24, 0, 0, 0))],
          jc='center', pad=(10, 0)),
        IMG(photo, w=pct(100), h=cu('100%'), fit='cover', alt='', radius=12, name='Photo', cls='bb-fill-img'),
    ], flip, ratio=('1fr', '1fr'), gap=40, ai='stretch')])


def sec_rich(head, html, photo=None):
    """Long-form copy block: H2 + rich text (paragraphs, lists, links); optional photo beside it."""
    copy = C('Copy', [H(head, 'h2', DK2, S(34, 850, 1.1, -1.1, 'uppercase', size_m=26, ls_m=-0.6), name='Title'),
                      T(html, '#3F4A4D', S(16, 400, 27, size_m=15, lh_m=25), mar=(16, 0, 0, 0), name='Text', cls='bb-rich')],
              jc='center')
    if not photo:
        return wrap(head, [C('Narrow', [copy], w=cu('min(860px, 100%)'))], pad=(44, 32), pad_mobile=(30, 22))
    return wrap(head, [C('Grid', [copy, IMG(photo, w=pct(100), h=cu('100%'), fit='cover', alt='', radius=12, name='Photo',
                                            cls='bb-fill-img')],
                         grid='1.15fr 0.85fr', grid_tablet='1fr', grid_mobile='1fr', rows='auto', rows_tablet='auto', rows_mobile='auto',
                         gap=44, gap_mobile=22, ai='stretch')], pad=(44, 32), pad_mobile=(30, 22))


# ---- Long-form doc sections: three looks so consecutive text blocks never read as one wall of copy (Nov 2026) ----
def _icon_for(head, default):
    h = head.lower()
    for words, ic in ((('why choose',), 'badge-check'), (('cost', 'price', 'how much'), 'clipboard-check'),
                      (('how often', 'when should', 'schedule', 'km'), 'calendar-days'),
                      (('winter', 'calgary', 'season', 'roads', 'driving conditions'), 'snowflake'),
                      (('sign', 'warning', 'problem', 'overdue', 'overheat'), 'circle-alert'),
                      (('diagnos', 'inspection', 'what happens', 'check engine', 'vs', 'difference', 'guesswork'), 'scan-search'),
                      (('warranty', 'protect'), 'shield-check'), (('prevent', 'maintenance', 'service'), 'timer-reset')):
        if any(w in h for w in words):
            return ic
    return default


def _badge(ic):
    return ICON(ic, 22, color=DK2, bg=YEL, box=52, radius=14, name='Icon', w='auto')


def _eyebrow(txt):
    return H(txt, 'p', '#7A6A00', S(11, 800, 16.5, 1.76), name='Eyebrow', cls='bb-nowrap')


def sec_feature(head, html, ic, eyebrow, flip=False, tint=False):
    """Editorial split: sticky icon + heading on the left, copy in a white card on the right."""
    side = C('Side', [_badge(ic), _eyebrow(eyebrow),
                      H(head, 'h2', DK2, S(34, 850, 1.1, -1.1, 'uppercase', size_m=26, ls_m=-0.6), name='Title'),
                      H(f'Questions? Talk to a technician: <strong>{PHONE}</strong>', 'p', '#4B5558', S(14, 500, 21), href=TEL,
                        mar=(6, 0, 0, 0), name='Ask', cls='bb-ask')],
             gap=14, cls='bb-sticky-side')
    card = C('Card', [T(html, '#3F4A4D', S(16, 400, 27, size_m=15, lh_m=25), name='Text', cls='bb-rich')],
             pad=(34, 38), pad_mobile=(24, 20), bg='#F3F4EE' if tint else PAPER, radius=18,
             **({} if tint else {'border': (1, '#E4E7E3')}), cls='bb-feature-card' + (' bb-feature-tint' if tint else ''))
    return wrap(head, [L._grid2(side, card, flip, gap=48)], pad=(44, 32), pad_mobile=(30, 22))


def sec_photo(head, html, photo, ic, eyebrow, left=False):
    """Copy beside a workshop photo (yellow offset frame); photo side alternates down the page, photo first on mobile."""
    copy = C('Copy', [_badge(ic), _eyebrow(eyebrow),
                      H(head, 'h2', DK2, S(34, 850, 1.1, -1.1, 'uppercase', size_m=26, ls_m=-0.6), name='Title'),
                      T(html, '#3F4A4D', S(16, 400, 27, size_m=15, lh_m=25), mar=(4, 0, 0, 0), name='Text', cls='bb-rich')],
             gap=12, jc='center', cls='bb-photo-copy')
    pic = C('Photo', [IMG(photo, w=pct(100), h=cu('100%'), fit='cover', alt=head, radius=16, name='Photo', cls='bb-fill-img')],
            minh=360, minh_mobile=220, cls='bb-photo-frame' + (' bb-photo-left' if left else ''))
    kids = [pic, copy] if left else [copy, pic]
    return wrap(head, [C('Grid', kids, grid='0.9fr 1.1fr' if left else '1.1fr 0.9fr', grid_tablet='1fr', grid_mobile='1fr',
                         rows='auto', rows_tablet='auto', rows_mobile='auto', gap=56, gap_tablet=26, gap_mobile=22, ai='stretch',
                         cls='bb-photo-grid')], pad=(48, 32), pad_mobile=(30, 22))


def sec_why(head, html, eyebrow):
    """"Why choose Busy Bee" as a dark band: heading + actions left, the doc's reasons as tick cards right."""
    left = C('Side', [_badge('badge-check'), H('WHY BUSY BEE', 'p', YEL, S(11, 800, 16.5, 1.76), name='Eyebrow'),
                      H(head, 'h2', PAPER, S(34, 850, 1.1, -1.1, 'uppercase', size_m=26, ls_m=-0.6), name='Title'),
                      C('Actions', [svc.yellow_btn('Book online', '#book', name='Book'),
                                    BTN('Call ' + PHONE, TEL, S(13, 800, 19.5), color=PAPER, bg='rgba(0,0,0,0)', ic='phone',
                                        ic_pos='before', ic_size=16, pad=(14, 22), radius=6, border=(1, 'rgba(255,255,255,0.45)'),
                                        hover_bg=PAPER, hover_color=DK2, name='Call')],
                        d='row', wrap='wrap', gap=12, mar=(10, 0, 0, 0))], gap=14, cls='bb-sticky-side')
    right = C('Copy', [T(html, '#D5DADB', S(16, 400, 27, size_m=15, lh_m=25), name='Text', cls='bb-rich')])
    inner = C('Band', [C('Grid', [left, right], grid='0.8fr 1.2fr', grid_tablet='1fr', grid_mobile='1fr', rows='auto',
                         rows_tablet='auto', rows_mobile='auto', gap=48, gap_tablet=24, ai='start')],
              pad=(48, 48), pad_mobile=(30, 20), bg=DK2, radius=22, cls='bb-why')
    return wrap(head, [inner], pad=(30, 32), pad_mobile=(24, 14))


GENERIC = ['busy-bee-repair-bay-calgary', 'busy-bee-service-bays-calgary', 'engine-repair-audi-calgary', 'pickup-truck-repair-calgary',
           'bmw-repair-calgary', 'mercedes-repair-calgary', 'busy-bee-auto-repair-storefront-calgary',
           'busy-bee-auto-repair-calgary-workshop-hero']
from photo_plan import PLAN as _PLAN, SHOP as _SHOP
PHOTO_POOL = {k: v['pool'] + _SHOP for k, v in _PLAN.items()}  # service photos first, then shop shots; no repeats per page


def dress(key, sections):
    """Plan the page: give plain 'rich' sections a look, pick a layout for every 'cards' block (never the same twice in a row)
    and alternate the heading side of every two-column section (L, R, L, R …).  Returns [(section tuple, render options)]."""
    c, m = PAGES[key], META[key]
    hero = c['photos'][0]
    used = {hero} | {s[3] for s in sections if s[0] == 'rich' and len(s) > 3 and s[3]}
    pool = list(dict.fromkeys(p for p in PHOTO_POOL.get(key, []) if p not in used))
    eyebrow = m['label'].upper().replace('&', '&amp;')
    out, n, feats = [], 0, 0
    for s in sections:
        if s[0] != 'rich':
            out.append([s, {}])
            continue
        head, html = s[1], s[2]
        fixed = s[3] if len(s) > 3 else None
        if 'why choose' in head.lower():
            out.append([('why', head, html, eyebrow), {}])
            continue
        ic = _icon_for(head, m['icon'])
        if fixed == hero and pool:  # never show the hero photo twice on one page
            fixed = pool.pop(0)
        prev = out[-1][0][0] if out else None
        if fixed:
            out.append([('photo', head, html, fixed, ic, eyebrow), {}])
        elif (n % 2 == 0 or prev == 'feature') and pool and '<table' not in html:
            out.append([('photo', head, html, pool.pop(0), ic, eyebrow), {}])
        else:
            out.append([('feature', head, html, ic, eyebrow), {'tint': feats % 2 == 1}])
            feats += 1
        n += 1
    # card blocks → layouts
    card_items = [o for o in out if o[0][0] == 'cards']
    for o, lay in zip(card_items, L.pick_layouts([o[0][3] for o in card_items])):
        o[1]['layout'] = lay
        if lay == 'accordion' and pool:
            o[1]['photo'] = pool.pop(0)
    # heading side alternation over every two-column section
    side_right = False
    for o in out:
        k = o[0][0]
        two = k in ('photo', 'feature', 'signs', 'text') or (k == 'cards' and o[1].get('layout') in L.TWO_COL)
        if not two:
            continue
        o[1]['flip'] = side_right
        side_right = not side_right
    return [tuple(o) for o in out]


def render_cards(s, opts, label, ic):
    _, head, intro, cards, *rest = s
    outro = rest[1] if len(rest) > 1 else None
    return L.CARD_LAYOUTS[opts['layout']](head, intro, cards, outro, label, L.icon_for(head, 0, ic), flip=opts.get('flip', False),
                                          photo=opts.get('photo'))


def sec_cards(head, intro, cards, numbered=True, outro=None, cols=3):
    """H2 + intro + grid of cards (title + rich text), optionally numbered."""
    items = []
    for i, (t, html) in enumerate(cards, 1):
        top = [H(f'{i:02d}', 'span', DK2, S(13, 850, 18, 1), pad=(6, 10), name='Number', w='auto', cls='bb-card-num')] if numbered else []
        items.append(C(t[:40], top + [H(t, 'h3', DK2, S(18, 850, 24, -0.2, 'uppercase', size_m=16, lh_m=22), mar=(12 if numbered else 0, 0, 10, 0),
                                        name='Title'),
                                      T(html, '#4B5558', S(14.5, 400, 24), name='Text', cls='bb-rich')],
                       pad=(24, 24), pad_mobile=20, bg=PAPER, radius=14, border=(1, '#E4E7E3'), cls='bb-copy-card'))
    kids = [H(head, 'h2', DK2, S(34, 850, 1.1, -1.1, 'uppercase', size_m=26, ls_m=-0.6), name='Title')]
    if intro:
        kids.append(T(intro, '#3F4A4D', S(16, 400, 27, size_m=15, lh_m=25), mar=(14, 0, 0, 0), w=cu('min(860px, 100%)'), name='Intro',
                      cls='bb-rich'))
    kids.append(C('Cards', items, grid=f'repeat({cols}, minmax(0, 1fr))', grid_tablet='repeat(2, minmax(0, 1fr))', grid_mobile='1fr',
                  rows='auto', rows_tablet='auto', rows_mobile='auto', gap=16, mar=(26, 0, 0, 0)))
    if outro:
        kids.append(T(outro, '#3F4A4D', S(16, 400, 27, size_m=15, lh_m=25), mar=(22, 0, 0, 0), w=cu('min(860px, 100%)'), name='Outro',
                      cls='bb-rich'))
    return wrap(head, kids, pad=(44, 32), pad_mobile=(30, 22))


def sec_callout(head, text):
    return wrap(head, [C('Callout', [
        ICON('shield-check', 30, color=DK2, name='Icon', w='auto', cls='bb-sw16'),
        C('Copy', [H(head, 'h2', DK2, S(26, 850, 1.15, -0.8, 'uppercase', size_m=22), name='Title'),
                   T(text if text.startswith('<') else f'<p>{text}</p>', DK2, S(15, 400, 25), mar=(10, 0, 0, 0), name='Text',
                     cls='bb-rich')], w='auto', grow=True, cls='bb-shrink'),
    ], d='row', d_mobile='column', ai='flex-start', gap=22, pad=(32, 36), pad_mobile=26, bg=YEL, radius=12, cls='bb-callout')], pad=(30, 32),
        pad_mobile=(24, 22))


def sec_prices(head, rows):
    items = [{'_id': el.uid(), 'title': t, 'price': p, 'item_description': d, 'link': {'url': '#book'}} for t, p, d in rows]
    pl = W('price-list', 'Prices', price_list=items, heading_color=DK2, price_color=DK2, description_color='#667074',
           separator_style='dotted', separator_weight=px(2), separator_color='#C9CFC6', **{('heading_' + k): v for k, v in
                                                                                         S(17, 800, 24, tt='uppercase').items()},
           **{('price_' + k): v for k, v in S(20, 850, 26).items()}, **{('description_' + k): v for k, v in S(13, 400, 20).items()},
           cls='bb-price-list')
    return wrap(head, [C('Box', [H(head, 'h2', DK2, S(30, 850, 1.1, -1, 'uppercase', size_m=24), mar=(0, 0, 20, 0), name='Title'), pl,
                                 T('<p>Final pricing depends on your vehicle. You always approve the estimate before work starts.</p>',
                                   '#667074', S(12, 400, 19), mar=(14, 0, 0, 0), name='Note')],
                         pad=(32, 36), pad_mobile=24, bg=PAPER, radius=12, border=(1, '#E4E7E3'), w=cu('min(820px, 100%)'),
                         mar=(0, 'auto'))])


def related(keys):
    cards = [svc.card(META[k]['label'], META[k]['icon'], META[k]['summary'], META[k]['photo'], href=META[k]['url']) for k in keys]
    return wrap('Related services', [svc.title('Related', 'services'),
                                     C('Grid', cards, grid=f'repeat({len(cards)}, minmax(0, 1fr))', grid_tablet='1fr', grid_mobile='1fr',
                                       rows='auto', rows_tablet='auto', rows_mobile='auto', gap=20),
                                     H('See all car repair services in Calgary ↗︎', 'p', DK2, S(13, 800, 20), href='/services/',
                                       align='center', mar=(24, 0, 0, 0), name='All services', cls='bb-underline-link')])


def aside(offer):
    ic, title, body = offer
    g = home.google_card()
    a = C('Aside', [g, C('Cards', [home.mini_card('Offer', ic, title, body, True),
                                   home.mini_card('Certified', 'shield-check', 'Certified techs',
                                                  'Parts &amp; labour warranty on most repairs', False)], d='row', gap=12, ai='stretch')],
          gap=12, cls='bb-aside')
    a['settings'].update({'width': px(280), 'width_tablet': cu('min(400px, 100%)'), 'width_mobile': pct(100)})
    return a


def faq_heading(c):
    """Doc FAQ heading ("Frequently Asked Questions About Tires in Calgary") with its topic in yellow; generic fallback."""
    h = c.get('faq_head')
    if not h:
        return 'Questions?<br><em>Clear answers.</em>'
    lead, _, topic = h.partition(' About ')
    if not topic:
        return f'<span class="bb-faq-long">{h}</span>'
    import h2_highlight
    w = h2_highlight.pick(topic)
    import re
    topic = re.sub(rf'\b({re.escape(w)})\b', r'<span class="bb-hl">\1</span>', topic, count=1, flags=re.I) if w else topic
    return f'<span class="bb-faq-long">{lead} about {topic}</span>'


def build(key):
    c, m = PAGES[key], META[key]
    el.seed('svc-' + key)
    label = m['label'].upper().replace('&', '&amp;')
    kinds = {'list': lambda s, o: sec_list(*s[1:]),
             'signs': lambda s, o: sec_signs(s[1], s[2], c['photos'][-1], *s[3:], flip=o.get('flip', False)),
             'steps': lambda s, o: sec_steps(*s[1:]), 'text': lambda s, o: sec_text(*s[1:], flip=o.get('flip', False)),
             'callout': lambda s, o: sec_callout(*s[1:]), 'prices': lambda s, o: sec_prices(*s[1:]),
             'rich': lambda s, o: sec_rich(*s[1:]), 'cards': lambda s, o: render_cards(s, o, label, m['icon']),
             'feature': lambda s, o: sec_feature(*s[1:], flip=o.get('flip', False), tint=o.get('tint', False)),
             'photo': lambda s, o: sec_photo(*s[1:], left=o.get('flip', False)), 'why': lambda s, o: sec_why(*s[1:])}
    hero = svc.hero(h1=c['h1'], intro=c['intro'], eyebrow=c['eyebrow'], slides=[(p, '') for p in c['photos'][:1]],
                    actions=[svc.yellow_btn(c['cta'], '#book', name='Primary CTA'),
                             BTN('Call ' + PHONE, TEL, S(13, 800, 19.5), color=PAPER, bg='rgba(0,0,0,0)', ic='phone', ic_pos='before',
                                 ic_size=16, pad=(14, 22), radius=6, border=(1, 'rgba(255,255,255,0.5)'), hover_bg=PAPER, hover_color=DK2,
                                 name='Call')],
                    aside=aside(c['offer']), select=False)
    body = [hero, C('Spacer', [], minh=24)]
    body += [kinds[s[0]](s, o) for s, o in dress(key, c['sections'])]
    body += [tpl('reasons'), tpl('booking'),
             svc.faq(c['faqs'], eyebrow=m['label'].upper().replace('&', '&amp;') + ' FAQS', heading=faq_heading(c)),
             related(c['related']), tpl('gallery'), tpl('location'), tpl('reviews')]
    return el.book_popup(body, json.load(open('ids.json'))['popup_book'])


def publish(key):
    c, m = PAGES[key], META[key]
    ids = json.load(open('ids.json'))
    k = 'page_' + key
    slug = m['url'].strip('/')
    if k not in ids:
        d = wp.post('wp/v2/pages', {'title': m['label'], 'slug': slug, 'status': 'publish',
                                    'template': 'elementor_header_footer'})
        ids[k] = d['id']
        json.dump(ids, open('ids.json', 'w'), indent=1)
    pid = ids[k]
    el.save('pages', pid, build(key), page_settings=svc.PAGE_SETTINGS,
            extra={'template': 'elementor_header_footer', 'title': seo_page_title(c['seo_title']), 'slug': slug, 'parent': 0,
                   'excerpt': c['meta']})
    el.regen(pid)
    print(key, pid, wp.get(f'wp/v2/pages/{pid}?_fields=link')['link'])


def seo_page_title(t):
    """Yoast renders "<page title> - Busy Bee Auto Repair"; the doc's SEO title minus its brand suffix gets that close to the
    doc (exact titles + meta descriptions go in via Yoast → Tools → Bulk editor, list in HANDOFF.md)."""
    return t.rsplit(' | Busy Bee', 1)[0]


if __name__ == '__main__':
    for key in (sys.argv[1:] or [k for k, *_ in SERVICE_PAGES]):
        publish(key)
