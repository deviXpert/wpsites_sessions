"""Service-page section layouts, v3 (Dec 2026 review).
Rules (client feedback):
  * no equal-height boxed card grids holding uneven text – each 'cards' block is rendered in one of four layouts picked from its
    content and never the same layout twice in a row on a page:
      tabs       – vertical icon tabs (native Nested Tabs), one panel per item: long items with lists
      accordion  – sticky heading + photo beside an icon-numbered native accordion: long items, used when tabs just ran
      rows       – sticky heading beside a single column of icon rows: any length / odd counts
      icons      – icon grid of soft tiles: short items in counts of 2, 3, 4 or 6
  * two-column sections alternate the side the heading sits on (L, R, L, R …) all the way down the page.
  * icons everywhere a topic can be read from the title (ICON_RULES).
All widgets are native Elementor (Nested Tabs, Accordion, Heading, Text Editor, Icon, Image) so text, icons and images stay editable."""
import re
import el
from common import *

DK2 = '#192124'
MUTED = '#3F4A4D'
LINE = '#E4E7E3'

ICON_RULES = [
    (('check engine', 'warning light', 'dashboard light', 'dash light', 'warning'), 'triangle-alert'),
    (('misfir', 'rough idl', 'idle'), 'activity'),
    (('knock', 'tick', 'noise', 'sound', 'squeal', 'grind', 'clunk', 'rattle', 'whin', 'hum'), 'audio-lines'),
    (('overheat', 'temperature', 'coolant', 'radiator', 'cooling', 'thermostat'), 'thermometer'),
    (('smoke', 'exhaust', 'emission'), 'cloud'),
    (('water pump',), 'waves'),
    (('oil leak', 'leak', 'fluid', 'puddle', 'drip'), 'droplets'),
    (('synthetic', 'conventional', 'high-mileage', 'blend', 'oil'), 'droplet'),
    (('spark', 'ignition', 'coil'), 'zap'),
    (('timing', 'belt', 'chain'), 'cog'),
    (('throttle', 'intake', 'air filter', 'airflow', 'cabin filter', 'filter'), 'filter'),
    (('fuel', 'economy', 'mileage drop'), 'fuel'),
    (('starter', 'start', 'crank', 'ignition switch', 'key'), 'key-round'),
    (('terminal', 'corrosion', 'connection', 'wiring', 'wire', 'fuse', 'relay', 'short'), 'plug-zap'),
    (('battery', 'charging', 'alternator', 'voltage'), 'battery-charging'),
    (('sensor', 'module', 'computer', 'scan', 'code'), 'radar'),
    (('light', 'bulb', 'headlight', 'lamp'), 'lightbulb'),
    (('heat', 'a/c', 'air condition', 'climate', 'fan', 'blower', 'defrost'), 'fan'),
    (('brake', 'pad', 'rotor', 'caliper', 'abs', 'pedal', 'stopping'), 'disc-3'),
    (('vibrat', 'shak', 'wobble', 'shimmy'), 'vibrate'),
    (('alignment', 'steering', 'pull', 'drift', 'wander', 'crooked'), 'move-horizontal'),
    (('suspension', 'shock', 'strut', 'spring', 'bushing', 'ball joint', 'control arm', 'sway', 'bounce', 'sag', 'tie rod',
      'bearing'), 'arrow-down-up'),
    (('transmission', 'shift', 'clutch', 'gear', 'slip', 'cvt', 'differential', 'drivetrain'), 'settings-2'),
    (('tire', 'tread', 'wheel', 'rotation', 'balanc', 'puncture', 'flat', 'tpms', 'pressure'), 'circle-dot'),
    (('pothole', 'road', 'gravel'), 'construction'),
    (('winter', 'cold', 'snow', 'season', 'ice'), 'snowflake'),
    (('power', 'accelerat', 'performance', 'sluggish', 'hesitat'), 'gauge'),
    (('cost', 'price', 'estimate', 'quote', 'budget', 'afford'), 'receipt'),
    (('warranty', 'protect', 'guarantee'), 'shield-check'),
    (('schedule', 'interval', 'how often', 'km', 'maintenance', 'tune', 'routine', 'regular'), 'calendar-check'),
    (('inspection', 'inspect', 'diagnos', 'check', 'test', 'assess', 'find'), 'scan-search'),
    (('safety', 'safe', 'emergency', 'immediate'), 'life-buoy'),
    (('repair', 'replace', 'install', 'rebuild', 'service'), 'wrench'),
]
FALLBACK = ['wrench', 'scan-search', 'shield-check', 'clipboard-list', 'cog', 'gauge', 'list-checks', 'search-check']


