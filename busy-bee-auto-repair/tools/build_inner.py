"""Shared site chrome pieces: the native Elementor Pro Mega Menu (used by the site header, template 79) and the phone-only
sticky Call bar (used by the site footer, template 74).  Running this file applies header 79 / footer 74 to the entire site."""
import json
import el
import wp
from common import *
from el import uid
from sitemap import SERVICE_PAGES, PAGES, URL

DK2 = '#192124'


# ---------------------------------------------------------------- mega menu (native Elementor Pro "Menu" widget)
def service_link(label, url, ic, summary):
    return C(label, [ICON(ic, 20, color=DK2, bg='#FFF5A8', box=40, radius=10, name='Icon', w='auto', cls='bb-sw16'),
                     C('Text', [H(label.replace('&', '&amp;'), 'span', DK2, S(14, 800, 20), name='Name'),
                                H(summary, 'span', '#667074', S(12, 400, 17), mar=(3, 0, 0, 0), name='Summary')], w='auto', grow=True,
                       cls='bb-shrink')],
             d='row', ai='flex-start', gap=12, pad=10, radius=10, href=url, cls='bb-mega-link')


def mega_panel():
    links = C('Service links', [service_link(l, u, ic, s) for _, l, u, ic, s, _ in SERVICE_PAGES],
              grid='repeat(3, minmax(0, 1fr))', grid_tablet='1fr', grid_mobile='1fr', rows='auto', rows_tablet='auto',
              rows_mobile='auto', gap=4)
    feature = C('Help card', [
        H('NOT SURE WHAT’S WRONG?', 'p', YEL, S(10, 800, 15, 1.6), name='Eyebrow'),
        H('Book a diagnostic and get a clear answer.', 'p', PAPER, S(20, 800, 24, -0.4, 'uppercase'), mar=(10, 0, 14, 0), name='Title'),
        BTN('Book appointment', '#book', S(13, 800, 19.5), color=DK2, bg=YEL, ic='arrow-up-right', ic_size=16, pad=(12, 18), radius=6,
            name='Book'),
        H(PHONE, 'p', PAPER, S(14, 750, 21), href=TEL, mar=(14, 0, 0, 0), name='Phone'),
        H('All services ↗︎', 'p', YEL, S(12, 750, 18), href=URL['services'], mar=(18, 0, 0, 0), name='All services'),
    ], pad=24, bg=DK2, radius=12, hide='tm')
    return C('Services mega panel', [links, feature], grid='minmax(0, 1fr) 260px', grid_tablet='1fr', grid_mobile='1fr', rows='auto',
             rows_tablet='auto', rows_mobile='auto', gap=16, pad=16, pad_tablet=(4, 0), pad_mobile=(4, 0), bg=PAPER, radius=16,
             cls='bb-mega-panel')


GROUP_ICON = {'European': 'car-front', 'Asian': 'car', 'Domestic': 'truck'}


def brand_logo(b, size=20, box=34):
    if b.get('logo_icon'):
        return ICON(b['logo_icon'], size, color=DK2, bg='#F3F4F1', box=box, radius=8, name='Logo', w='auto', cls='bb-brand-mark')
    if b.get('logo_img'):
        return C('Logo', [IMG(b['logo_img'], w=box - 8, h=box - 12, fit='contain', alt=b['name'] + ' logo', name='Logo')],
                 w=box, minh=box, ai='center', jc='center', bg='#F3F4F1', radius=8, cls='bb-brand-mark bb-brand-img')
    return None


def brand_link(b):
    logo = brand_logo(b)
    return C(b['name'], ([logo] if logo else []) + [H(b['name'], 'span', DK2, S(13.5, 750, 18), name='Name')],
             d='row', ai='center', gap=10, pad=(6, 8), radius=8, href=f"/brands/{b['slug']}/", cls='bb-mega-link bb-mega-brand' + ('' if logo else ' bb-nologo'))


