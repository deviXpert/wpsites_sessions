"""Services hub, 9 service pages, About and FAQs for Wassi Towing.

Copy comes from content/website-content.md (source of truth for words); layout and
styles from design/html/{services,service-template-flatbed-towing,about,faqs}.html.
Every service page shares the template's visual language but has its own middle
section built for that service's unique content (no city-swap/name-swap pages).
"""
import html as _html
from build import *          # lib helpers + span(), pill(), callband()
from services_data import SERVICES, ORDER

W = 1440                     # content width requested by the client

def band():
    """Global call band (Saved Template), inserted with the Template widget."""
    return full(widget('template', template_id='{{CALLBAND_ID}}'))

def sec(*children, **s):
    s.setdefault('pt_m', 56); s.setdefault('pb_m', 56); s.setdefault('boxed_width', px(W))
    return section(*children, **s)

def checklist_row(text_, box_bg=ORANGE, icon_c=NAVY, size=17):
    return con(
        con(icon('check', icon_c, 17, 3), width=px(30), width_mobile=px(30), min_height=px(30),
            border_radius=box(9), background_background='classic', background_color=box_bg,
            flex_justify_content='center', flex_align_items='center', _flex_size='none'),
        span(text_, NAVY, size, 400, lh=1.5, typography_font_size_mobile=px(16)),
        dir='row', flex_align_items='flex-start', flex_gap=gap(14), flex_wrap_mobile='nowrap')

def dark_row(ic, text_):
    """Navy 'call us when' style row."""
    return con(icon(ic, ORANGE, 24, 2.2), span(text_, WHITE, 17, 600, lh=1.45, typography_font_size_mobile=px(16)),
               dir='row', flex_align_items='center', flex_gap=gap(14), flex_wrap_mobile='nowrap',
               padding=box(18, 20), padding_mobile=box(16, 16), border_radius=box(16),
               background_background='classic', background_color=NAVY2)

def tick_item(text_, size=16):
    return con(icon('check', ORANGE_TXT, 18, 2.6), span(text_, NAVY, size, 400, lh=1.5),
               dir='row', flex_align_items='flex-start', flex_gap=gap(10), flex_wrap_mobile='nowrap')

def icon_tile(ic, size=56, radius=16, bg=NAVY, color=ORANGE, isz=28, sw=2):
    return con(icon(ic, color, isz, sw), width=px(size), width_mobile=px(size), min_height=px(size),
               border_radius=box(radius), background_background='classic', background_color=bg,
               flex_justify_content='center', flex_align_items='center', _flex_size='none')

def h3(t, color=NAVY, size=22, **s):
    return heading(t, 'h3', color, **typo(MONT, 800, size, 'normal'), **s)

def lead(t, color=MUTED, size=18, lh=1.6, **s):
    return body(t, color, size, lh, typography_font_size_mobile=px(min(size, 17)), **s)

def faq_accordion(items, first_open=True, schema=True, classes='wt-faq'):
    """Native Elementor Nested Accordion. items = [(question, answer_html)]."""
    rep = [{'_id': uid(), 'item_title': q, 'element_css_id': ''} for q, _ in items]
    kids = [con(text(a if a.startswith('<p') else f'<p>{a}</p>', MUTED, link_color=ORANGE_TXT,
                     link_hover_color=NAVY, _css_classes='wt-links',
                     **typo(INTER, 400, 17, 1.65, size_m=16)),
                padding=box(0, 56, 22, 4), padding_mobile=box(0, 8, 20, 4))
            for _, a in items]
    w = widget('nested-accordion', items=rep, title_tag='h3', faq_schema='yes' if schema else '',
               default_state='expanded' if first_open else 'all_collapsed', max_items_expended='one',
               accordion_item_title_position_horizontal='stretch', accordion_item_title_icon_position='end',
               accordion_item_title_icon=icon_value('plus', 2.6), accordion_item_title_icon_active=icon_value('minus', 2.6),
               accordion_item_title_space_between=px(0), accordion_item_title_distance_from_content=px(0),
               accordion_border_radius=box(0), accordion_padding=box(14, 4), accordion_padding_mobile=box(12, 2),
               accordion_background_normal_background='classic', accordion_background_normal_color='rgba(0,0,0,0)',
               accordion_background_hover_background='classic', accordion_background_hover_color='rgba(0,0,0,0)',
               accordion_background_active_background='classic', accordion_background_active_color='rgba(0,0,0,0)',
               accordion_border_normal_border='solid', accordion_border_normal_width=box(0, 0, 1, 0),
               accordion_border_normal_color=LINE,
               accordion_border_hover_border='solid', accordion_border_hover_width=box(0, 0, 1, 0),
               accordion_border_hover_color=LINE,
               accordion_border_active_border='solid', accordion_border_active_width=box(0, 0, 0, 0),
               accordion_border_active_color=LINE,
               content_border_border='solid', content_border_width=box(0, 0, 1, 0), content_border_color=LINE,
               content_padding=box(0),
               normal_title_color=NAVY, hover_title_color=ORANGE_TXT, active_title_color=NAVY,
               normal_icon_color=NAVY, hover_icon_color=NAVY, active_icon_color=NAVY,
               icon_size=px(16), icon_spacing=px(16),
               _css_classes=classes,
               **typo(INTER, 700, 18, 1.4, prefix='title_typography', size_m=17))
    w['elements'] = kids
    return w