def icon_for(title, i=0, default=None):
    t = title.lower()
    for words, ic in ICON_RULES:
        if any(w in t for w in words):
            return ic
    return default or FALLBACK[i % len(FALLBACK)]


def plain_len(html):
    return len(re.sub(r'<[^>]+>', '', html or ''))


def _wrap(name, kids, **kw):
    kw.setdefault('pad', (56, 32))
    kw.setdefault('pad_mobile', (36, 20))
    return C(name, kids, tag='section', w=cu('min(1300px, 100%)'), mar=(0, 'auto'), cls='bb-sys ' + kw.pop('cls', ''), **kw)


def eyebrow(txt, color='#7A6A00'):
    return C('Eyebrow', [C('Dot', [], w=8, minh=8, bg=YEL, radius=8), H(txt, 'p', color, S(11, 800, 16.5, 1.76), name='Eyebrow',
                                                                       cls='bb-nowrap')], d='row', ai='center', gap=10, w='auto')


def badge(ic, size=22, box=52, dark=False):
    return ICON(ic, size, color=YEL if dark else DK2, bg=DK2 if dark else YEL, box=box, radius=14, name='Icon', w='auto')


def h2(text, color=DK2, **kw):
    return H(text, 'h2', color, S(36, 850, 1.08, -1.1, 'uppercase', size_m=27, ls_m=-0.6), name='Title', **kw)


def rich(html, color=MUTED, size=16, lh=27, **kw):
    return T(html, color, S(size, 400, lh, size_m=15, lh_m=25), name=kw.pop('name', 'Text'), cls='bb-rich ' + kw.pop('cls', ''), **kw)


def call_link():
    return H(f'Questions? Talk to a technician: <strong>{PHONE}</strong>', 'p', '#4B5558', S(14, 500, 21), href=TEL, name='Ask',
             cls='bb-ask')


def _grid2(a, b, flip, ratio=('0.82fr', '1.18fr'), **kw):
    """Two columns; `a` is the heading column.  flip=True puts the heading column on the right on desktop (it stays first
    on tablet/mobile via CSS order)."""
    kids = [b, a] if flip else [a, b]
    grid = f'{ratio[1]} {ratio[0]}' if flip else f'{ratio[0]} {ratio[1]}'
    return C('Grid', kids, grid=grid, grid_tablet='1fr', grid_mobile='1fr', rows='auto', rows_tablet='auto', rows_mobile='auto',
             gap=kw.pop('gap', 56), gap_tablet=24, gap_mobile=20, ai=kw.pop('ai', 'start'),
             cls='bb-split' + (' bb-split-flip' if flip else ''), **kw)


# ------------------------------------------------------------------------------------------------ card layouts
def pick_layouts(card_secs):
    """card_secs: list of card lists in page order → layout names, never the same twice in a row."""
    out, prev, seen = [], None, set()
    for cards in card_secs:
        n = len(cards)
        L = [plain_len(h) for _, h in cards]
        lists = any('<li' in h for _, h in cards)
        long_ = max(L) > 380 or lists
        if long_ and 3 <= n <= 8:
            order = ['tabs', 'accordion', 'rows']
        elif n in (2, 3, 4, 6) and max(L) <= 340:
            order = ['icons', 'rows']
        else:
            order = ['rows', 'accordion', 'tabs'] if n <= 8 else ['rows', 'icons']
        choice = next((o for o in order if o != prev and o not in seen), None) or next((o for o in order if o != prev), order[0])
        out.append(choice)
        prev = choice
        seen.add(choice)
    return out