def brands_panel():
    from brands import BRANDS
    cols = []
    for g, lead in (('European', 'German, Swedish, Italian &amp; British'), ('Asian', 'Japanese &amp; Korean'),
                    ('Domestic', 'Trucks, SUVs &amp; family cars')):
        items = [b for b in BRANDS if b['group'] == g]
        cols.append(C(g + ' makes', [
            C('Head', [ICON(GROUP_ICON[g], 18, color=PAPER, bg=DK2, box=36, radius=10, name='Icon', w='auto'),
                       C('Text', [H(g + ' makes', 'span', DK2, S(13, 850, 18, 0.4, 'uppercase'), name='Title'),
                                  H(lead, 'span', '#667074', S(11.5, 400, 16), name='Lead')], w='auto')],
              d='row', ai='center', gap=10, pad=(0, 8, 10, 8), border=(dims(0, 0, 1, 0), '#EEF0EE'), mar=(0, 0, 6, 0)),
            C('Links', [brand_link(b) for b in items], grid='repeat(2, minmax(0, 1fr))', rows='auto', gap=2),
        ], cls='bb-mega-brandcol'))
    grid = C('Brand columns', cols, grid='repeat(3, minmax(0, 1fr))', grid_tablet='1fr', grid_mobile='1fr', rows='auto',
             rows_tablet='auto', rows_mobile='auto', gap=18)
    feature = C('Help card', [
        ICON('globe', 22, color=DK2, bg=YEL, box=44, radius=12, name='Icon', w='auto'),
        H('34 MAKES. ONE SHOP.', 'p', YEL, S(10, 800, 15, 1.6), mar=(14, 0, 0, 0), name='Eyebrow'),
        H('Don’t see your make? Just ask.', 'p', PAPER, S(20, 800, 24, -0.4, 'uppercase'), mar=(10, 0, 14, 0), name='Title'),
        BTN('Call ' + PHONE, TEL, S(13, 800, 19.5), color=DK2, bg=YEL, ic='phone', ic_pos='before', ic_size=16, pad=(12, 18),
            radius=6, name='Call'),
        H('All vehicle brands ↗︎', 'p', YEL, S(12, 750, 18), href='/brands/', mar=(18, 0, 0, 0), name='All brands'),
    ], pad=24, bg=DK2, radius=12, hide='tm')
    return C('Brands mega panel', [grid, feature], grid='minmax(0, 1fr) 240px', grid_tablet='1fr', grid_mobile='1fr', rows='auto',
             rows_tablet='auto', rows_mobile='auto', gap=16, pad=18, pad_tablet=(4, 0), pad_mobile=(4, 0), bg=PAPER, radius=16,
             cls='bb-mega-panel bb-mega-brands')


def mega_menu(dark=False):
    items = [('Home', URL['home'], False), ('Services', URL['services'], 'services'), ('Brands', '/brands/', 'brands'),
             ('About', URL['about'], False), ('Blog', URL['blog'], False), ('Contact', URL['contact'], False)]
    panels = {'services': mega_panel, 'brands': brands_panel}
    kids = []
    for title, url, drop in items:
        kids.append({'id': uid(), 'elType': 'container', 'isInner': True, 'elements': [panels[drop]()] if drop else [],
                     'settings': {'content_width': 'full', '_title': title + ' dropdown'}})
    return {'id': uid(), 'elType': 'widget', 'widgetType': 'mega-menu', 'elements': kids, 'settings': {
        '_title': 'Main menu (mega)', 'menu_name': 'Main menu',
        'menu_items': [{'_id': uid(), 'item_title': t, 'item_link': {'url': u, 'is_external': '', 'nofollow': ''},
                        'item_dropdown_content': 'yes' if d else ''} for t, u, d in items],
        'open_on': 'hover', 'content_width': 'fit_to_content', 'content_horizontal_position': 'center', 'breakpoint_selector': 'tablet', 'item_layout': 'horizontal',
        'menu_toggle_icon_normal': icon('menu'), 'menu_toggle_icon_active': icon('x'),
        'menu_item_icon': icon('chevron-down'), 'menu_item_icon_active': icon('chevron-down'),
        '_css_classes': 'bb-mega' + (' bb-mega-dark' if dark else ''), '_flex_size': 'none'}}


# ---------------------------------------------------------------- phone call bar (lives in the site footer, template 74)
def callbar():
    """Phone-only sticky Call / Book bar (the SEO doc asks for a sticky tap-to-call button on mobile)."""
    return C('Mobile call bar', [
        BTN('Call ' + PHONE, TEL, S(14, 800, 20), color=DK2, bg=YEL, ic='phone', ic_pos='before', ic_size=16, pad=(14, 16), radius=30,
            name='Call', cls='bb-cb-call'),
        BTN('Book now', '#book', S(14, 800, 20), color=DK2, bg=PAPER, ic='calendar-days', ic_pos='before', ic_size=16, pad=(14, 16),
            radius=30, name='Book', cls='bb-cb-book'),
    ], d='row', gap=8, hide='dt', cls='bb-callbar')


def ensure_template(key, title, ttype):
    ids = json.load(open('ids.json'))
    if key not in ids:
        d = wp.post('wp/v2/elementor_library', {'title': title, 'status': 'publish',
                                                 'meta': {'_elementor_template_type': ttype, '_elementor_edit_mode': 'builder'}})
        ids[key] = d['id']
        json.dump(ids, open('ids.json', 'w'), indent=1)
    return ids[key]


def set_conditions(tid, conds):
    wp.req('PUT', f'elementor/v1/site-editor/templates-conditions/{tid}',
           {'conditions': [dict(type=t, name=n, sub_name=s, sub_id='') for t, n, s in conds]})


if __name__ == '__main__':
    # The site uses the home header (79) and footer (74) everywhere; retire the earlier inner header/footer templates.
    ids = json.load(open('ids.json'))
    for k in ('inner_header', 'inner_footer'):
        if k in ids:
            wp.req('DELETE', f"wp/v2/elementor_library/{ids.pop(k)}?force=true")
    json.dump(ids, open('ids.json', 'w'), indent=1)
    for t in (79, 74):
        set_conditions(t, [('include', 'general', '')])