# =============================================================================
# SERVICES HUB
# =============================================================================
def services_hub():
    S = SERVICES
    tiles = con(*[con(icon(S[k]['icon'], NAVY, 28, 2), width=px(64), width_mobile=px(56), min_height=px(64),
                      min_height_mobile=px(56), border_radius=box(18), background_background='classic',
                      background_color=WHITE, border_border='solid', border_width=box(1), border_color=LINE,
                      flex_justify_content='center', flex_align_items='center', html_tag='a',
                      link={'url': S[k]['url'], 'is_external': '', 'nofollow': ''},
                      _attributes=f"aria-label|{_html.unescape(S[k]['name'])}\ntitle|{_html.unescape(S[k]['name'])}",
                      background_hover_background='classic', background_hover_color=ORANGE_TINT,
                      css_classes='wt-tile')
                  for k in ORDER],
                container_type='grid',
                grid_columns_grid={'unit': 'custom', 'size': 'repeat(3, 64px)', 'sizes': []},
                grid_columns_grid_tablet={'unit': 'custom', 'size': 'repeat(3, 64px)', 'sizes': []},
                grid_columns_grid_mobile={'unit': 'custom', 'size': 'repeat(3, 56px)', 'sizes': []},
                grid_rows_grid={'unit': 'custom', 'size': 'auto', 'sizes': []},
                grid_rows_grid_tablet={'unit': 'custom', 'size': 'auto', 'sizes': []},
                grid_rows_grid_mobile={'unit': 'custom', 'size': 'auto', 'sizes': []},
                grid_gaps=gap(10), width=px('auto'), width_mobile=px('auto'))
    hero = sec(
        con(heading('TOWING &amp; ROADSIDE SERVICES IN CALGARY', 'h1', ORANGE_TXT,
                    **typo(MONT, 800, 14, 'normal', 0.14)),
            heading("Whatever stopped you, we've got the right truck for it", 'p', NAVY,
                    **typo(MONT, 900, 'clamp(2.4rem, 5vw, 4rem)', 1.02, style='italic'),
                    _element_width='initial', _element_custom_width=px(900), _element_width_mobile='inherit'),
            lead('From a dead battery in a Chinook Centre parking lot to a lowered sports car that needs a gentle '
                 'ride, every job gets the right equipment and an upfront price. We cover all of Calgary, every '
                 'quadrant, with flat deck tow trucks, wheel-lifts and fully stocked roadside vehicles.',
                 MUTED, 19, 1.55, _element_width='initial', _element_custom_width=px(680), _element_width_mobile='inherit'),
            flex_gap=gap(18), width=px(520), _flex_size='custom', _flex_grow=2, _flex_shrink=1),
        con(span('9 SERVICES, ONE CALL', MUTED, 13, 700, typography_letter_spacing=px(0.12, 'em')), tiles,
            flex_gap=gap(12), width=px(300), _flex_size='custom', _flex_grow=1, _flex_shrink=1),
        bg=BG, pt=72, pb=56, pt_m=40, pb_m=40, dir='row', flex_wrap='wrap', flex_gap=gap(40),
        flex_align_items='flex-end', border_border='solid', border_width=box(0, 0, 1, 0), border_color=LINE)

    def tab(label, f, active=False):
        return button(label, '#', bg=NAVY if active else WHITE, color=WHITE if active else NAVY, font=INTER,
                      weight=700, size=15, height=46, padx=20, radius=999, border_w=1.5,
                      border_c=NAVY if active else '#D5DBE3', attrs=f'data-wt-filter|{f}\nrole|button',
                      classes='wt-ftab')
    tabs = con(tab('All services', 'all', True), tab('Emergencies', 'emergency'), tab('Towing', 'towing'),
               tab('Quick fixes', 'quick'), tab('Planned moves', 'planned'),
               dir='row', flex_wrap='wrap', flex_gap=gap(10), _attributes='role|group\naria-label|Filter services')

    f = S['flatbed']
    featured = con(
        con(icon('truck', ORANGE, 260, 1.4), position='absolute', _offset_orientation_h='end', _offset_x_end=px(-30),
            _offset_orientation_v='end', _offset_y_end=px(-40), width=px('auto'), css_classes='wt-deco wt-o12'),
        icon_tile('truck', 84, 22, ORANGE, NAVY, 44, 2),
        con(span('MOST REQUESTED', ORANGE, 13, 800, MONT, typography_letter_spacing=px(0.14, 'em')),
            heading(f['name'], 'h2', WHITE, **typo(MONT, 900, 30, 1.1, style='italic', size_m=26)),
            span(f['card'] + ' Flat deck or wheel-lift, chosen for your vehicle.', ON_DARK, 17, 400, lh=1.55),
            flex_gap=gap(8), width=px(380), _flex_size='custom', _flex_grow=1, _flex_shrink=1),
        con(span('Get a price', NAVY, 16, 800, MONT), icon('arrow', NAVY, 18, 2.6),
            dir='row', flex_align_items='center', flex_gap=gap(10), padding=box(0, 22), min_height=px(54),
            border_radius=box(14), background_background='classic', background_color=ORANGE,
            width=px('auto'), width_mobile=px('auto'), css_classes='wt-cta'),
        dir='row', flex_wrap='wrap', flex_align_items='center', flex_gap=gap(28), flex_gap_mobile=gap(20),
        padding=box(34), padding_mobile=box(26, 22), border_radius=box(26), background_background='classic',
        background_color=NAVY, overflow='hidden', html_tag='a', link={'url': f['url'], 'is_external': '', 'nofollow': ''},
        _attributes=f"data-wt-cats|{f['cats']}", css_classes='wt-featured wt-card', animation='fadeInUp')

    cards = [featured]
    for i, k in enumerate(ORDER[1:]):
        s_ = S[k]
        emergency = 'emergency' in s_['cats']
        cards.append(con(
            con(icon_tile(s_['icon']),
                heading('Emergency' if emergency else 'Book ahead', 'span', ORANGE_TXT if emergency else MUTED,
                        **typo(INTER, 700, 12, 'normal'), _padding=box(6, 10), _border_radius=box(999),
                        _background_background='classic', _background_color=ORANGE_TINT if emergency else '#EEF1F5',
                        _element_width='auto'),
                dir='row', flex_justify_content='space-between', flex_align_items='flex-start', flex_gap=gap(12),
                flex_wrap_mobile='nowrap'),
            heading(s_['name'], 'h2', NAVY, **typo(MONT, 800, 21, 1.2)),
            span(s_['card'], MUTED, 16, 400, lh=1.55, _flex_size='grow'),
            con(con(icon('clock', MUTED, 16, 2), span(f"Typical arrival {s_['eta']}", MUTED, 13, 600),
                    dir='row', flex_align_items='center', flex_gap=gap(6), width=px('auto'), width_mobile=px('auto')),
                con(span('Get a price', ORANGE_TXT, 15, 800, MONT), icon('arrow', ORANGE_TXT, 18, 2.4),
                    dir='row', flex_align_items='center', flex_gap=gap(6), width=px('auto'), width_mobile=px('auto'),
                    css_classes='wt-cta-sm'),
                dir='row', flex_justify_content='space-between', flex_align_items='center', flex_gap=gap(10),
                flex_wrap_mobile='nowrap', padding=box(14, 0, 0, 0), border_border='solid',
                border_width=box(1, 0, 0, 0), border_color=LINE),
            flex_gap=gap(14), padding=box(26), padding_mobile=box(22), border_radius=box(22),
            background_background='classic', background_color=WHITE, border_border='solid', border_width=box(1),
            border_color=LINE, html_tag='a', link={'url': s_['url'], 'is_external': '', 'nofollow': ''},
            _attributes=f"data-wt-cats|{s_['cats']}", css_classes='wt-card',
            animation='fadeInUp', animation_duration='fast', animation_delay=60 * (i % 4)))
    grid = con(*cards, container_type='grid',
               grid_columns_grid={'unit': 'custom', 'size': 'repeat(auto-fill, minmax(320px, 1fr))', 'sizes': []},
               grid_columns_grid_tablet={'unit': 'custom', 'size': 'repeat(auto-fill, minmax(300px, 1fr))', 'sizes': []},
               grid_columns_grid_mobile={'unit': 'fr', 'size': 1, 'sizes': []},
               grid_rows_grid={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_tablet={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_mobile={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_gaps=gap(18))
    unsure = con(
        con(heading('Not sure which service you need?', 'h2', NAVY, **typo(MONT, 800, 20, 'normal')),
            span("Tell us what happened and we'll pick the right truck for you. Use the quick finder, or call and a "
                 "real person will help.", MUTED, 16, 400, lh=1.5),
            flex_gap=gap(6), width=px(560), _flex_size='custom', _flex_grow=0, _flex_shrink=1),
        con(button('Use the quick finder', '/#finder', color=NAVY, weight=700, size=15, height=48, padx=22,
                   border_w=1.5, border_c='#C9D0DA', icon_name='search', icon_sw=2.2, icon_px=20),
            button('Call [PHONE]', PHONE_HREF, bg=ORANGE, color=NAVY, weight=800, size=15, height=48, padx=20,
                   icon_name='phone', icon_sw=2.4, icon_px=20),
            dir='row', flex_wrap='wrap', flex_gap=gap(10), width=px('auto')),
        dir='row', flex_wrap='wrap', flex_justify_content='space-between', flex_align_items='center',
        flex_gap=gap(18), padding=box(26, 28), padding_mobile=box(22, 20), border_radius=box(22),
        background_background='classic', background_color=WHITE, border_border='dashed', border_width=box(1.5),
        border_color='#C9D0DA')
    listing = sec(tabs, grid, unsure, bg=BG, pt=48, pb=88, pt_m=32, flex_gap=gap(28), flex_gap_mobile=gap(22))
    return [hero, listing, band()]

# =============================================================================
# SERVICE PAGES
# =============================================================================
def quick_quote_html(s_):
    """Hero quote card (design: navy-outlined 'Towing quote in 30 seconds'). Logic lives in global.js (.wtqq)."""
    q = s_['quote']
    rows = []
    for i, (kind, label, ph, geo) in enumerate(q['fields']):
        fid = f"wtqq-{s_['key']}-{i}"
        if kind == 'select':
            opts = ''.join(f'<option>{_html.escape(o)}</option>' for o in ph)
            ctrl = f'<select id="{fid}" data-f="{_html.escape(label)}">{opts}</select>'
        else:
            ctrl = (f'<span class="wtqq-in"><input id="{fid}" type="text" maxlength="120" data-f="{_html.escape(label)}" '
                    + (f'data-required="1" aria-describedby="{fid}-err" ' if i == 0 else '')
                    + f'placeholder="{_html.escape(ph)}" autocomplete="street-address">'
                    + ('<button type="button" class="wtqq-geo" aria-label="Use my location" title="Use my location">'
                       '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#B84D00" stroke-width="2.2" '
                       'stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-6.5-7-12a7 7 0 0 1 14 0c0 '
                       '5.5-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></svg></button>' if geo else '') + '</span>')
        rows.append(f'<label for="{fid}">{_html.escape(label)}{ctrl}</label>')
        if i == 0:
            rows.append(f'<p class="wtqq-err" id="{fid}-err" role="alert" hidden>Add a location (at least 3 characters) or tap the pin to share yours.</p>')
    return f'''<aside class="wtqq" aria-label="{_html.escape(q['title'])}" data-service="{_html.escape(_html.unescape(s_['name']))}" data-price="{_html.escape(s_['qprice'])}" data-eta="{_html.escape(s_['eta'])}">
<p class="wtqq-title">{_html.escape(q['title'])}</p>
<div class="wtqq-form">{''.join(rows)}
<button type="button" class="wtqq-go">{_html.escape(s_['cta'])}</button>
<span class="wtqq-note">Price confirmed before we dispatch</span></div>
<div class="wtqq-result" hidden>
<p class="wtqq-sum" data-wtqq-sum></p>
<div class="wtqq-box"><div><span>ESTIMATED PRICE</span><strong data-wtqq-price></strong></div><div><span>ARRIVAL</span><strong data-wtqq-eta></strong></div></div>
<div class="wtqq-two"><a class="wtqq-btn wtqq-call" data-wtqq-call href="{PHONE_HREF}">Confirm &amp; call</a><a class="wtqq-btn wtqq-sms" data-wtqq-sms href="{SMS_HREF}">Text me this</a></div>
<button type="button" class="wtqq-back">Change details</button>
</div></aside>'''

def svc_hero(s_):
    crumbs = text(f'<p><a href="/">Home</a> / <a href="/services/">Services</a> / <span>{s_["name"]}</span></p>',
                  MUTED, link_color=MUTED, link_hover_color=ORANGE_TXT, _css_classes='wt-crumbs',
                  **typo(INTER, 400, 14, 1.5))
    left = con(
        pill(icon(s_['icon'], ORANGE, 18, 2.2), heading(s_['h1'], 'h1', WHITE, **typo(INTER, 700, 14, 'normal', 0.02)),
             bg=NAVY, gap_=10),
        heading(f"{s_['display'][0]}<span style=\"color:#B84D00\">{s_['display'][1]}</span>", 'p', NAVY,
                **typo(MONT, 900, 'clamp(2.4rem, 5vw, 4rem)', 1, style='italic')),
        *[lead(p, MUTED, 19, 1.55, _element_width='initial', _element_custom_width=px(600), _element_width_mobile='inherit') for p in s_['intro']],
        con(button('Call now', PHONE_HREF, bg=ORANGE, color=NAVY, weight=800, size=18, height=60, padx=28,
                   icon_name='phone', icon_sw=2.4, icon_px=20),
            button('Text my location', SMS_HREF, color=NAVY, weight=700, size=17, height=60, padx=22,
                   border_w=1.5, border_c='#C9D0DA', icon_name='pin', icon_sw=2.2, icon_px=20,
                   attrs='data-wt-sms-location|'),
            dir='row', flex_wrap='wrap', flex_gap=gap(12)),
        flex_gap=gap(22), width=px(480), _flex_size='custom', _flex_grow=1, _flex_shrink=1)
    card = html(quick_quote_html(s_), _css_classes='wt-qq-col', **flex_item(340, 1, 1))
    return sec(crumbs, con(left, card, dir='row', flex_wrap='wrap', flex_gap=gap(48), flex_gap_mobile=gap(32),
                           flex_align_items='center'),
               pt=40, pb=80, pt_m=24, pb_m=56, flex_gap=gap(28), css_classes='wt-peach',
               background_background='gradient', background_color='#FFF3E8', background_color_b=WHITE,
               background_gradient_angle={'unit': 'deg', 'size': 180, 'sizes': []})

def svc_included(s_):
    left = con(eyebrow(s_['included_title'].upper() if s_['included_title'] != "What's included" else "WHAT'S INCLUDED"),
               h2(s_['included_title'] if s_['key'] != 'flatbed' else 'Everything a safe tow needs'),
               con(*[checklist_row(t) for t in s_['included']], flex_gap=gap(16)),
               flex_gap=gap(22), width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1)
    if s_['key'] == 'flatbed':   # flatbed keeps the design's visible H2; doc H2 lives on as the panel/eyebrow
        left['elements'][0] = eyebrow("WHAT'S INCLUDED")
    price_rows = [dark_row('tag', t) for t in s_['price']]
    right = con(eyebrow('UPFRONT PRICING', ORANGE),
                heading(s_['price_title'], 'h2', WHITE, **typo(MONT, 900, 26, 1.15, style='italic'), _margin=box(0, 0, 6, 0)),
                *price_rows,
                body(s_['price_note'], ON_DARK, 15, 1.5, _margin=box(4, 0, 0, 0)),
                width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1, background_background='classic',
                background_color=NAVY, border_radius=box(24), padding=box(32), padding_mobile=box(24, 20),
                flex_gap=gap(14), animation='fadeInUp', animation_delay=100)
    return sec(left, right, bg=WHITE, dir='row', flex_wrap='wrap', flex_gap=gap(48), flex_gap_mobile=gap(32))

# ---- unique middle sections -------------------------------------------------
def head_block(eb, title, p=None, color=NAVY, eb_color=ORANGE_TXT, maxw=760):
    kids = [eyebrow(eb, eb_color), h2(title, color)]
    if p:
        kids.append(lead(p, MUTED if color == NAVY else ON_DARK, 18, 1.6))
    return con(*kids, flex_gap=gap(12), width=px(maxw), _flex_size='custom', _flex_grow=0, _flex_shrink=1)

def mid_vs(s_):
    v = s_['vs']
    def card(ic, title, items, note, featured):
        return con(con(icon_tile(ic, 52, 14, NAVY, ORANGE, 26), h3(title),
                       dir='row', flex_align_items='center', flex_gap=gap(12), flex_wrap_mobile='nowrap'),
                   con(*[tick_item(t) for t in items], flex_gap=gap(10)),
                   body(note, MUTED, 14, 1.5),
                   width=px(320), _flex_size='custom', _flex_grow=1, _flex_shrink=1, flex_gap=gap(16),
                   padding=box(28), padding_mobile=box(22), border_radius=box(22), background_background='classic',
                   background_color=WHITE, border_border='solid', border_width=box(2 if featured else 1),
                   border_color=ORANGE if featured else LINE, animation='fadeInUp')
    vs = con(heading('VS', 'span', NAVY, align='center', **typo(MONT, 900, 24, 1, style='italic')),
             width=px(72), width_mobile=px(64), min_height=px(72), min_height_mobile=px(64), border_radius=box(999),
             background_background='classic', background_color=ORANGE, flex_justify_content='center',
             flex_align_items='center', _flex_size='none', css_classes='wt-vs', _flex_align_self='center')
    return sec(head_block(v['eyebrow'], v['h2'], v['p']),
               con(card(*v['a'], True), vs, card(*v['b'], False), dir='row', flex_wrap='wrap',
                   flex_align_items='center', flex_gap=gap(18), flex_justify_content='center'),
               bg=BG, flex_gap=gap(32))

def mid_area_when(s_):
    """Flatbed: service area + 'when to call' side by side."""
    a, w = s_['area'], s_['when']
    chips = con(*[con(icon('pin', ORANGE_TXT, 16, 2.2), span(t, NAVY, 15, 600),
                      dir='row', flex_align_items='center', flex_gap=gap(8), min_height=px(42), padding=box(0, 16),
                      border_radius=box(999), background_background='classic', background_color=BG,
                      border_border='solid', border_width=box(1), border_color=LINE, width=px('auto'), width_mobile=px('auto'))
                  for t in ['NW', 'NE', 'SW', 'SE', 'Downtown &amp; Beltline']],
                dir='row', flex_wrap='wrap', flex_gap=gap(10))
    left = con(eyebrow('SERVICE AREA'), h2(a['h2']), lead(a['p']), chips,
               flex_gap=gap(18), width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1)
    right = con(eyebrow(w['eyebrow'], ORANGE), heading(w['h2'], 'h2', WHITE, **typo(MONT, 900, 26, 1.15, style='italic'),
                                                         _margin=box(0, 0, 6, 0)),
                *[dark_row(ic, t) for ic, t in w['rows']],
                width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1, background_background='classic',
                background_color=NAVY, border_radius=box(24), padding=box(32), padding_mobile=box(24, 20),
                flex_gap=gap(14), animation='fadeInUp')
    return sec(left, right, bg=WHITE, dir='row', flex_wrap='wrap', flex_gap=gap(48), flex_gap_mobile=gap(32),
               flex_align_items='center')

def mid_lockout(s_):
    l, a = s_['lockout'], s_['area']
    steps = []
    for i, (ic, t, d) in enumerate(l['steps']):
        steps.append(con(
            con(span(f'0{i+1}', ORANGE_TXT, 34, 900, MONT, 1, typography_font_style='italic'), icon(ic, NAVY, 26, 2.2),
                dir='row', flex_justify_content='space-between', flex_align_items='center', flex_wrap_mobile='nowrap'),
            h3(t, size=19), body(d, MUTED, 15, 1.55),
            flex_gap=gap(10), padding=box(22), border_radius=box(18), background_background='classic',
            background_color=WHITE, border_border='solid', border_width=box(8, 0, 0, 0), border_color=ORANGE,
            animation='fadeInUp', animation_duration='fast', animation_delay=80 * i,
            **shadow(0, 20, 40, -26, 'rgba(16,29,50,0.35)')))
    grid = con(*steps, container_type='grid',
               grid_columns_grid={'unit': 'custom', 'size': 'repeat(auto-fit, minmax(230px, 1fr))', 'sizes': []},
               grid_columns_grid_tablet={'unit': 'custom', 'size': 'repeat(2, minmax(0, 1fr))', 'sizes': []},
               grid_columns_grid_mobile={'unit': 'fr', 'size': 1, 'sizes': []},
               grid_rows_grid={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_tablet={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_mobile={'unit': 'custom', 'size': 'auto', 'sizes': []}, grid_gaps=gap(18))
    urgent = con(icon_tile('alert', 48, 14, NAVY, ORANGE, 24, 2.2), span(l['urgent'], NAVY, 18, 700, lh=1.45),
                 dir='row', flex_align_items='center', flex_gap=gap(16), flex_wrap_mobile='nowrap',
                 padding=box(20, 24), padding_mobile=box(18), border_radius=box(18),
                 background_background='classic', background_color=ORANGE)
    places = con(*[con(icon('pin', ORANGE, 16, 2.2), span(t, WHITE, 15, 600), dir='row', flex_align_items='center',
                       flex_gap=gap(8), min_height=px(40), padding=box(0, 14), border_radius=box(999),
                       background_background='classic', background_color=NAVY2, width=px('auto'), width_mobile=px('auto'))
                   for t in ['Downtown office parkades', 'Suburban school drop-off zones', 'Grocery store lots']],
                 dir='row', flex_wrap='wrap', flex_gap=gap(10))
    area = con(con(eyebrow('WE COME TO YOU', ORANGE), heading(a['h2'], 'h2', WHITE, **typo(MONT, 900, 26, 1.15, style='italic')),
                   lead(a['p'], ON_DARK, 17, 1.6), flex_gap=gap(10), width=px(520), _flex_size='custom',
                   _flex_grow=1, _flex_shrink=1),
               places,
               dir='row', flex_wrap='wrap', flex_justify_content='space-between', flex_align_items='center',
               flex_gap=gap(24), padding=box(32), padding_mobile=box(24, 20), border_radius=box(24),
               background_background='classic', background_color=NAVY)
    return sec(head_block(l['eyebrow'], l['h2']), grid, urgent, area, bg=BG, flex_gap=gap(28))

def mid_danger(s_):
    d = s_['danger']
    left = con(eyebrow(d['eyebrow']), h2(d['h2']), lead(d['p']),
               flex_gap=gap(16), width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1)
    right = con(con(con(width=px('100%'), min_height=px(14), css_classes='wt-hazard'),
                    border_radius=box(12), overflow='hidden'),
                *[dark_row(ic, t) for ic, t in d['rows']],
                width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1, background_background='classic',
                background_color=NAVY, border_radius=box(24), padding=box(28), padding_mobile=box(22, 18),
                flex_gap=gap(14), animation='fadeInUp')
    return sec(left, right, bg=BG, dir='row', flex_wrap='wrap', flex_gap=gap(48), flex_gap_mobile=gap(32),
               flex_align_items='center')

def mid_wrongfuel(s_):
    w = s_['wrongfuel']
    alert_tile = icon_tile('alert', 64, 18, ORANGE, NAVY, 32, 2.2)
    alert_tile['settings']['_flex_align_self'] = 'flex-start'
    card = con(
        alert_tile,
        con(eyebrow(w['eyebrow']), h2(w['h2']),
            heading(w['big'], 'p', ORANGE_TXT, **typo(MONT, 900, 'clamp(1.6rem, 3vw, 2.2rem)', 1.1, style='italic')),
            lead(w['p']),
            con(button('Call [PHONE]', PHONE_HREF, bg=ORANGE, color=NAVY, weight=800, size=15, height=48, padx=20,
                       icon_name='phone', icon_sw=2.4, icon_px=20),
                button('Book a tow to a shop', '/services/flatbed-towing/', color=NAVY, weight=700, size=15,
                       height=48, padx=22, border_w=1.5, border_c='#C9D0DA', icon_name='truck', icon_sw=2.2, icon_px=20),
                dir='row', flex_wrap='wrap', flex_gap=gap(10)),
            flex_gap=gap(14), width=px(560), _flex_size='custom', _flex_grow=1, _flex_shrink=1),
        dir='row', flex_wrap='wrap', flex_gap=gap(28), flex_gap_mobile=gap(20), padding=box(40), padding_mobile=box(26, 20),
        border_radius=box(26), background_background='classic', background_color=WHITE,
        border_border='solid', border_width=box(2), border_color=ORANGE, animation='fadeInUp',
        **shadow(0, 30, 60, -34, 'rgba(255,107,0,0.45)'))
    return sec(card, bg=BG)

def mid_winter(s_):
    w = s_['winter']
    left = con(icon_tile('battery', 56, 16, NAVY, ORANGE, 28, 2), eyebrow(w['eyebrow']), h2(w['h2']), lead(w['p']),
               flex_gap=gap(16), width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1, padding=box(32),
               padding_mobile=box(24, 20), border_radius=box(24), background_background='classic', background_color=WHITE,
               border_border='solid', border_width=box(1), border_color=LINE)
    right = con(eyebrow('CHECK YOURS', ORANGE),
                heading(w['signs_h2'], 'h2', WHITE, **typo(MONT, 900, 26, 1.15, style='italic'), _margin=box(0, 0, 6, 0)),
                *[dark_row(ic, t) for ic, t in w['signs']],
                width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1, background_background='classic',
                background_color=NAVY, border_radius=box(24), padding=box(32), padding_mobile=box(24, 20),
                flex_gap=gap(14), animation='fadeInUp')
    return sec(left, right, bg=BG, dir='row', flex_wrap='wrap', flex_gap=gap(18), flex_align_items='stretch')

def mid_situations(s_):
    w = s_['situations']
    tiles = [con(icon_tile(ic, 52, 14, NAVY, ORANGE, 26), span(t, NAVY, 18, 700, lh=1.4),
                 flex_gap=gap(16), padding=box(26), padding_mobile=box(22), border_radius=box(22),
                 background_background='classic', background_color=WHITE, border_border='solid',
                 border_width=box(1), border_color=LINE, animation='fadeInUp', animation_duration='fast',
                 animation_delay=80 * i)
             for i, (ic, t) in enumerate(w['items'])]
    grid = con(*tiles, container_type='grid',
               grid_columns_grid={'unit': 'custom', 'size': 'repeat(auto-fit, minmax(240px, 1fr))', 'sizes': []},
               grid_columns_grid_tablet={'unit': 'custom', 'size': 'repeat(2, minmax(0, 1fr))', 'sizes': []},
               grid_columns_grid_mobile={'unit': 'fr', 'size': 1, 'sizes': []},
               grid_rows_grid={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_tablet={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_mobile={'unit': 'custom', 'size': 'auto', 'sizes': []}, grid_gaps=gap(18))
    tip = con(icon_tile('alert', 44, 12, ORANGE, NAVY, 22, 2.2),
              span('Stuck right now? Stop spinning the wheels. It digs you in deeper. Call us instead.', WHITE, 17, 600, lh=1.45),
              dir='row', flex_align_items='center', flex_gap=gap(16), flex_wrap_mobile='nowrap', padding=box(20, 24),
              padding_mobile=box(18), border_radius=box(18), background_background='classic', background_color=NAVY)
    return sec(head_block(w['eyebrow'], w['h2']), grid, tip, bg=BG, flex_gap=gap(28))

def mid_booking(s_):
    b = s_['booking']
    steps = []
    for i, (ic, t, d) in enumerate(b['steps']):
        steps.append(con(
            con(span(f'0{i+1}', ORANGE_TXT, 40, 900, MONT, 1, typography_font_style='italic'),
                icon_tile(ic, 48, 14, NAVY, ORANGE, 24, 2.2),
                dir='row', flex_justify_content='space-between', flex_align_items='center', flex_wrap_mobile='nowrap'),
            h3(t, size=20), body(d, MUTED, 16, 1.55),
            width=px(300), _flex_size='custom', _flex_grow=1, _flex_shrink=1, flex_gap=gap(12), padding=box(28),
            padding_mobile=box(22), border_radius=box(22), background_background='classic', background_color=WHITE,
            border_border='solid', border_width=box(1), border_color=LINE, animation='fadeInUp',
            animation_duration='fast', animation_delay=100 * i))
        if i < len(b['steps']) - 1:
            steps.append(con(icon('arrow', ORANGE, 22, 2.6), width=px(40), width_mobile=px('100%'), _flex_size='none',
                             flex_justify_content='center', flex_align_items='center', css_classes='wt-step-arrow'))
    return sec(head_block(b['eyebrow'], b['h2']),
               con(*steps, dir='row', flex_wrap='wrap', flex_align_items='stretch', flex_gap=gap(14)),
               con(button(s_['cta'], PHONE_HREF, bg=ORANGE, color=NAVY, weight=800, size=16, height=54, padx=24,
                          icon_name='phone', icon_sw=2.4, icon_px=20), width=px('auto')),
               bg=BG, flex_gap=gap(28))

def mid_seasons(s_):
    w = s_['seasons']
    cards = []
    for i, (season, t, d) in enumerate(w['cards']):
        cards.append(con(
            span(season.upper(), ORANGE if i == 0 else ORANGE_TXT, 13, 800, MONT, typography_letter_spacing=px(0.14, 'em')),
            heading(t, 'h3', WHITE if i == 0 else NAVY, **typo(MONT, 900, 28, 1.1, style='italic')),
            body(d, ON_DARK if i == 0 else MUTED, 16, 1.55),
            width=px(260), _flex_size='custom', _flex_grow=1, _flex_shrink=1, flex_gap=gap(10), padding=box(28),
            padding_mobile=box(22), border_radius=box(22), background_background='classic',
            background_color=NAVY if i == 0 else ORANGE_TINT, min_height=px(200), min_height_mobile=px(0),
            flex_justify_content='flex-end', animation='fadeInUp', animation_delay=100 * i))
    left = con(head_block(w['eyebrow'], w['h2'], w['p'], maxw=520),
               con(button('Book a seasonal move', PHONE_HREF, bg=ORANGE, color=NAVY, weight=800, size=16, height=54,
                          padx=24, icon_name='phone', icon_sw=2.4, icon_px=20), width=px('auto')),
               flex_gap=gap(22), width=px(420), _flex_size='custom', _flex_grow=1, _flex_shrink=1)
    return sec(left, con(*cards, dir='row', flex_wrap='wrap', flex_gap=gap(16), width=px(540), _flex_size='custom',
                         _flex_grow=1, _flex_shrink=1),
               bg=BG, dir='row', flex_wrap='wrap', flex_gap=gap(48), flex_gap_mobile=gap(28), flex_align_items='center')

def mid_vehicles(s_):
    v = s_['vehicles']
    tags = con(*[con(icon('prestige' if i % 2 == 0 else 'check', ORANGE, 18, 2.2), span(t, WHITE, 17, 700),
                     dir='row', flex_align_items='center', flex_gap=gap(10), min_height=px(52), padding=box(0, 20),
                     border_radius=box(999), background_background='classic', background_color=NAVY2,
                     width=px('auto'), width_mobile=px('auto'), animation='fadeInUp', animation_duration='fast',
                     animation_delay=60 * i)
                 for i, t in enumerate(v['tags'])],
               dir='row', flex_wrap='wrap', flex_gap=gap(12))
    panel = con(con(eyebrow(v['eyebrow'], ORANGE), heading(v['h2'], 'h2', WHITE,
                                                         **typo(MONT, 900, 'clamp(1.9rem, 3.4vw, 2.8rem)', 1.08, -0.01, style='italic')),
                    flex_gap=gap(12)),
                tags,
                con(lead(v['p'], ON_DARK, 17, 1.6, _element_width='initial', _element_custom_width=px(620), _element_width_mobile='inherit'),
                    button(s_['cta'], PHONE_HREF, bg=ORANGE, color=NAVY, weight=800, size=16, height=54, padx=24,
                           icon_name='phone', icon_sw=2.4, icon_px=20),
                    dir='row', flex_wrap='wrap', flex_justify_content='space-between', flex_align_items='center',
                    flex_gap=gap(20)),
                flex_gap=gap(26), padding=box(44), padding_mobile=box(28, 20), border_radius=box(28),
                background_background='classic', background_color=NAVY, overflow='hidden')
    return sec(panel, bg=BG)

MIDDLES = {'vs': lambda s_: [mid_vs(s_), mid_area_when(s_)], 'lockout': lambda s_: [mid_lockout(s_)],
           'danger': lambda s_: [mid_danger(s_)], 'wrongfuel': lambda s_: [mid_wrongfuel(s_)],
           'winter': lambda s_: [mid_winter(s_)], 'situations': lambda s_: [mid_situations(s_)],
           'booking': lambda s_: [mid_booking(s_)], 'seasons': lambda s_: [mid_seasons(s_)],
           'vehicles': lambda s_: [mid_vehicles(s_)]}

def svc_faq_related(s_):
    rel = []
    for k in s_['related']:
        r = SERVICES[k]
        rel.append(con(
            icon(r['icon'], NAVY, 20, 2.2, view='stacked', shape='circle', primary_color=ORANGE, secondary_color=NAVY,
                 icon_padding=px(9), _flex_size='none'),
            span(r['name'], WHITE, 15, 700),
            dir='row', flex_align_items='center', flex_gap=gap(10), flex_wrap_mobile='nowrap', min_height=px(52),
            padding=box(7, 20, 7, 8), border_radius=box(999), background_background='classic', background_color=NAVY,
            background_hover_background='classic', background_hover_color=NAVY2, width=px('auto'), width_mobile=px('auto'),
            html_tag='a', link={'url': r['url'], 'is_external': '', 'nofollow': ''}))
    faq = con(eyebrow('QUICK ANSWERS'), h2(s_['faq_title']), faq_accordion(s_['faqs']),
              text('<p>Still wondering? <a href="/faqs/">Read all towing questions</a> or <a href="/#quote">get your price in three taps</a>.</p>',
                   MUTED, link_color=ORANGE_TXT, link_hover_color=NAVY, _css_classes='wt-links', **typo(INTER, 400, 16, 1.6)),
              flex_gap=gap(14), width=px(640), _flex_size='custom', _flex_grow=2, _flex_shrink=1)
    related = con(heading('Related services', 'h2', NAVY, **typo(MONT, 800, 20, 'normal')),
                  con(*rel, flex_gap=gap(12), flex_align_items='flex-start'),
                  (image(s_['photo'], width=px(100, '%'), _css_classes='wt-svc-photo',
                         image_border_radius=box(22)) if s_.get('photo') else
                  con(icon('camera', MUTED, 22, 1.8),
                      span(f'Photo: {s_["alt"]} [add real photo]', MUTED, 14, 600, lh=1.45, align='center'),
                      flex_align_items='center', flex_justify_content='center', flex_gap=gap(10), min_height=px(220),
                      padding=box(20), border_radius=box(22), border_border='dashed', border_width=box(2),
                      border_color='#C9D0DA', css_classes='wt-photo', _attributes=f'role|img\naria-label|{s_["alt"]}')),

                  flex_gap=gap(14), width=px(340), _flex_size='custom', _flex_grow=1, _flex_shrink=1)
    return sec(faq, related, bg=WHITE, pt=72, pb=72, dir='row', flex_wrap='wrap', flex_gap=gap(56), flex_gap_mobile=gap(36))

def service_schema(s_):
    import json as _j
    url = 'https://wassitowing.ca' + s_['url']
    name = _html.unescape(s_['h1'])
    svc = {'@context': 'https://schema.org', '@type': 'Service', 'serviceType': _html.unescape(s_['name']), 'name': name,
           'provider': {'@id': 'https://wassitowing.ca/#business'}, 'areaServed': {'@type': 'City', 'name': 'Calgary'},
           'url': url, 'description': s_['meta'].split(' Call ')[0]}
    crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://wassitowing.ca/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Services', 'item': 'https://wassitowing.ca/services/'},
        {'@type': 'ListItem', 'position': 3, 'name': name, 'item': url}]}
    return html('<script type="application/ld+json">' + _j.dumps(svc) + '</script>'
                '<script type="application/ld+json">' + _j.dumps(crumbs) + '</script>')

def service_page(key):
    s_ = SERVICES[key]
    faq = svc_faq_related(s_)
    faq['elements'].append(service_schema(s_))
    return [svc_hero(s_), svc_included(s_), *MIDDLES[s_['middle']](s_), faq, band()]

# =============================================================================
# ABOUT
# =============================================================================
def photo_placeholder(label, h=420):
    return con(icon('camera', MUTED, 32, 1.8), span(label, MUTED, 15, 600, lh=1.45, align='center'),
               flex_align_items='center', flex_justify_content='center', flex_gap=gap(10), min_height=px(h),
               min_height_mobile=px(int(h * 0.6)), padding=box(20), border_radius=box(24), border_border='dashed',
               border_width=box(2), border_color='#C9D0DA', css_classes='wt-photo',
               _attributes=f'role|img\naria-label|{label}')

def about():
    hero = sec(
        image('WassiTowing_symbol_white.svg', width=px(863), opacity=px(0.08), _position='absolute',
              _offset_orientation_h='end', _offset_x_end=px(-60), _offset_orientation_v='start', _offset_y=px(40),
              _element_width='auto', _css_classes='wt-deco', width_mobile=px(420)),
        heading("ABOUT WASSI TOWING, CALGARY'S NEW TOWING COMPANY", 'h1', ORANGE, **typo(MONT, 800, 14, 1.4, 0.14)),
        heading("We're the call you make <span style=\"color:#FF6B00\">on a bad day</span>", 'p', WHITE,
                **typo(MONT, 900, 'clamp(2.6rem, 5.6vw, 4.6rem)', 1, style='italic'),
                _element_width='initial', _element_custom_width=px(900), _element_width_mobile='inherit'),
        lead("Wassi Towing Ltd. is a Calgary towing and roadside company. We exist to turn the worst part of someone's "
             "day into a calm, simple fix.", '#D4DCE7', 19, 1.55, _element_width='initial', _element_custom_width=px(680), _element_width_mobile='inherit'),
        bg=NAVY, pt=88, pb=88, flex_gap=gap(20), overflow='hidden', css_classes='wt-about-hero')
    story = sec(
        con(eyebrow('OUR STORY'), h2('New in 2026. Built around what drivers actually want.'),
            lead('Wassi Towing Ltd. is a new Calgary company, launched in 2026 by [Founder name]. We started it because '
                 'too many drivers wait in the cold with no idea when help will arrive or what it will cost.', MUTED, 18, 1.65),  # SAMPLE reason
            lead('Being new means we built everything around what drivers actually want: a real person on the phone, a '
                 'price before the truck moves, and a live link showing exactly where help is.', MUTED, 18, 1.65),
            flex_gap=gap(18), width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1, animation='fadeInUp'),
        con(photo_placeholder('Photo: founder with the first Wassi truck [add real photo]'),
            width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1, animation='fadeInUp', animation_delay=150),
        bg=WHITE, dir='row', flex_wrap='wrap', flex_gap=gap(48), flex_gap_mobile=gap(32), flex_align_items='center')

    def promise(n, t, d, i):
        return con(
            heading(n, 'span', 'rgba(0,0,0,0)', **typo(MONT, 900, 64, 0.85, style='italic', size_m=52),
                    text_stroke_text_stroke_type='yes', text_stroke_text_stroke=px(2), text_stroke_stroke_color=ORANGE_TXT,
                    _element_width='auto', _flex_size='none'),
            con(h3(t), body(d, MUTED, 17, 1.55), flex_gap=gap(8), _flex_size='custom', _flex_grow=1, _flex_shrink=1, width=px('auto'), width_mobile=px('auto')),
            dir='row', flex_align_items='flex-start', flex_gap=gap(22), flex_wrap_mobile='nowrap', padding=box(28, 0),
            border_border='solid', border_width=box(2, 0, 0, 0), border_color=NAVY,
            animation='fadeInUp', animation_duration='fast', animation_delay=80 * i)
    promises = con(*[promise(*p, i) for i, p in enumerate([
        ('01', 'Straight answers', 'Price and arrival time up front, in plain words.'),
        ('02', 'Safety first', "Yours, our drivers' and everyone else's on the road."),
        ('03', 'Care for your vehicle', 'The right truck, the right straps, photos at pickup.'),
        ('04', 'Show up', 'When we give you an arrival time, we work to beat it, and we text you if anything changes.')])],
        container_type='grid',
        grid_columns_grid={'unit': 'custom', 'size': 'repeat(2, minmax(0, 1fr))', 'sizes': []},
        grid_columns_grid_tablet={'unit': 'custom', 'size': 'repeat(2, minmax(0, 1fr))', 'sizes': []},
        grid_columns_grid_mobile={'unit': 'fr', 'size': 1, 'sizes': []},
        grid_rows_grid={'unit': 'custom', 'size': 'auto', 'sizes': []},
        grid_rows_grid_tablet={'unit': 'custom', 'size': 'auto', 'sizes': []},
        grid_rows_grid_mobile={'unit': 'custom', 'size': 'auto', 'sizes': []},
        grid_gaps={'unit': 'px', 'row': '0', 'column': '48', 'isLinked': False})
    values = sec(con(eyebrow('WHAT WE PROMISE'), h2('Four promises on every call'), flex_gap=gap(12)), promises,
                 bg=BG, flex_gap=gap(32))

    def newrow(ic, t, d, i):
        return con(icon_tile(ic, 48, 14, ORANGE, NAVY, 24, 2.2),
                   con(h3(t, WHITE, 20), body(d, ON_DARK, 16, 1.55), flex_gap=gap(6), _flex_size='custom', _flex_grow=1, _flex_shrink=1, width=px('auto'), width_mobile=px('auto')),
                   dir='row', flex_align_items='flex-start', flex_gap=gap(16), flex_wrap_mobile='nowrap',
                   animation='fadeInUp', animation_duration='fast', animation_delay=100 * i)
    whynew = sec(
        con(eyebrow('BEING NEW', ORANGE), h2('Why new works in your favour', WHITE),
            flex_gap=gap(14), width=px(360), _flex_size='custom', _flex_grow=1, _flex_shrink=1),
        con(newrow('sparkle', 'Modern from day one', 'Live tracking, text updates and digital receipts are built in, not bolted on.', 0),
            newrow('heart', 'Every customer counts', 'As a new company, every job is how we earn our name.', 1),
            newrow('truck', 'Fresh equipment', 'Our trucks and gear are new or recently inspected.', 2),  # SAMPLE
            flex_gap=gap(26), width=px(520), _flex_size='custom', _flex_grow=2, _flex_shrink=1),
        bg=NAVY, dir='row', flex_wrap='wrap', flex_gap=gap(48), flex_gap_mobile=gap(32))

    def spec(ic, label, val):
        return con(
            con(icon(ic, ORANGE_TXT, 22, 2), span(label, NAVY, 17, 700),
                dir='row', flex_align_items='center', flex_gap=gap(10), flex_wrap_mobile='nowrap',
                width=px('auto'), width_mobile=px('auto'), _flex_size='none'),
            con(css_classes='wt-leader', min_height=px(2), _flex_size='custom', _flex_grow=1, _flex_shrink=1, width=px('auto'), width_mobile=px('auto')),
            span(val, MUTED, 15, 400, lh=1.45, align='end', _element_width='auto', _element_width_mobile='inherit',
                 _flex_shrink=1, css_classes=''),
            dir='row', flex_align_items='flex-end', flex_gap=gap(12), flex_wrap_mobile='wrap', padding=box(16, 0),
            padding_mobile=box(14, 0), border_border='solid', border_width=box(0, 0, 1, 0), border_color=LINE,
            css_classes='wt-spec')
    sheet = con(span('FLEET SPEC SHEET', MUTED, 12, 700, typography_letter_spacing=px(0.14, 'em'), _padding=box(14, 0, 6, 0)),
                spec('truck', 'Flatbed carriers', 'Cars, SUVs, EVs, bikes and low-clearance vehicles'),
                spec('winch', 'Wheel-lift units', 'Parkades and tight city streets'),
                spec('wrench', 'Winch &amp; recovery gear', 'Snow, mud and ditches'),
                spec('battery', 'On every truck', 'Booster packs, fuel cans and tire tools'),
                padding=box(10, 26, 16, 26), padding_mobile=box(8, 18, 12, 18), border_radius=box(22),
                background_background='classic', background_color=WHITE, border_border='solid', border_width=box(1),
                border_color=LINE)
    fleet = sec(
        con(eyebrow('OUR FLEET &amp; GEAR'), h2('The right truck for every job'), sheet,
            flex_gap=gap(20), width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1, animation='fadeInUp'),
        con(photo_placeholder('Photo: Wassi flatbed in Calgary [add real photo]', 260),
            con(eyebrow('OUR DRIVERS'), h3('Trained, licensed and on your side'),
                body("Every Wassi driver is licensed, background-checked and trained in safe roadside work. They'll "   # SAMPLE certification
                     "introduce themselves, explain what they're doing and keep you updated.", MUTED, 16, 1.6),
                flex_gap=gap(10), padding=box(26), padding_mobile=box(22), border_radius=box(22),
                background_background='classic', background_color=BG),
            flex_gap=gap(20), width=px(440), _flex_size='custom', _flex_grow=1, _flex_shrink=1,
            animation='fadeInUp', animation_delay=150),
        bg=WHITE, dir='row', flex_wrap='wrap', flex_gap=gap(48), flex_gap_mobile=gap(32))
    return [hero, story, values, whynew, fleet, band()]

# =============================================================================
# FAQS
# =============================================================================
FAQ_GROUPS = [
    ('Pricing and payment', [
        ('How much does a tow cost in Calgary?', "It depends on distance, vehicle type and the work needed. Use the <a href=\"/#quote\">quote tool</a> or call us and we'll give you a firm price before we dispatch. Most local tows in Calgary are between $119 and $179."),  # SAMPLE range
        ('Will the price change when the driver arrives?', 'Not unless the job changes, for example extra winching or a different drop-off. If it does, the driver tells you the new price before doing the extra work.'),
        ('How can I pay?', 'Credit, debit, e-Transfer or cash. You pay once the job is done.'),  # SAMPLE
        ('Do you charge more at night or on holidays?', 'No. Whatever the time, the quote you approve is the price you pay.')]),  # SAMPLE
    ('Arrival and timing', [
        ('How fast can a tow truck get to me in Calgary?', 'Most Calgary calls are reached in 25–45 minutes. Your quote shows an estimated arrival, and we text you a live tracking link once the truck is on its way.'),  # SAMPLE
        ('Are you open 24/7?', 'Yes, every day including holidays.'),  # SAMPLE
        ('Do you cover my part of Calgary?', 'Yes. We cover every quadrant of Calgary: NW, NE, SW and SE, plus Downtown and the Beltline.'),
        ('Can I book a tow in advance?', 'Yes. For hauling, prestige vehicles or planned moves, book a pickup for a set date and time.')]),
    ('Your vehicle', [
        ('Will towing damage my car?', 'We match the truck to your vehicle: flatbeds for AWD, EVs and low cars, soft straps for bikes and exotics. We also photograph your vehicle at pickup.'),
        ('Can you tow electric vehicles?', 'Yes, on a flatbed only, so the drive wheels never turn while being towed.'),
        ('Where can you take my car?', "Anywhere you choose: your mechanic, dealer, home, body shop or storage. If you're not sure, we can suggest nearby shops."),
        ('Can I ride along?', 'Usually one passenger can ride with the driver. Let us know when you call.')]),
    ('Accidents and insurance', [
        ("I've been in an accident. What should I do first?", 'Make sure everyone is safe and call 911 if anyone is hurt. Then call us. In Calgary, collisions with damage over $5,000 must be reported to police or a collision reporting centre.'),  # SAMPLE threshold, confirm
        ('Will my insurance pay for the tow?', 'Many policies and roadside plans cover towing. Keep your receipt; we can provide the paperwork your insurer needs.'),  # SAMPLE
        ('Are you insured?', 'Yes. Wassi Towing Ltd. carries commercial liability and on-hook cargo insurance.')]),  # SAMPLE
    ('Safety while you wait', [
        ('What should I do while I wait?', 'Turn on hazards, move as far off the road as you safely can, and stay on the side away from traffic. In winter, keep warm, and run the engine only if the exhaust pipe is clear of snow.'),
        ("How will I know it's really your driver?", "We text you the driver's name, truck photo and plate before they arrive.")]),
]

def faqs():
    chips = [button('All', '#', bg=ORANGE, color=NAVY, font=INTER, weight=600, size=14, height=44, padx=16, radius=999,
                    border_w=1.5, border_c=ORANGE, attrs='data-wt-faq-cat|All\nrole|button\naria-pressed|true', classes='wt-chip')]
    for g, _ in FAQ_GROUPS:
        chips.append(button(g, '#', color=WHITE, font=INTER, weight=600, size=14, height=44, padx=16, radius=999,
                            border_w=1.5, border_c='rgba(255,255,255,0.35)', attrs=f'data-wt-faq-cat|{g}\nrole|button\naria-pressed|false',
                            classes='wt-chip'))
    search = html('<label class="wt-faq-search"><svg aria-hidden="true" viewBox="0 0 24 24" width="22" height="22" fill="none" '
                  'stroke="#5A6577" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/>'
                  '<path d="M20 20l-4-4"/></svg><input id="wt-faq-search" type="search" maxlength="80" aria-label="Search questions" '
                  'placeholder="Search a question, e.g. “how much” or “insurance”"></label>')
    hero = sec(
        heading('CALGARY TOWING FAQS', 'h1', ORANGE, **typo(MONT, 800, 14, 'normal', 0.14)),
        heading('Questions, answered straight', 'p', WHITE, **typo(MONT, 900, 'clamp(2.6rem, 5.4vw, 4.2rem)', 1, style='italic')),
        search,
        con(*chips, dir='row', flex_wrap='wrap', flex_gap=gap(8)),
        bg=NAVY, pt=80, pb=64, pt_m=48, pb_m=48, flex_gap=gap(20), boxed_width=px(852))
    groups = []
    for gi, (g, items) in enumerate(FAQ_GROUPS):
        groups.append(con(heading(g.upper(), 'h2', ORANGE_TXT, **typo(MONT, 800, 14, 'normal', 0.14), _margin=box(0, 0, 6, 0)),
                          faq_accordion(items, first_open=(gi == 0)),
                          flex_gap=gap(4), _attributes=f'data-wt-faq-group|{g}', css_classes='wt-faq-group'))
    empty = con(icon('search', MUTED, 28, 2.2),
                span('No questions match that search. Try another word, or call us and a real person will answer.', MUTED, 17, 600, lh=1.5, align='center'),
                _element_id='wt-faq-empty', _attributes='hidden|hidden', flex_align_items='center', flex_gap=gap(10),
                padding=box(32), border_radius=box(22), background_background='classic', background_color=BG)
    callbox = con(
        con(span("Didn't find your answer?", WHITE, 24, 900, MONT, typography_font_style='italic'),
            span('Call or text and a real person will help.', ON_DARK, 16), flex_gap=gap(6), width=px('auto')),
        con(button('Call [PHONE]', PHONE_HREF, bg=ORANGE, color=NAVY, weight=800, size=15, height=48, padx=20,
                   icon_name='phone', icon_sw=2.4, icon_px=20),
            button('Text us', SMS_HREF, color=WHITE, weight=700, size=15, height=48, padx=22, border_w=1.5,
                   border_c='rgba(255,255,255,0.35)', icon_name='message', icon_sw=2.2, icon_px=20),
            dir='row', flex_wrap='wrap', flex_gap=gap(10), width=px('auto')),
        dir='row', flex_wrap='wrap', flex_justify_content='space-between', flex_align_items='center', flex_gap=gap(18),
        padding=box(28), padding_mobile=box(24, 20), border_radius=box(22), background_background='classic', background_color=NAVY)
    answers = sec(*groups, empty, callbox, bg=WHITE, pt=56, pb=88, pt_m=40, flex_gap=gap(40), boxed_width=px(852))
    return [hero, answers]

# =============================================================================
# 404 (Theme Builder > Single 404)
# =============================================================================
def not_found():
    links = []
    for k in ORDER:
        s_ = SERVICES[k]
        links.append(con(
            icon_tile(s_['icon'], 44, 12, NAVY, ORANGE, 22, 2),
            span(s_['name'], NAVY, 16, 700, MONT, 1.25),
            dir='row', flex_align_items='center', flex_gap=gap(12), flex_wrap_mobile='nowrap', padding=box(12),
            border_radius=box(16), background_background='classic', background_color=WHITE, border_border='solid',
            border_width=box(1), border_color=LINE, html_tag='a', link={'url': s_['url'], 'is_external': '', 'nofollow': ''},
            background_hover_background='classic', background_hover_color=ORANGE_TINT, css_classes='wt-card'))
    grid = con(*links, container_type='grid',
               grid_columns_grid={'unit': 'custom', 'size': 'repeat(auto-fill, minmax(280px, 1fr))', 'sizes': []},
               grid_columns_grid_tablet={'unit': 'custom', 'size': 'repeat(2, minmax(0, 1fr))', 'sizes': []},
               grid_columns_grid_mobile={'unit': 'fr', 'size': 1, 'sizes': []},
               grid_rows_grid={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_tablet={'unit': 'custom', 'size': 'auto', 'sizes': []},
               grid_rows_grid_mobile={'unit': 'custom', 'size': 'auto', 'sizes': []}, grid_gaps=gap(12))
    hero = sec(
        heading('404', 'div', 'rgba(0,0,0,0)', **typo(MONT, 900, 'clamp(9rem, 22vw, 18rem)', 0.8, -0.04, style='italic'),
                text_stroke_text_stroke_type='yes', text_stroke_text_stroke=px(3), text_stroke_stroke_color='rgba(255,107,0,0.35)',
                _position='absolute', _offset_orientation_h='end', _offset_x_end=px(-10), _offset_orientation_v='end',
                _offset_y_end=px(-30), _element_width='auto', _css_classes='wt-deco', _attributes='aria-hidden|true'),
        pill(icon('alert', ORANGE, 18, 2.2), heading('Page not found', 'h1', WHITE, **typo(INTER, 700, 14, 'normal', 0.02)),
             bg=NAVY2, gap_=10),
        heading("Wrong turn? <span style=\"color:#FF6B00\">Let's get you back on the road.</span>", 'p', WHITE,
                **typo(MONT, 900, 'clamp(2.4rem, 5vw, 4rem)', 1, style='italic'),
                _element_width='initial', _element_custom_width=px(820), _element_width_mobile='inherit'),
        lead("The page you're looking for has moved or doesn't exist. Pick a service below, head home, or call and "
             "a real person will help.", '#D4DCE7', 19, 1.55, _element_width='initial', _element_custom_width=px(640),
             _element_width_mobile='inherit'),
        con(button('Back to home', '/', bg=ORANGE, color=NAVY, weight=800, size=17, height=56, padx=24),
            button('See all services', '/services/', color=WHITE, weight=700, size=16, height=56, padx=22,
                   border_w=1.5, border_c='rgba(255,255,255,0.35)', icon_name='arrow', icon_sw=2.4, icon_px=18, icon_end=True),
            button('Call [PHONE]', PHONE_HREF, color=WHITE, weight=700, size=16, height=56, padx=22,
                   border_w=1.5, border_c='rgba(255,255,255,0.35)', icon_name='phone', icon_sw=2.4, icon_px=20),
            dir='row', flex_wrap='wrap', flex_gap=gap(12)),
        bg=NAVY, pt=96, pb=96, pt_m=56, pb_m=64, flex_gap=gap(22), overflow='hidden')
    more = sec(con(eyebrow('WHERE TO NEXT'), h2('Popular services'), flex_gap=gap(12)), grid,
               text('<p>Looking for something else? Read our <a href="/faqs/">towing FAQs</a> or learn <a href="/about/">about Wassi Towing</a>.</p>',
                    MUTED, link_color=ORANGE_TXT, link_hover_color=NAVY, _css_classes='wt-links', **typo(INTER, 400, 17, 1.6)),
               bg=BG, flex_gap=gap(24))
    return [hero, more, band()]

# =============================================================================
# LEGAL PAGES (sample wording: client to review)
# =============================================================================
LEGAL = {
 'privacy': ('privacy-policy', 'Privacy Policy', 'How Wassi Towing Ltd. collects, uses and protects your personal information.', [
   ('Who we are', 'Wassi Towing Ltd. provides towing and roadside assistance in Calgary, Alberta. Our office is at 120 Falshire Close NE, Calgary, AB. Questions about privacy can go to info@wassitowing.ca or (403) 555-0199.'),
   ('What we collect', 'When you call, text or use our quote tools we may collect your name, phone number, the location of your vehicle, your drop-off address, and details about your vehicle and the problem. If you share your location from your phone, we receive its map coordinates only for that request.'),
   ('How we use it', 'We use your information to quote, dispatch and complete your job, to send you arrival updates and receipts, and to keep records required for insurance, accounting and the law. We do not sell your personal information.'),
   ('Who we share it with', 'We share only what is needed: with the driver assigned to your job, your insurer or roadside plan if you ask us to, payment processors, and authorities when the law requires it.'),
   ('Photos of your vehicle', 'We photograph vehicles at pickup and drop-off to record their condition. These photos are kept with your job record and shared with you on request.'),
   ('How long we keep it', 'We keep job records for as long as needed for the purposes above and to meet legal and tax requirements, then delete or anonymise them.'),
   ('Your choices', 'You can ask to see or correct the personal information we hold about you, or ask questions about how it is handled, by contacting us. We follow Alberta’s Personal Information Protection Act (PIPA).'),
   ('Cookies and analytics', 'Our website uses essential cookies and basic analytics to understand which pages help people most. You can block cookies in your browser settings.'),
   ('Changes', 'We may update this policy from time to time. The latest version is always on this page.')]),
 'terms': ('terms', 'Terms of Service', 'The terms that apply when you use our website or book a service with Wassi Towing Ltd.', [
   ('Quotes and pricing', 'Every job starts with a quote you approve. The quoted price covers the call-out, hook-up and the distance discussed. If the job changes on site, for example extra winching or a different drop-off, the driver tells you the new price before doing the extra work.'),
   ('Arrival times', 'Arrival times are estimates based on traffic, weather and demand. We text you if anything changes.'),
   ('Your vehicle', 'Please remove valuables before towing. We photograph your vehicle at pickup and drop-off to record its condition.'),
   ('Payment', 'Payment is due when the job is complete unless your insurer or roadside plan has agreed to pay us directly.'),
   ('Safety', 'If anyone is hurt or in danger, call 911 first. Our drivers may decline or pause work if conditions are unsafe.'),
   ('Website use', 'Information on this website is general and may change. Prices shown on the website are estimates; your confirmed quote is what applies.'),
   ('Contact', 'Wassi Towing Ltd., 120 Falshire Close NE, Calgary, AB · (403) 555-0199 · info@wassitowing.ca')]),
}

def legal_page(key):
    slug, title, intro, sections = LEGAL[key]
    hero = sec(heading(title, 'h1', WHITE, **typo(MONT, 900, 'clamp(2.4rem, 5vw, 3.6rem)', 1.05, style='italic')),
               lead(intro, '#D4DCE7', 18, 1.55), span('Last updated: December 2026', ON_DARK, 14, 600),
               bg=NAVY, pt=72, pb=56, pt_m=48, pb_m=40, flex_gap=gap(14), boxed_width=px(852))
    blocks = []
    for h, t in sections:
        blocks.append(con(heading(h, 'h2', NAVY, **typo(MONT, 800, 22, 1.25)), lead(t, MUTED, 17, 1.7), flex_gap=gap(8)))
    body_ = sec(*blocks, bg=WHITE, pt=56, pb=72, flex_gap=gap(28), boxed_width=px(852))
    return [hero, body_]