def head_block(head, intro, label, ic, center=False, dark=False):
    kids = [badge(ic, dark=dark), eyebrow(label), h2(head, mar=(2, 0, 0, 0))]
    if intro:
        kids.append(rich(intro, mar=(4, 0, 0, 0), name='Intro'))
    kw = dict(w=cu('min(860px, 100%)'), mar=(0, 'auto')) if center else dict(w=cu('min(900px, 100%)'))
    return C('Heading', kids, gap=12, ai='center' if center else 'flex-start', cls='bb-head-block' + (' bb-center' if center else ''),
             **kw)


def cards_tabs(head, intro, cards, outro, label, ic, **_):
    reps, panels = [], []
    n = len(cards)
    for i, (t, html) in enumerate(cards):
        ci = icon_for(t, i, ic)
        reps.append({'_id': el.uid(), 'tab_title': t, 'tab_icon': el.icon(ci), 'tab_icon_active': el.icon(ci)})
        panel = C('Panel', [
            C('Top', [badge(ci, 24, 56), H(f'{i + 1:02d} / {n:02d}', 'span', '#9AA5A8', S(13, 850, 18, 1), name='Count', w='auto')],
              d='row', jc='space-between', ai='center'),
            H(t, 'h3', DK2, S(24, 850, 1.15, -0.5, 'uppercase', size_m=20), mar=(18, 0, 12, 0), name='Title'),
            rich(html),
            C('Actions', [BTN('Book an inspection', '#book', S(13, 800, 19.5), color=DK2, bg=YEL, ic='arrow-up-right', ic_size=16,
                              pad=(13, 20), radius=6, hover_bg='#F2DC00', hover_color=DK2, name='Book'),
                          H(f'or call <strong>{PHONE}</strong>', 'p', '#4B5558', S(14, 500, 20), href=TEL, name='Call',
                            cls='bb-ask')], d='row', wrap='wrap', ai='center', gap=18, mar=(22, 0, 0, 0)),
        ], pad=(34, 38), pad_mobile=(22, 20), bg=PAPER, radius=20, border=(1, LINE), cls='bb-tab-panel bb-copy-panel')
        panel['isInner'] = True
        panel['settings']['_title'] = f'Tab panel · {t[:40]}'
        panels.append(panel)
    tabs = {'id': el.uid(), 'elType': 'widget', 'widgetType': 'nested-tabs', 'elements': panels, 'settings': {
        '_title': head[:40] + ' – tabs', 'tabs': reps, 'tabs_direction': 'inline-start', 'tabs_justify_horizontal': 'start',
        'tabs_justify_vertical': 'start', 'breakpoint_selector': 'mobile', '_css_classes': 'bb-svc-tabs bb-copy-tabs'}}
    kids = [head_block(head, intro, label, ic), C('Tabs wrap', [tabs], mar=(30, 0, 0, 0))]
    if outro:
        kids.append(rich(outro, mar=(22, 0, 0, 0), w=cu('min(860px, 100%)'), name='Outro'))
    return _wrap(head, kids, cls='bb-sec-tabs')


def cards_accordion(head, intro, cards, outro, label, ic, flip=False, photo=None, **_):
    side_kids = [badge(ic), eyebrow(label), h2(head)]
    if intro:
        side_kids.append(rich(intro, name='Intro'))
    if photo:
        side_kids.append(C('Photo', [IMG(photo, w=pct(100), h=cu('100%'), fit='cover', alt=head, radius=16, name='Photo',
                                         cls='bb-fill-img')], minh=220, mar=(8, 0, 0, 0), hide='m', cls='bb-acc-photo'))
    side_kids.append(call_link())
    side = C('Side', side_kids, gap=12, cls='bb-sticky-side')
    acc = W('accordion', head[:40] + ' – accordion',
            tabs=[{'_id': el.uid(), 'tab_title': f'<span class="bb-acc-n">{i + 1:02d}</span>{t}', 'tab_content': h}
                  for i, (t, h) in enumerate(cards)],
            selected_icon=el.icon('plus'), selected_active_icon=el.icon('minus'), icon_align='right', title_html_tag='h3',
            border_width=px(0), title_color=DK2, tab_active_color=DK2, icon_color=DK2, icon_active_color=DK2,
            title_padding=dims(20, 22), content_padding=dims(0, 22, 24, 22), content_color='#4B5558',
            **{('title_' + k): v for k, v in S(16, 800, 23, size_m=15, lh_m=22).items()},
            **{('content_' + k): v for k, v in S(15, 400, 26).items()}, cls='bb-sm-faq bb-faq-cards bb-copy-acc')
    right = C('Items', [acc] + ([rich(outro, mar=(18, 0, 0, 0), name='Outro')] if outro else []))
    return _wrap(head, [_grid2(side, right, flip)], cls='bb-sec-acc')


def cards_rows(head, intro, cards, outro, label, ic, flip=False, **_):
    side = C('Side', [badge(ic), eyebrow(label), h2(head)] + ([rich(intro, name='Intro')] if intro else []) + [call_link()],
             gap=12, cls='bb-sticky-side')
    rows = [C(t[:40], [badge(icon_for(t, i, ic), 20, 44),
                       C('Copy', [H(t, 'h3', DK2, S(18, 850, 24, -0.2, 'uppercase', size_m=16, lh_m=22), name='Title'),
                                  rich(h, size=15, lh=25, mar=(8, 0, 0, 0))], w='auto', grow=True, cls='bb-shrink')],
              d='row', ai='flex-start', gap=18, pad=(22, 0), border=(dims(0, 0, 1, 0), LINE), cls='bb-icon-row')
            for i, (t, h) in enumerate(cards)]
    right = C('Rows', rows + ([rich(outro, mar=(20, 0, 0, 0), name='Outro')] if outro else []), cls='bb-icon-rows')
    return _wrap(head, [_grid2(side, right, flip)], cls='bb-sec-rows')


def cards_icons(head, intro, cards, outro, label, ic, **_):
    n = len(cards)
    cols = 3 if n in (3, 6) else (4 if n == 4 else 2)
    tiles = [C(t[:40], [badge(icon_for(t, i, ic), 22, 52, dark=True),
                        H(t, 'h3', DK2, S(17, 850, 23, -0.2, 'uppercase', size_m=16, lh_m=22), mar=(18, 0, 8, 0), name='Title'),
                        rich(h, size=14.5, lh=24)],
               pad=(28, 26), pad_mobile=22, bg='#F3F4EE', radius=18, cls='bb-icon-tile')
             for i, (t, h) in enumerate(cards)]
    kids = [head_block(head, intro, label, ic, center=True),
            C('Tiles', tiles, grid=f'repeat({cols}, minmax(0, 1fr))', grid_tablet='repeat(2, minmax(0, 1fr))', grid_mobile='1fr',
              rows='auto', rows_tablet='auto', rows_mobile='auto', gap=16, mar=(32, 0, 0, 0))]
    if outro:
        kids.append(rich(outro, mar=(22, 0, 0, 0), w=cu('min(860px, 100%)'), name='Outro', cls='bb-center-text'))
    return _wrap(head, kids, cls='bb-sec-icons')


CARD_LAYOUTS = {'tabs': cards_tabs, 'accordion': cards_accordion, 'rows': cards_rows, 'icons': cards_icons}
TWO_COL = {'accordion', 'rows'}
