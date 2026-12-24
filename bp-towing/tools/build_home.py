"""Build the BP Towing home page (page 4478) from native Elementor widgets only.

No HTML widgets, no custom CSS classes: every style lives in widget settings so
anyone can edit it in the Elementor panel. Keeps the header/footer templates,
both forms (same element ids, so webhook + submissions history stay), the work
gallery, the video, and the Trustindex reviews shortcode.

Usage: python3 build_home.py home.json out.json
"""
import json, random, sys, copy

random.seed('bp-home-2026-12')
used = set()
def nid():
    while True:
        i = '%07x' % random.getrandbits(28)
        if i not in used:
            used.add(i); return i

# ---- palette / type -------------------------------------------------------
NAVY, INK, NAVY2 = '#0A1430', '#050913', '#101F47'
RED, RED2 = '#E5222D', '#B8111B'
BG, TEXT, HEAD, MUTE, WHITE = '#F3F5FA', '#4A5470', '#0A1430', '#8790A8', '#FFFFFF'
FH, FB = 'Archivo', 'Manrope'
PHONE_URL = 'tel:+14039912265'
U = 'https://bptowingservice.ca'

def px(v): return {'unit': 'px', 'size': v, 'sizes': []}
def box(t, r=None, b=None, l=None, unit='px'):
    r = t if r is None else r; b = t if b is None else b; l = r if l is None else l
    return {'unit': unit, 'top': str(t), 'right': str(r), 'bottom': str(b), 'left': str(l), 'isLinked': False}
def shadow(v=18, blur=40, spread=-18, c='rgba(10,20,48,0.22)'):
    return {'box_shadow_box_shadow_type': 'yes',
            'box_shadow_box_shadow': {'horizontal': 0, 'vertical': v, 'blur': blur, 'spread': spread, 'color': c}}

def typo(group, fam, size, weight, lh=None, msize=None, tsize=None, ls=None, tt=None):
    """Elementor typography group control. group e.g. 'typography', 'title_typography', 'typography_number'."""
    g = group or 'typography'
    d = {f'{g}_typography': 'custom', f'{g}_font_family': fam, f'{g}_font_weight': str(weight), f'{g}_font_size': px(size)}
    if tsize: d[f'{g}_font_size_tablet'] = px(tsize)
    if msize: d[f'{g}_font_size_mobile'] = px(msize)
    if lh: d[f'{g}_line_height'] = {'unit': 'em', 'size': lh, 'sizes': []}
    if ls is not None: d[f'{g}_letter_spacing'] = px(ls)
    if tt: d[f'{g}_text_transform'] = tt
    return d

# ---- element factories ----------------------------------------------------
def W(wtype, settings, **extra):
    return {'id': nid(), 'elType': 'widget', 'widgetType': wtype, 'isInner': False,
            'settings': {**settings, **extra}, 'elements': []}

def C(children, inner=True, **s):
    # padding 0 by default: Elementor's 10px default container padding stacks up on mobile
    st = {'content_width': 'full', 'flex_direction': 'column', 'padding': box(0)}
    if 'padding' not in s: st['padding_mobile'] = box(0)
    st.update(s)
    return {'id': nid(), 'elType': 'container', 'isInner': inner, 'settings': st, 'elements': children}

def section(children, bg=None, pad=(96, 24, 96, 24), mpad=(56, 12, 56, 12), tag='section', **s):
    st = {'content_width': 'boxed', 'boxed_width': px(1440), 'flex_direction': 'column',
          'flex_gap': {'unit': 'px', 'size': 48, 'column': '48', 'row': '48'},
          'padding': box(*pad), 'padding_mobile': box(*mpad), 'html_tag': tag}
    if bg: st.update({'background_background': 'classic', 'background_color': bg})
    st.update(s)
    return {'id': nid(), 'elType': 'container', 'isInner': False, 'settings': st, 'elements': children}

def grid(children, cols, tcols=2, mcols=1, gap=24, **s):
    st = {'content_width': 'full', 'container_type': 'grid', 'padding': box(0), 'padding_mobile': box(0),
          'grid_columns_grid': {'unit': 'fr', 'size': cols, 'sizes': []},
          'grid_columns_grid_tablet': {'unit': 'fr', 'size': tcols, 'sizes': []},
          'grid_columns_grid_mobile': {'unit': 'fr', 'size': mcols, 'sizes': []},
          'grid_rows_grid': {'unit': 'fr', 'size': 1, 'sizes': []},
          'grid_gaps': {'column': str(gap), 'row': str(gap), 'isLinked': True, 'unit': 'px'},
          'grid_auto_flow': 'row'}
    st.update(s)
    return {'id': nid(), 'elType': 'container', 'isInner': True, 'settings': st, 'elements': children}

def row(children, gap=48, mobile_col=True, align='center', **s):
    st = {'flex_direction': 'row', 'flex_wrap': 'nowrap', 'flex_align_items': align,
          'flex_gap': {'unit': 'px', 'size': gap, 'column': str(gap), 'row': str(gap)}}
    if mobile_col: st['flex_direction_mobile'] = 'column'; st['flex_direction_tablet'] = 'column'
    st.update(s)
    return C(children, **st)

def col(children, w=50, gap=20, **s):
    st = {'width': {'unit': '%', 'size': w, 'sizes': []}, 'width_tablet': {'unit': '%', 'size': 100, 'sizes': []},
          'width_mobile': {'unit': '%', 'size': 100, 'sizes': []},
          'flex_gap': {'unit': 'px', 'size': gap, 'column': str(gap), 'row': str(gap)}}
    st.update(s)
    return C(children, **st)

def eyebrow(text, color=RED, align='left'):
    return W('heading', {'title': text, 'header_size': 'div', 'title_color': color, 'align': align,
                         **typo('', FH, 14, 700, 1.2, ls=2, tt='uppercase')})

def H(text, tag='h2', color=HEAD, size=42, msize=28, align='left', weight=800, lh=1.15, tsize=None, **extra):
    return W('heading', {'title': text, 'header_size': tag, 'title_color': color, 'align': align,
                         **typo('', FH, size, weight, lh, msize=msize, tsize=tsize), **extra})

def T(html, color=TEXT, size=17, align='left', msize=16, lh=1.7):
    return W('text-editor', {'editor': html, 'text_color': color, 'align': align,
                             **typo('', FB, size, 400, lh, msize=msize)})

def btn(text, url, style='red', icon='fas fa-phone-alt', after=False, size=16, full_mobile=False):
    bgc = {'red': RED, 'white': WHITE, 'ghost': 'rgba(255,255,255,0)', 'navy': NAVY, 'outline': 'rgba(255,255,255,0)'}[style]
    fg = {'red': WHITE, 'white': RED, 'ghost': WHITE, 'navy': WHITE, 'outline': NAVY}[style]
    s = {'text': text, 'link': {'url': url, 'is_external': '', 'nofollow': ''},
         'background_color': bgc, 'button_text_color': fg,
         'button_background_hover_color': {'red': RED2, 'white': NAVY, 'ghost': WHITE, 'navy': RED, 'outline': NAVY}[style],
         'hover_color': {'red': WHITE, 'white': WHITE, 'ghost': NAVY, 'navy': WHITE, 'outline': WHITE}[style],
         'border_radius': box(999), 'text_padding': box(16, 28),
         **typo('', FH, size, 700, 1.1)}
    if style in ('ghost', 'outline'):
        s.update({'border_border': 'solid', 'border_width': box(2), 'border_color': WHITE if style == 'ghost' else NAVY})
    if icon:
        s.update({'selected_icon': {'value': icon, 'library': 'fa-solid'}, 'icon_indent': px(10)})
        if after: s['icon_align'] = 'row-reverse'
    if style == 'red':
        s.update({'button_box_shadow_box_shadow_type': 'yes',
                  'button_box_shadow_box_shadow': {'horizontal': 0, 'vertical': 12, 'blur': 28, 'spread': -10, 'color': 'rgba(229,34,45,0.55)'}})
    if full_mobile: s['align_mobile'] = 'justify'
    return W('button', s)

def img(mid, url, alt, h=None, mh=None, radius=22, fit='cover', size='large'):
    s = {'image': {'id': mid, 'url': url, 'alt': alt, 'source': 'library', 'size': ''}, 'image_size': size,
         'image_border_radius': box(radius), 'width': {'unit': '%', 'size': 100, 'sizes': []}}
    if h:
        s.update({'height': px(h), 'object-fit': fit})
        if mh: s['height_mobile'] = px(mh)
    s.update(shadow(24, 48, -20, 'rgba(10,20,48,0.30)'))
    return W('image', s)

def icon_box(icon, title, desc, tag='h3', dark=False, pos='top', link=None, isize=26, tsize=20):
    s = {'selected_icon': {'value': icon, 'library': 'fa-solid'}, 'view': 'stacked', 'shape': 'rounded',
         'primary_color': RED, 'secondary_color': WHITE, 'icon_size': px(isize), 'icon_padding': px(16),
         'title_text': title, 'description_text': desc, 'title_size': tag, 'position': pos,
         'text_align': 'left', 'title_bottom_space': px(10), 'icon_space': px(18),
         'title_color': WHITE if dark else HEAD, 'description_color': '#C6CCDD' if dark else TEXT,
         **typo('title_typography', FH, tsize, 700, 1.25), **typo('description_typography', FB, 15.5, 400, 1.65)}
    if link: s['link'] = {'url': link, 'is_external': '', 'nofollow': ''}
    return W('icon-box', s)

def card(children, dark=False, pad=28, hover=True, **s):
    st = {'background_background': 'classic', 'background_color': NAVY2 if dark else WHITE,
          'border_radius': box(22), 'padding': box(pad), 'padding_mobile': box(16),
          'flex_gap': {'unit': 'px', 'size': 14, 'column': '14', 'row': '14'},
          'border_border': 'solid', 'border_width': box(1),
          'border_color': 'rgba(255,255,255,0.10)' if dark else 'rgba(10,20,48,0.08)'}
    st.update(shadow(18, 40, -22, 'rgba(0,0,0,0.45)' if dark else 'rgba(10,20,48,0.18)'))
    if hover:
        st.update({'_transform_translate_popover_hover': 'transform',
                   '_transform_translateY_effect_hover': px(-6),
                   '_transform_transition_hover': {'unit': 'px', 'size': 300, 'sizes': []},
                   'border_color_hover': RED})
    st.update(s)
    return C(children, **st)

def icon_list(items, color=TEXT, icolor=RED, size=16, inline=False, gap=10):
    s = {'icon_list': [{'_id': nid(), 'text': t, 'selected_icon': {'value': i, 'library': 'fa-solid'},
                        **({'link': {'url': l, 'is_external': '', 'nofollow': ''}} if l else {})}
                       for (i, t, *rest) in items for l in [rest[0] if rest else None]],
         'icon_color': icolor, 'text_color': color, 'icon_size': px(16), 'space_between': px(gap),
         'text_indent': px(10), **typo('icon_typography', FB, size, 600, 1.5)}
    if inline: s['view'] = 'inline'
    return W('icon-list', s)

def counter(n, suffix, title, prefix=''):
    return W('counter', {'starting_number': 0, 'ending_number': n, 'suffix': suffix, 'prefix': prefix,
                         'title': title, 'number_color': WHITE, 'title_color': '#C6CCDD', 'duration': 1800,
                         **typo('typography_number', FH, 46, 800, 1.0, msize=34),
                         **typo('typography_title', FB, 15, 600, 1.4)})

def marquee_row(items, direction='negative', speed=4):
    """Native marquee: a row of short Heading widgets that slides sideways with Elementor's
    Scrolling Effects > Horizontal Scroll. Edit/add items like any heading."""
    kids = [W('heading', {'title': f'✦ {t}', 'header_size': 'div', 'title_color': WHITE,
                          **typo('', FH, 28, 800, 1.0, msize=20, tt='uppercase'),
                          '_element_width': 'auto', '_flex_size': 'none'}) for t in items]
    return C(kids, flex_direction='row', flex_direction_mobile='row', flex_wrap='nowrap', flex_wrap_mobile='nowrap',
             flex_gap={'unit': 'px', 'size': 36, 'column': '36', 'row': '36'},
             motion_fx_motion_fx_scrolling='yes', motion_fx_translateX_effect='yes',
             motion_fx_translateX_direction=direction,
             motion_fx_translateX_speed={'unit': 'px', 'size': speed, 'sizes': []},
             motion_fx_translateX_affectedRange={'unit': '%', 'size': '', 'sizes': {'start': 0, 'end': 100}},
             motion_fx_devices=['desktop', 'tablet', 'mobile'])

def ul(items): return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
def P(*ps): return ''.join(f'<p>{p}</p>' for p in ps)

# ---- images (all real BP Towing job photos) --------------------------------
IM = {
 'hero1': (4542, U+'/wp-content/uploads/2026/10/bp-towing-calgary.jpeg'),
 'hero2': (4603, U+'/wp-content/uploads/2026/11/towing-Porsche-2.jpeg'),
 'hero3': (4471, U+'/wp-content/uploads/2026/09/tow-calgary.jpeg'),
 'hero4': (3160, U+'/wp-content/uploads/2026/04/WhatsApp-Image-2026-03-30-at-11.38.55-PM-3.jpeg'),
 'about': (2867, U+'/wp-content/uploads/2026/03/bp-e1772840163330.jpeg'),
 'emerg': (4370, U+'/wp-content/uploads/2026/07/WhatsApp-Image-2026-07-13-at-5.56.49-AM-2.jpeg'),
 'car': (4392, U+'/wp-content/uploads/2026/07/Auction-Vehicle-Towing-Calgary.jpeg'),
 'flat': (4567, U+'/wp-content/uploads/2026/10/towing-calgary-albarta-3.jpeg'),
 'acc': (2434, U+'/wp-content/uploads/2026/02/11-1.webp'),
 'moto': (4293, U+'/wp-content/uploads/2026/07/motorcycle-towing-calgary.jpeg'),
 'long': (4433, U+'/wp-content/uploads/2026/08/albarta.jpeg'),
 'collage': (4643, U+'/wp-content/uploads/2026/12/roadside-assistance-calgary-bp-towing.jpg'),
 'snow': (3153, U+'/wp-content/uploads/2026/04/WhatsApp-Image-2026-03-30-at-11.41.27-PM-3.jpeg'),
 'why': (4452, U+'/wp-content/uploads/2026/09/WhatsApp-Image-2026-09-04-at-2.10.58-AM-1.jpeg'),
 'cta': (4365, U+'/wp-content/uploads/2026/07/WhatsApp-Image-2026-07-13-at-5.56.51-AM-1.jpeg'),
 'cta2': (4470, U+'/wp-content/uploads/2026/09/tow-lamborghini.jpeg'),
}
def I(k, alt, **kw): return img(IM[k][0], IM[k][1], alt, **kw)

def head_block(eb, h2, intro_html=None, dark=False, align='left', h2size=42, width=820):
    out = [eyebrow(eb, '#FF6B72' if dark else RED, align), H(h2, 'h2', WHITE if dark else HEAD, h2size, 28, align)]
    if intro_html: out.append(T(intro_html, '#C6CCDD' if dark else TEXT, 17, align))
    st = {'flex_gap': {'unit': 'px', 'size': 14, 'column': '14', 'row': '14'}}
    if align == 'center':
        st.update({'content_width': 'boxed', 'boxed_width': px(width), 'padding': box(0)})
    return C(out, **st)

def centred(children, width=820, gap=16):
    """Centred narrow column (boxed inner container = real centring, editable as 'Boxed width')."""
    return C(children, content_width='boxed', boxed_width=px(width), padding=box(0), flex_align_items='center',
             flex_gap={'unit': 'px', 'size': gap, 'column': str(gap), 'row': str(gap)})

def pill(text, bg=RED, fg=WHITE, size=13):
    return H(text, 'div', fg, size, size, weight=700, lh=1.2, _background_background='classic', _background_color=bg,
             _border_radius=box(999), _padding=box(7, 14), _element_width='auto', _flex_size='none')

def link_btn(text, url, color=RED):
    return W('button', {'text': text, 'link': {'url': url, 'is_external': '', 'nofollow': ''},
                        'background_color': 'rgba(255,255,255,0)', 'button_text_color': color, 'hover_color': HEAD,
                        'button_background_hover_color': 'rgba(255,255,255,0)', 'text_padding': box(0),
                        'selected_icon': {'value': 'fas fa-arrow-right', 'library': 'fa-solid'}, 'icon_align': 'row-reverse',
                        'icon_indent': px(8), **typo('', FH, 15, 700, 1.2)})

def tabs(items, icons):
    """Native Nested Tabs, vertical on desktop, accordion on mobile. items = [(tab title, container)]"""
    return {'id': nid(), 'elType': 'widget', 'widgetType': 'nested-tabs', 'isInner': False,
            'settings': {'tabs': [{'_id': nid(), 'tab_title': t, 'tab_icon': {'value': ic, 'library': 'fa-solid'},
                                   'tab_icon_active': {'value': ic, 'library': 'fa-solid'}} for (t, _), ic in zip(items, icons)],
                         'tabs_direction': 'inline-start', 'tabs_justify_vertical': 'start', 'tabs_width': {'unit': '%', 'size': 27, 'sizes': []},
                         'title_alignment': 'start', 'breakpoint_selector': 'mobile',
                         'tabs_title_space_between': px(10), 'tabs_title_spacing': px(28),
                         'tabs_title_background_color_background': 'classic', 'tabs_title_background_color_color': WHITE,
                         'tabs_title_background_color_hover_background': 'classic', 'tabs_title_background_color_hover_color': WHITE,
                         'tabs_title_background_color_active_background': 'classic', 'tabs_title_background_color_active_color': NAVY,
                         'tabs_title_border_border': 'solid', 'tabs_title_border_width': box(1), 'tabs_title_border_color': 'rgba(10,20,48,0.10)',
                         'tabs_title_border_hover_border': 'solid', 'tabs_title_border_hover_width': box(1), 'tabs_title_border_hover_color': RED,
                         'tabs_title_border_active_border': 'solid', 'tabs_title_border_active_width': box(1), 'tabs_title_border_active_color': NAVY,
                         'tabs_title_border_radius': box(14), 'padding': box(18, 20),
                         **typo('title_typography', FH, 17, 700, 1.3),
                         'title_text_color': HEAD, 'title_text_color_hover': RED, 'title_text_color_active': WHITE,
                         'icon_position': 'inline-start', 'icon_size': px(18), 'icon_spacing': px(12),
                         'icon_color': RED, 'icon_color_hover': RED, 'icon_color_active': '#FF6B72',
                         'box_background_color_background': 'classic', 'box_background_color_color': WHITE,
                         'box_border_border': 'solid', 'box_border_width': box(1), 'box_border_color': 'rgba(10,20,48,0.08)',
                         'box_border_radius': box(24), 'box_padding': box(28), 'box_padding_mobile': box(12)},
            'elements': [dict(c, settings={**c['settings'], '_title': t}) for t, c in items]}

# ---------------------------------------------------------------------------
def build(old):
    def find(n, i):
        for e in n:
            if e['id'] == i: return e
            r = find(e.get('elements', []), i)
            if r: return r
    keep = {i: copy.deepcopy(find(old, i)) for i in
            ['4f0fb7f', 'aeecfa2', '3819be1', '00365e6', '16753a7', '11ae913', '19f0551']}
    for i in ['4f0fb7f', 'aeecfa2']:
        keep[i]['settings'].pop('css_classes', None)
        keep[i]['settings'].update({'content_width': 'full', 'padding': box(0), 'padding_mobile': box(0),
                                    'flex_gap': {'unit': 'px', 'size': 0, 'column': '0', 'row': '0'}})
    for k in keep.values():
        k['settings'].pop('_css_classes', None)

    def style_form(f, dark_card=False):
        s = f['settings']
        s.update({'column_gap': px(12), 'row_gap': px(12),
                  'field_text_color': HEAD, 'field_background_color': WHITE,
                  'field_border_color': 'rgba(10,20,48,0.14)', 'field_border_width': box(1),
                  'field_border_radius': box(12),
                  **typo('field_typography', FB, 15, 500, 1.4),
                  'button_background_color': RED, 'button_text_color': WHITE,
                  'button_background_hover_color': RED2, 'button_hover_color': WHITE,
                  'button_border_radius': box(999), 'button_text_padding': box(16, 24),
                  **typo('button_typography', FH, 16, 700, 1.1)})
        return f

    hero_form = style_form(keep['3819be1'])
    hero_form['settings']['button_text'] = 'Request a Tow'
    contact_form = style_form(keep['00365e6'])

    E = []
    E.append(keep['4f0fb7f'])  # header template

    # 1. HERO --------------------------------------------------------------
    hero = section([
        row([
            col([
                eyebrow('24/7 Towing & Roadside Help in Calgary', '#FF6B72'),
                H('Towing Calgary: 24/7 Tow Truck &amp; Roadside Assistance', 'h1', WHITE, 54, 34, tsize=44, lh=1.08),
                T(P('When your car breaks down, gets a flat tire, runs out of fuel, or gets stuck, BP Towing Service '
                    'helps you sort out whether it can be fixed at the roadside or needs a tow, any time of day or night.'),
                  '#D5DAE8', 18, msize=16),
                row([btn('Call (403) 991-2265', PHONE_URL, 'red'),
                     btn('Get a Quote', '#quote', 'ghost', 'fas fa-arrow-right', after=True)],
                    gap=14, mobile_col=False, align='center', flex_wrap='wrap', flex_justify_content='flex-start'),
                icon_list([('fas fa-check-circle', '24 hours a day, 7 days a week'),
                           ('fas fa-check-circle', 'Towing and roadside help in one call'),
                           ('fas fa-check-circle', 'Price discussed before dispatch')],
                          color='#E3E7F2', icolor='#2BE38B', size=15, gap=8),
            ], w=56, gap=22),
            col([
                C([H('Need a Tow? Get Help Now', 'div', HEAD, 24, 21, weight=800),
                   T(P('Share your location and vehicle. We call you back right away.'), TEXT, 15, msize=14),
                   hero_form],
                  background_background='classic', background_color='rgba(255,255,255,0.96)',
                  border_radius=box(24), padding=box(30), padding_mobile=box(20),
                  flex_gap={'unit': 'px', 'size': 10, 'column': '10', 'row': '10'},
                  **shadow(40, 80, -30, 'rgba(5,9,19,0.6)'), _element_id='quote'),
            ], w=44),
        ], gap=56),
    ], pad=(150, 24, 110, 24), mpad=(110, 12, 56, 12),
       background_background='slideshow',
       background_slideshow_gallery=[{'id': IM[k][0], 'url': IM[k][1]} for k in ('hero1', 'hero2', 'hero3', 'hero4')],
       background_slideshow_ken_burns='yes', background_slideshow_slide_duration=6000,
       background_slideshow_transition_duration=1200,
       background_overlay_background='gradient', background_overlay_color='rgba(5,9,19,0.94)',
       background_overlay_color_b='rgba(10,20,48,0.72)', background_overlay_gradient_angle={'unit': 'deg', 'size': 100, 'sizes': []}, background_overlay_opacity={'unit': 'px', 'size': 1, 'sizes': []},
       min_height={'unit': 'vh', 'size': 88, 'sizes': []}, min_height_mobile={'unit': 'vh', 'size': 0, 'sizes': []},
       flex_justify_content='center')
    E.append(hero)

    # 2. MARQUEE + COUNTERS -------------------------------------------------
    svc = ['Auto Towing', 'Roadside Assistance', 'Flatbed Towing', 'Battery Boost', 'Flat Tire Change', 'Fuel Delivery',
           'Winch-Out Recovery', 'Car Lockout', 'Motorcycle Towing', 'Long-Distance Towing', 'Junk Car Removal']
    E.append(section([
        C([marquee_row(svc + svc, 'negative', 4)], overflow='hidden'),
    ], bg=RED, pad=(22, 0, 22, 0), mpad=(16, 0, 16, 0), content_width='full', overflow='hidden', tag='div',
       flex_gap={'unit': 'px', 'size': 0, 'column': '0', 'row': '0'}))
    E.append(section([
        grid([counter(24, '/7', 'Service availability'), counter(5, '.0 ★', 'Google rating'),
              counter(149, '+', 'Google reviews'), counter(7, '+', 'Nearby communities served')],
             4, 2, 2, 24),
    ], bg=NAVY, pad=(56, 24, 56, 24), mpad=(36, 12, 36, 12), tag='div'))

    # 3. INTRO (rest of the doc intro, no new heading) ----------------------
    E.append(section([
        row([
            col([I('about', 'BP Towing flatbed carrying a black car in Calgary', h=520, mh=300)], w=46),
            col([
                eyebrow('About BP Towing Service'),
                H('Some problems are fixed at the roadside. Others need a tow.', 'div', HEAD, 34, 24),
                T(P('BP Towing Service provides 24/7 towing and roadside assistance for drivers dealing with unexpected '
                    'vehicle problems. From emergency car towing and accident transportation to battery boosts, tire changes, '
                    'fuel delivery, vehicle lockouts, and winch-out recovery, we help customers find a suitable solution '
                    'based on their vehicle and situation.',
                    'Our services cover passenger cars, SUVs, light-duty vehicles, motorcycles, and suitable specialty '
                    'vehicles. Whether your vehicle needs a simple roadside service or transportation to a repair shop, '
                    'dealership, or another destination, our team can discuss the available options before dispatch.',
                    'Based at 324 41 Ave NE, Unit B, Calgary, Alberta, BP Towing Service accepts service requests across '
                    'Calgary and selected surrounding communities.')),
                C([icon_box('fas fa-phone-alt', 'Need assistance?',
                            'Call (403) 991-2265 to explain your situation, confirm availability, and discuss the expected service cost.',
                            tag='div', pos='left', link=PHONE_URL, isize=20, tsize=18)],
                  background_background='classic', background_color=BG, border_radius=box(18), padding=box(20),
                  border_border='solid', border_width=box(0, 0, 0, 4), border_color=RED),
            ], w=54, gap=18),
        ], gap=64),
    ], bg=WHITE))

    # 4. TOWING SERVICES (vertical tabs: list of services left, photo + details right) ------
    def svc_pane(k, alt, title, html, link, label='Learn more'):
        return C([row([col([I(k, alt, h=460, mh=220, radius=18)], w=44),
                       col([H(title, 'h3', HEAD, 28, 22, weight=800, lh=1.2),
                            T(html, TEXT, 16, msize=15, lh=1.7),
                            row([btn(label, link, 'red', 'fas fa-arrow-right', after=True, size=15),
                                 link_btn('Call (403) 991-2265', PHONE_URL, NAVY)],
                                gap=22, mobile_col=False, flex_wrap='wrap')], w=56, gap=16)],
                      gap=36, align='flex-start')], padding=box(26), padding_mobile=box(14))
    tow_items = [
        svc_pane('emerg', 'BP Towing flatbed loading an SUV at night in Calgary', 'Emergency Towing Calgary',
                 P('Vehicle breakdowns rarely happen at convenient times. Your engine might stop during a commute, your vehicle may overheat on a busy road, or a mechanical problem may leave you unable to continue.',
                   'BP Towing Service provides 24-hour emergency towing for breakdowns, accident-related transportation, and other situations where a vehicle needs to be moved.',
                   'When you call, give your exact location, vehicle make and model, and a description of the problem. On a highway or busy road, mention the direction of travel and nearest exit.'),
                 PHONE_URL, 'Call for a tow'),
        svc_pane('car', 'Grey Hyundai sedan on a BP Towing flatbed', 'Car Towing and Auto Towing',
                 P('Car towing is commonly required when a vehicle develops a mechanical problem, stops starting, or becomes unsafe to drive. We provide auto towing for suitable passenger cars, SUVs, and light-duty vehicles to a mechanic, dealership, home, or another agreed destination.',
                   'Common reasons for requesting car towing include:') +
                 ul(['Engine failure or overheating.', 'Transmission and drivetrain problems.', 'Electrical faults and starting issues.',
                     'Damaged wheels or suspension.', 'Collision-related vehicle damage.', 'Vehicles that have been sitting unused and cannot be driven.']) +
                 P('An AWD vehicle, a lowered car, or a vehicle with damaged wheels may need a particular towing method, so share these details in advance.'),
                 U + '/auto-towing-calgary/'),
        svc_pane('flat', 'Yellow Corvette secured on a BP Towing flatbed', 'Flatbed Towing',
                 P('Flatbed towing loads a vehicle onto a platform attached to the tow truck, so it travels with all four wheels off the road. It is useful when the vehicle should not be moved with its wheels rotating.',
                   'Flatbed towing is commonly considered for:') +
                 ul(['All-wheel-drive (AWD) vehicles.', 'Luxury and specialty cars.', 'Lowered vehicles with limited ground clearance.',
                     'Accident-damaged vehicles.', 'Vehicles with certain drivetrain or transmission concerns.', 'Cars that require additional care during transportation.']) +
                 P("The correct towing method should always follow the manufacturer's recommendations. BP Towing Service offers flatbed transportation for vehicles that require this method."),
                 U + '/special-vehicle-towing/'),
        svc_pane('acc', 'Accident-damaged pickup truck on a BP Towing flatbed', 'Accident and Collision Towing',
                 P('A vehicle involved in an accident may be unsafe to drive even if the engine still starts. Problems with the steering, suspension, brakes, wheels, or underbody affect how it handles.',
                   'Accident towing moves damaged vehicles from collision locations to repair facilities, dealerships, or other agreed destinations. When requesting it, tell us:') +
                 ul(['The location of the vehicle.', 'The make and model.', 'Visible body or mechanical damage.',
                     'Whether the wheels can move freely.', 'Any steering or access restrictions.', 'The intended delivery location.']) +
                 P('<strong>If an accident involves injuries or immediate danger, contact emergency services before arranging vehicle transportation.</strong>'),
                 U + '/auto-towing-calgary/'),
        svc_pane('moto', 'Motorcycle strapped onto a BP Towing flatbed in Calgary', 'Motorcycle and Specialty Vehicle Towing',
                 P('Motorcycles and specialty vehicles need different handling from standard passenger cars. Their weight distribution, dimensions, bodywork, and ground clearance affect how they should be loaded and secured.',
                   'Motorcycle towing may be needed after a breakdown, mechanical failure, accident, or when a motorcycle needs transportation without being ridden. BP Towing Service provides motorcycle and suitable specialty vehicle transportation using appropriate equipment and securing methods.',
                   "Share the motorcycle's make and model, its condition, and any special handling requirements so we can confirm the equipment is suitable."),
                 U + '/motorcycle-towing/'),
        svc_pane('long', 'BP Towing wrecker towing an Audi from Calgary to Cochrane', 'Long-Distance Towing',
                 P('Sometimes a breakdown happens outside the city, a vehicle needs to reach a particular dealership, or an owner needs transportation between communities. Long-distance towing moves a vehicle over an extended route without it being driven.',
                   'Before arranging transportation, consider:') +
                 ul(['Pickup and delivery addresses.', 'Total travel distance.', 'Vehicle dimensions and condition.',
                     'Accessibility at both locations.', 'Any special transportation requirements.']) +
                 P('We accept long-distance requests for selected destinations in Alberta and neighbouring provinces. Contact us with both addresses to discuss availability and estimated charges.'),
                 U + '/long-distance-towing/'),
    ]
    tow_titles = ['Emergency Towing', 'Car & Auto Towing', 'Flatbed Towing', 'Accident Towing', 'Motorcycle & Specialty', 'Long-Distance Towing']
    tow_icons = ['fas fa-bolt', 'fas fa-car', 'fas fa-truck-moving', 'fas fa-car-crash', 'fas fa-motorcycle', 'fas fa-route']
    def extra_card(k_id, k_url, alt, title, text, link):
        return card([img(k_id, k_url, alt, h=210, mh=200, radius=16),
                     C([H(title, 'h3', HEAD, 21, 20, weight=800), T(P(text), TEXT, 15.5, msize=15, lh=1.6),
                        link_btn('Learn more', link)], padding=box(4, 8, 8, 8),
                       flex_gap={'unit': 'px', 'size': 10, 'column': '10', 'row': '10'})], pad=14)
    E.append(section([
        head_block('What We Tow', '24/7 Towing Services Calgary',
                   P('A vehicle may become unsafe to drive because of mechanical failure, overheating, transmission problems, electrical faults, or collision damage. Continuing to drive can cause additional damage or put you and other road users at risk.',
                     "Towing moves a disabled vehicle without relying on its own engine or drivetrain. The right method depends on the vehicle's condition, size, drivetrain, and pickup location. BP Towing Service offers different towing options to transport vehicles to repair facilities, dealerships, homes, and other agreed destinations."),
                   align='center', width=900),
        tabs(list(zip(tow_titles, tow_items)), tow_icons),
        C([row([H('Also available from BP Towing', 'div', HEAD, 24, 21, weight=800), pill('More services', BG, RED)],
               gap=14, mobile_col=False, align='center', flex_wrap='wrap'),
           grid([extra_card(2281, U + '/wp-content/uploads/2026/02/photo_2026-02-14_11-20-37.webp', 'Damaged pickup on a BP Towing flatbed for junk car removal',
                            'Junk Car Removal', 'Cash for junk, scrap and damaged cars, running or not, with free towing in Calgary.', U + '/junk-car-removal-calgary/'),
                 extra_card(4415, U + '/wp-content/uploads/2026/08/scissor-lift-flatbed-blog.png', 'Scissor lift secured on a BP Towing flatbed',
                            'Local Hauling', 'Scissor lifts, small machinery and other equipment moved safely across Calgary.', U + '/local-hauling/'),
                 extra_card(4604, U + '/wp-content/uploads/2026/11/towing-Porsche-1-1.jpeg', 'Porsche loaded on a BP Towing flatbed',
                            'Special Vehicle Towing', 'Careful flatbed transport for exotic, luxury, classic and lowered vehicles.', U + '/special-vehicle-towing/')],
                3, 3, 1, 24)],
          flex_gap={'unit': 'px', 'size': 22, 'column': '22', 'row': '22'}, padding=box(16, 0, 0, 0)),
    ], bg=BG))

    # 5. ROADSIDE ASSISTANCE (dark) ----------------------------------------
    def rs_card(icon, title, html, link):
        return card([icon_box(icon, title, '', tag='h3', dark=True, isize=22, tsize=21),
                     T(html, '#C6CCDD', 15.5, msize=15, lh=1.65),
                     btn('Learn more', link, 'ghost', 'fas fa-arrow-right', after=True, size=14)],
                    dark=True, pad=26)
    rs_cards = [
        rs_card('fas fa-car-battery', 'Car Battery Boost and Jump Start',
                P('A discharged battery is a common reason a vehicle refuses to start. It can happen after leaving the headlights on, in cold weather, or when an ageing battery can no longer hold a charge.',
                  'We provide battery boost and jump-start assistance for suitable cars, SUVs, and light trucks at home, work, or in a parking lot.',
                  'If the problem returns after a boost, the battery or charging system may need professional inspection. A jump start does not repair a damaged battery, faulty alternator, or underlying electrical issue.'),
                U + '/vehicle-jump-start-calgary/'),
        rs_card('fas fa-tools', 'Flat Tire Change and Roadside Tire Assistance',
                P('A flat tire can result from a puncture, damaged valve, road debris, or a sudden loss of air pressure. With a usable spare, a roadside tire change may let you continue without a tow. Before requesting help, check whether:') +
                ul(['Your vehicle has a spare tire.', 'The spare is properly inflated and usable.',
                    'The damaged tire or wheel has visible structural damage.', 'The vehicle is parked in a safe and accessible location.']) +
                P('If there is no usable spare or the wheel is badly damaged, towing may be the better option.'),
                U + '/flat-tire-change-or-replacement/'),
        rs_card('fas fa-gas-pump', 'Emergency Fuel Delivery',
                P('Running out of fuel can leave your vehicle stranded, but a full tow is not always necessary. Fuel delivery provides enough to reach a nearby station, provided the vehicle has no other mechanical problem.',
                  'Give your exact location and confirm whether your vehicle needs regular gasoline, premium gasoline, or diesel.',
                  'If the vehicle has been filled with the wrong fuel, do not start it. Explain the situation when you call so the next step can be discussed.'),
                U + '/fuel-delivery/'),
        rs_card('fas fa-key', 'Car Lockout and Vehicle Unlock Service',
                P('Locking your keys inside your vehicle is frustrating, especially away from home. Lockout assistance helps you regain access without unnecessarily damaging the door, window, or locking system.',
                  "The unlocking method depends on the vehicle's make, model, security system, and door design. Proof of ownership or authorization may be requested before access is provided."),
                U + '/roadside-assistance/'),
        rs_card('fas fa-link', 'Winch-Out and Vehicle Recovery',
                P('Snowbanks, mud, ice, and roadside ditches can leave a vehicle unable to move. Spinning the wheels can dig it deeper. Winch-out recovery uses specialized equipment to pull it towards stable ground when conditions allow. Before recovery we consider:') +
                ul(['How deeply the vehicle is stuck.', 'The type and condition of the ground.', "The vehicle's position and weight.",
                    'Available recovery attachment points.', 'Nearby vehicles, structures, and obstacles.']) +
                P('If the vehicle is damaged or cannot be recovered safely in place, towing may be needed.'),
                U + '/winch-out-service-calgary/'),
    ]
    rs_titles = ['Car Battery Boost and Jump Start', 'Flat Tire Change and Roadside Tire Assistance', 'Emergency Fuel Delivery',
                 'Car Lockout and Vehicle Unlock Service', 'Winch-Out and Vehicle Recovery']
    rs_acc = {'id': nid(), 'elType': 'widget', 'widgetType': 'nested-accordion', 'isInner': False,
              'settings': {'items': [{'item_title': t, '_id': nid()} for t in rs_titles],
                           'title_tag': 'h3', 'faq_schema': '', 'default_state': 'expanded', 'max_items_expended': 'one',
                           'accordion_item_title_icon': {'value': 'fas fa-plus', 'library': 'fa-solid'},
                           'accordion_item_title_icon_active': {'value': 'fas fa-minus', 'library': 'fa-solid'},
                           'accordion_item_title_space_between': px(12), 'accordion_item_title_distance_from_content': px(0),
                           'accordion_item_title_position_horizontal': 'stretch', 'accordion_item_title_icon_position': 'end',
                           'accordion_background_normal_background': 'classic', 'accordion_background_normal_color': WHITE,
                           'accordion_background_hover_background': 'classic', 'accordion_background_hover_color': WHITE,
                           'accordion_background_active_background': 'classic', 'accordion_background_active_color': WHITE,
                           'accordion_border_normal_border': 'solid', 'accordion_border_normal_width': box(0, 0, 0, 4), 'accordion_border_normal_color': WHITE,
                           'accordion_border_hover_border': 'solid', 'accordion_border_hover_width': box(0, 0, 0, 4), 'accordion_border_hover_color': RED,
                           'accordion_border_active_border': 'solid', 'accordion_border_active_width': box(0, 0, 0, 4), 'accordion_border_active_color': RED,
                           'accordion_border_radius': box(16), 'accordion_padding': box(22, 26),
                           **typo('title_typography', FH, 19, 700, 1.3, msize=17),
                           'icon_size': px(15), 'normal_icon_color': RED, 'hover_icon_color': RED, 'active_icon_color': RED,
                           'content_background_background': 'classic', 'content_background_color': WHITE,
                           'content_border_border': 'solid', 'content_border_width': box(0, 0, 0, 4), 'content_border_color': RED,
                           'content_border_radius': box(0, 0, 16, 16)},
              'elements': [C([dict(c['elements'][1], settings={**c['elements'][1]['settings'], 'text_color': TEXT}),
                              link_btn('Learn more', c['elements'][2]['settings']['link']['url'], RED)],
                             padding=box(0, 26, 24, 26), flex_gap={'unit': 'px', 'size': 6, 'column': '6', 'row': '6'})
                           for c in rs_cards]}
    E.append(section([
        row([
            col([eyebrow('No Tow Needed?', '#FF6B72'),
                 H('Roadside Assistance: Help Without a Full Tow', 'h2', WHITE, 42, 28),
                 T(P('Not every vehicle problem requires transportation to a repair facility. Some issues can be resolved where the vehicle has stopped, so you can continue your journey without arranging a full tow.',
                     'Roadside assistance is designed for common problems such as discharged batteries, flat tires, empty fuel tanks, and vehicle lockouts.',
                     "BP Towing Service provides 24/7 roadside assistance for suitable situations. The right service depends on the vehicle's condition, the problem, and whether it can safely return to the road."),
                   '#C6CCDD'),
                 I('collage', 'BP Towing roadside assistance in Calgary: lockout, battery boost, winch-out and tire changes', radius=22),
                 btn('Call for Roadside Help', PHONE_URL, 'red')], w=46, gap=20),
            col([rs_acc], w=54, sticky='top', sticky_on=['desktop'], sticky_offset=110, sticky_parent='yes'),
        ], gap=56, align='flex-start'),
    ], bg=INK, background_background='gradient', background_color=INK, background_color_b=NAVY,
       background_gradient_angle={'unit': 'deg', 'size': 160, 'sizes': []}))

    # 6. WHICH ONE DO YOU NEED -------------------------------------------------
    pairs = [('fas fa-car-battery', 'Discharged battery', 'Battery boost'),
             ('fas fa-life-ring', 'Flat tire with a usable spare', 'Tire change'),
             ('fas fa-gas-pump', 'Empty fuel tank', 'Fuel delivery'),
             ('fas fa-key', 'Keys locked inside', 'Vehicle lockout'),
             ('fas fa-snowflake', 'Vehicle stuck in snow or mud', 'Winch-out recovery'),
             ('fas fa-cogs', 'Engine or transmission failure', 'Vehicle towing'),
             ('fas fa-car-crash', 'Collision-related damage', 'Accident towing'),
             ('fas fa-exclamation-triangle', 'Vehicle cannot be driven safely', 'Appropriate towing and recovery')]
    def vs_row(icon, prob, sol, dark):
        return row([icon_list([(icon, prob)], WHITE if dark else HEAD, '#FF6B72' if dark else RED, 16, gap=0),
                    pill(sol, RED if dark else NAVY, WHITE, 13)],
                   gap=12, mobile_col=False, align='center', flex_justify_content='space-between',
                   flex_direction_mobile='column', flex_align_items_mobile='flex-start', flex_gap_mobile={'unit': 'px', 'size': 8, 'column': '8', 'row': '8'},
                   padding=box(14, 0), border_border='solid', border_width=box(0, 0, 1, 0),
                   border_color='rgba(255,255,255,0.12)' if dark else 'rgba(10,20,48,0.08)')
    def vs_card(dark, icon, title, sub, rows):
        return C([icon_box(icon, title, sub, tag='h3', dark=dark, pos='left', isize=22, tsize=23),
                  C([vs_row(i, p, s2, dark) for i, p, s2 in rows], flex_gap={'unit': 'px', 'size': 0, 'column': '0', 'row': '0'})],
                 background_background='classic', background_color=NAVY if dark else WHITE,
                 border_radius=box(24), padding=box(34), padding_mobile=box(16),
                 border_border='solid', border_width=box(1), border_color='rgba(10,20,48,0.08)',
                 flex_gap={'unit': 'px', 'size': 18, 'column': '18', 'row': '18'},
                 width={'unit': '%', 'size': 50, 'sizes': []}, width_tablet={'unit': '%', 'size': 100, 'sizes': []},
                 **shadow(24, 50, -26, 'rgba(10,20,48,0.30)'))
    E.append(section([
        head_block('Quick Guide', 'Roadside Assistance or Towing: Which One Do You Need?',
                   P('The right service depends on what has happened to your vehicle and whether it can safely return to the road.'),
                   align='center'),
        row([vs_card(False, 'fas fa-tools', 'Usually Fixed at the Roadside', 'You can often drive away once we are done.', pairs[:4]),
             vs_card(True, 'fas fa-truck-pickup', 'Usually Needs a Tow', 'The vehicle should be moved, not driven.', pairs[4:])],
            gap=28, align='stretch'),
        row([col([T(P('<strong>Example:</strong> a vehicle that refuses to start because of a discharged battery may only need a jump start. However, if the engine has seized or the transmission has failed, towing to a repair facility is generally more appropriate.',
                     'If you are unsure which service is needed, explain the symptoms to our team. We can discuss the available options before arranging assistance.'), TEXT, 16)], w=70),
             col([btn('Not sure? Call us', PHONE_URL, 'red')], w=30, flex_align_items='flex-end', flex_align_items_tablet='flex-start')],
            gap=32, align='center', background_background='classic', background_color=BG, border_radius=box(20),
            padding=box(28, 32), padding_mobile=box(16),
            border_border='solid', border_width=box(0, 0, 0, 4), border_color=RED),
    ], bg=WHITE))

    # 7. CTA BANNER 1 ---------------------------------------------------------
    def cta(h, text, k, eb):
        return section([
            row([col([eyebrow(eb, '#FFD2D4'), H(h, 'div', WHITE, 38, 26), T(P(text), '#FFE9EA', 17)], w=65, gap=12),
                 col([btn('Call (403) 991-2265', PHONE_URL, 'white', size=18)], w=35, flex_align_items='flex-end',
                     flex_align_items_mobile='flex-start')], gap=32),
        ], pad=(72, 24, 72, 24), mpad=(48, 12, 48, 12), tag='div',
           background_background='classic', background_image={'id': IM[k][0], 'url': IM[k][1]},
           background_position='center center', background_size='cover', background_attachment='fixed',
           background_overlay_background='gradient', background_overlay_color='rgba(229,34,45,0.96)',
           background_overlay_color_b='rgba(184,17,27,0.86)', background_overlay_gradient_angle={'unit': 'deg', 'size': 90, 'sizes': []}, background_overlay_opacity={'unit': 'px', 'size': 1, 'sizes': []})
    E.append(cta('Stuck on the side of the road right now?',
                 'Call BP Towing Service any time, day or night. Tell us where you are and what happened, and we will confirm the right help and the expected cost before dispatch.',
                 'cta', 'We answer 24/7'))

    # 8. WHAT TO DO WHEN YOUR VEHICLE BREAKS DOWN -----------------------------
    steps = [('Move to a Safe Location if Possible', 'If the vehicle is still controllable, move it away from moving traffic towards a safe shoulder or parking area. Do not continue driving if the vehicle has serious mechanical damage or unsafe handling.'),
             ('Switch On Your Hazard Lights', 'Hazard lights alert approaching drivers that your vehicle has stopped or is experiencing a problem.'),
             ('Stay Away from Moving Traffic', 'Avoid standing behind or beside a vehicle exposed to passing traffic. If leaving the vehicle is safer, move to a protected area where possible. Follow emergency guidance if the location presents an immediate danger.'),
             ('Identify Your Location', 'Note the nearest intersection, road sign, exit, or recognizable landmark. Accurate location details help a towing operator find the pickup point.'),
             ('Explain the Vehicle Problem', "Give the vehicle's make, model, and a brief description of what happened. Mention any collision damage, leaking fluids, locked wheels, or unusual noises."),
             ('Arrange the Appropriate Assistance', 'Depending on the problem, you may need a battery boost, tire change, fuel delivery, vehicle recovery, or towing to a repair facility.')]
    def num_card(n, title, text, dark=False):
        return row([H(f'{n:02d}', 'div', WHITE, 18, 16, weight=800, lh=1, align='center',
                      _background_background='classic', _background_color=RED, _border_radius=box(14),
                      _padding=box(15, 0), _element_width='initial', _element_custom_width=px(52), _flex_size='none'),
                    C([H(title, 'h3', HEAD, 19, 18, weight=800, lh=1.3), T(P(text), TEXT, 15.5, msize=15, lh=1.65)],
                      flex_gap={'unit': 'px', 'size': 8, 'column': '8', 'row': '8'})],
                   gap=18, mobile_col=False, align='flex-start', padding=box(22, 0), border_border='solid',
                   border_width=box(0, 0, 1, 0), border_color='rgba(10,20,48,0.10)')
    E.append(section([
        row([
            col([eyebrow('Breakdown Safety'), H('What to Do When Your Vehicle Breaks Down', 'h2', HEAD, 42, 28),
                 T(P('Knowing how to respond to a breakdown can help protect you and other road users while you wait for assistance.',
                     'For official Alberta highway and travel information, drivers can also consult <a href="https://511.alberta.ca/" target="_blank" rel="noopener">Alberta 511</a>.')),
                 I('snow', 'Car stuck in a snowy ditch in Calgary waiting for BP Towing', h=380, mh=260)], w=38, gap=18, sticky='top', sticky_on=['desktop'], sticky_offset=110, sticky_parent='yes',
                ),
            col([grid([num_card(i + 1, t, x) for i, (t, x) in enumerate(steps)], 2, 2, 1, 0, grid_gaps={'column': '36', 'row': '0', 'isLinked': False, 'unit': 'px'})], w=62),
        ], gap=48, align='flex-start'),
    ], bg=BG))

    # 9. HOW TO REQUEST -------------------------------------------------------
    req = [('Contact BP Towing Service', 'Call (403) 991-2265 and explain whether you need vehicle towing, a battery boost, tire assistance, fuel delivery, lockout help, or vehicle recovery.'),
           ('Share Your Current Location', 'Give your street address, nearest intersection, business name, or highway landmark. On major roads, mention your direction of travel and the nearest exit.'),
           ('Describe Your Vehicle', "Tell us the vehicle's year, make, model, and condition, and any visible damage, locked wheels, steering issues, or other details that may affect the service."),
           ('Confirm the Quote and Arrival Estimate', 'Ask about the service charge, distance-related costs, additional recovery requirements, and estimated arrival time. Confirm the arrangements before dispatch.'),
           ('Confirm the Destination and Service', 'If towing is required, confirm where the vehicle will be transported. For roadside help, explain any access restrictions or special requirements before the work begins.')]
    def req_row(n, title, text):
        return row([H(f'{n:02d}', 'div', RED, 56, 40, weight=800, lh=1, _element_width='initial',
                      _element_custom_width=px(84), _element_custom_width_mobile=px(56), _flex_size='none'),
                    C([H(title, 'h3', WHITE, 22, 19, weight=800, lh=1.3), T(P(text), '#C6CCDD', 16, msize=15, lh=1.65)],
                      flex_gap={'unit': 'px', 'size': 8, 'column': '8', 'row': '8'})],
                   gap=22, mobile_col=False, align='flex-start', padding=box(26, 0), border_border='solid',
                   border_width=box(1, 0, 0, 0) if n > 1 else box(0), border_color='rgba(255,255,255,0.12)')
    E.append(section([
        row([
            col([eyebrow('Fast Dispatch', '#FF6B72'), H('How to Request Towing or Roadside Assistance', 'h2', WHITE, 42, 28),
                 T(P('Providing accurate information when requesting help makes it easier to understand your situation and arrange suitable equipment.'), '#C6CCDD'),
                 I('hero3', 'BP Towing flatbed carrying a Lamborghini at night in Calgary', h=300, mh=220),
                 btn('Call (403) 991-2265', PHONE_URL, 'red', size=17)], w=40, gap=20, sticky='top', sticky_on=['desktop'], sticky_offset=110, sticky_parent='yes'),
            col([C([req_row(i + 1, t, x) for i, (t, x) in enumerate(req)],
                   flex_gap={'unit': 'px', 'size': 0, 'column': '0', 'row': '0'})], w=60),
        ], gap=72, align='flex-start'),
    ], bg=NAVY, background_background='gradient', background_color=NAVY, background_color_b=INK,
       background_gradient_angle={'unit': 'deg', 'size': 180, 'sizes': []}))

    # 10. OUR WORK GALLERY ----------------------------------------------------
    gal_imgs = [{'id': c['id'], 'url': c['url']} for c in keep['16753a7']['settings']['carousel']]
    def tile(g):
        return W('image', {'image': {'id': g['id'], 'url': g['url'], 'source': 'library', 'size': ''}, 'image_size': 'medium_large',
                           'width': px(340), 'width_mobile': px(240), 'height': px(250), 'height_mobile': px(180),
                           'object-fit': 'cover', 'image_border_radius': box(16),
                           'link_to': 'file', 'open_lightbox': 'yes', '_flex_size': 'none',
                           'opacity_hover': {'unit': 'px', 'size': 0.85, 'sizes': []}})
    MQ_CSS = ("selector{width:max-content!important;max-width:none!important;padding-right:14px;"
              "animation:bpGalleryMarquee %ss linear infinite;%s}\n"
              "selector:hover{animation-play-state:paused}\n"
              "@keyframes bpGalleryMarquee{from{transform:translateX(0)}to{transform:translateX(-50%%)}}")
    def strip(imgs, reverse=False, secs=70):
        # images listed twice so the loop is seamless; speed/direction live in Advanced > Custom CSS
        return C([tile(g) for g in imgs + imgs], flex_direction='row', flex_direction_mobile='row', flex_wrap='nowrap',
                 flex_wrap_mobile='nowrap', flex_gap={'unit': 'px', 'size': 14, 'column': '14', 'row': '14'},
                 custom_css=MQ_CSS % (secs, 'animation-direction:reverse;' if reverse else ''))
    half = (len(gal_imgs) + 1) // 2
    gal = C([strip(gal_imgs[:half], False, 70), strip(gal_imgs[half:], True, 64)],
            overflow='hidden', flex_gap={'unit': 'px', 'size': 14, 'column': '14', 'row': '14'})
    E.append(section([
        head_block('Real Jobs, Real Photos', 'Our Recent Towing Work in Calgary',
                   P('Every photo here is a real BP Towing Service job: cars, SUVs, sports cars, motorcycles and equipment moved safely across Calgary and Alberta.'),
                   align='center'),
        gal,
    ], bg=WHITE, content_width='full', pad=(96, 0, 96, 0), mpad=(64, 0, 64, 0), overflow='hidden'))

    # 11. SERVICE AREAS ---------------------------------------------------------
    areas = [('Northwest Calgary', 'Residential neighbourhoods, shopping areas, and connecting roads throughout the northwest.'),
             ('Northeast Calgary', 'Residential communities, commercial locations, and industrial areas.'),
             ('Southwest Calgary', 'Homes, businesses, parking areas, and surrounding communities.'),
             ('Southeast Calgary', 'Commercial districts, residential streets, and industrial locations.'),
             ('Central Calgary', 'Downtown, Beltline, and surrounding urban areas.')]
    video = keep['19f0551']
    video['settings'].update({'css_filters_css_filter': '', '_border_radius': box(20)})
    routes = ['Deerfoot Trail', 'Stoney Trail', 'Crowchild Trail', 'Glenmore Trail', 'Macleod Trail', 'Sarcee Trail', 'Country Hills Blvd']
    towns = ['Airdrie', 'Chestermere', 'Cochrane', 'Okotoks', 'Balzac', 'Canmore', 'Banff']
    def pills(items, bg, fg):
        return C([pill(t, bg, fg, 14) for t in items], flex_direction='row', flex_direction_mobile='row', flex_wrap='wrap',
                 flex_gap={'unit': 'px', 'size': 8, 'column': '8', 'row': '8'})
    def area_card(a, d):
        return card([icon_box('fas fa-map-marker-alt', a, d, tag='h3', pos='left', isize=18, tsize=18)], pad=20, padding_mobile=box(16))
    E.append(section([
        head_block('Where We Work', 'Towing and Roadside Assistance Service Areas',
                   P("BP Towing Service operates from 324 41 Ave NE, Unit B, Calgary, Alberta, and accepts towing and roadside assistance requests across the city's residential and commercial areas. Our service coverage includes:"),
                   align='center', width=900),
        row([
            col([grid([area_card(a, d) for a, d in areas] +
                      [card([H('Not sure we cover your area?', 'div', WHITE, 18, 18, weight=800),
                             link_btn('Call (403) 991-2265', PHONE_URL, WHITE)],
                            pad=20, padding_mobile=box(16), background_color=RED, border_color=RED,
                            flex_justify_content='center', flex_gap={'unit': 'px', 'size': 10, 'column': '10', 'row': '10'})],
                      2, 2, 1, 16),
                 card([H('Major routes we cover', 'div', WHITE, 18, 18, weight=800),
                       T(P('We also handle requests along major routes, including:'), '#C6CCDD', 14.5, msize=14, lh=1.5),
                       pills(routes, 'rgba(255,255,255,0.10)', WHITE)], dark=True, pad=22, padding_mobile=box(16), hover=False)],
                w=56, gap=16),
            col([video,
                 C([icon_box('fas fa-truck-pickup', 'Outside Calgary: Pickup on Request',
                             'Selected service requests may also be available in these communities:', tag='h3', dark=True, pos='left', isize=20, tsize=20),
                    pills(towns, RED, WHITE),
                    T(P('Availability outside the main service area depends on the pickup location, distance, vehicle condition, and service requirements. Contact us to confirm coverage and any additional travel charges.'), '#C6CCDD', 15, msize=14, lh=1.6),
                    btn('Confirm coverage: (403) 991-2265', PHONE_URL, 'red', size=15)],
                   background_background='classic', background_color=NAVY, border_radius=box(20),
                   padding=box(26), padding_mobile=box(18), flex_gap={'unit': 'px', 'size': 16, 'column': '16', 'row': '16'},
                   **shadow(24, 50, -26, 'rgba(10,20,48,0.35)'))],
                w=44, gap=20, sticky='top', sticky_on=['desktop'], sticky_offset=110, sticky_parent='yes'),
        ], gap=32, align='flex-start'),
    ], bg=BG))

    # 12. COST ------------------------------------------------------------------
    cost = [('fas fa-concierge-bell', 'Type of Service', 'A battery boost, tire change, standard tow, and winch-out recovery involve different work and pricing requirements.'),
            ('fas fa-route', 'Travel Distance', 'For towing, the distance between pickup and delivery locations can affect the total charge.'),
            ('fas fa-truck-pickup', 'Vehicle Specifications', 'Vehicle weight, dimensions, drivetrain, and condition can influence the equipment required.'),
            ('fas fa-parking', 'Pickup Accessibility', 'Underground parking, restricted access, difficult terrain, and recovery conditions can require additional work.'),
            ('fas fa-truck-moving', 'Special Equipment', 'Flatbed transportation and winch-out recovery may involve different charges from standard towing.')]
    E.append(section([
        head_block('Transparent Pricing', 'What Determines the Cost of Towing or Roadside Assistance?',
                   P('The cost of towing depends on more than the distance travelled. Different vehicle types and service situations require different equipment, time, and work. The following factors can influence the total price:'),
                   align='center'),
        grid([card([icon_box(i, t, d, tag='h3', isize=20, tsize=18)], pad=22) for i, t, d in cost], 5, 2, 1, 16),
        centred([T(P('Before confirming a service, ask about the applicable charges and any potential additional costs. This helps you understand the expected price before the work begins.',
                     '<strong>BP Towing Service can discuss a quote based on your vehicle, location, and requested assistance.</strong>'), align='center'),
                 btn('Get a Quote: (403) 991-2265', PHONE_URL, 'red')]),
    ], bg=WHITE))

    # 13. WHY CHOOSE -------------------------------------------------------------
    why = [('fas fa-clock', '24/7 Service Availability', 'Vehicle breakdowns do not follow a fixed schedule. Our service operates around the clock, including weekends and holidays.'),
           ('fas fa-th-large', 'Multiple Assistance Options', 'From vehicle transportation to common roadside problems, contact us for towing, battery boosts, flat tire assistance, fuel delivery, lockouts, and recovery.'),
           ('fas fa-truck', 'Suitable Equipment for Different Vehicles', 'We consider the vehicle type, condition, and transportation requirements when discussing the appropriate towing setup.'),
           ('fas fa-map-marked-alt', 'Local Service Coverage', 'Our operating base is in Calgary, and we accept service requests across the city and selected surrounding communities.'),
           ('fas fa-comments', 'Clear Communication Before Dispatch', 'We ask about your vehicle, location, and problem. You can discuss the service, expected timing, and charges before confirming.'),
           ('fas fa-star', 'Customer Feedback and Real Towing Work', 'Customer reviews and photos of completed jobs show the vehicles and situations we handle. Explore our work gallery and reviews.')]
    E.append(section([
        row([
            col([eyebrow('Why BP Towing', '#FF6B72'), H('Why Choose BP Towing Service?', 'h2', WHITE, 42, 28),
                 T(P('When your vehicle breaks down, you need more than transportation. You need clear communication and assistance that matches the problem.',
                     'BP Towing Service offers towing and roadside assistance options for different vehicle situations.'), '#C6CCDD'),
                 I('why', 'Blue BP Towing wrecker parked outside a Calgary business', h=360, mh=240)], w=38, gap=18),
            col([grid([icon_box(i, t, d, tag='h3', dark=True, isize=20, tsize=18) for i, t, d in why], 2, 2, 1, 30)], w=62),
        ], gap=56, align='center'),
    ], bg=NAVY, background_background='gradient', background_color=NAVY, background_color_b=INK,
       background_gradient_angle={'unit': 'deg', 'size': 200, 'sizes': []}))

    # 14. REVIEWS ----------------------------------------------------------------
    E.append(section([
        head_block('Testimonials', 'What Calgary Drivers Say About Us',
                   P('Rated 5.0 on Google by more than 149 customers. Read what drivers say about our towing and roadside help.'),
                   align='center'),
        keep['11ae913'],
    ], bg=BG))

    # 15. FAQ (nested accordion, h3 titles, FAQ schema) ---------------------------
    faqs = [('Does BP Towing Service provide 24-hour towing?', 'Yes. BP Towing Service operates 24 hours a day, seven days a week, including weekends and holidays. Call (403) 991-2265 to request assistance and confirm availability.'),
            ('Do you offer 24/7 roadside assistance?', 'Yes. We provide roadside assistance for common vehicle problems, including battery boosts, flat tire changes, fuel delivery, vehicle lockouts, and winch-out recovery, subject to job requirements and availability.'),
            ('How much does a tow truck cost?', 'There is no single fixed price for every towing job. The total depends on the vehicle, pickup and delivery distance, towing method, accessibility, and any additional recovery work required. Contact us for a quote based on your situation.'),
            ('How quickly can a tow truck arrive?', 'Arrival time depends on your location, traffic, weather, service requirements, and available equipment. Contact BP Towing Service with your pickup location to discuss the estimated arrival time.'),
            ('Can I get a battery boost without towing my vehicle?', 'Yes. If your vehicle has a discharged battery and no other issue prevents it from starting, a battery boost may be sufficient. If the same problem continues, the battery and charging system should be inspected.'),
            ('Can you change a flat tire at my home or workplace?', 'Yes. We provide on-site flat tire assistance at suitable residential, commercial, and roadside locations. Let us know whether your vehicle has a usable spare tire and whether the wheel is damaged.'),
            ('What should I do if my car runs out of fuel?', 'Move to a safe location if possible, switch on your hazard lights, and contact BP Towing Service. Provide your exact location and the fuel type required so we can discuss fuel delivery.'),
            ('Can you unlock a car if the keys are inside?', "Yes. We provide vehicle lockout assistance. The unlocking method depends on the vehicle's locking system, and proof of ownership or authorization may be requested."),
            ('Do you provide winch-out service for vehicles stuck in snow?', "Yes. We handle suitable recovery requests involving snow, mud, and roadside ditches. The recovery method depends on the vehicle's position, ground conditions, and available equipment."),
            ('Which towing method is suitable for an AWD vehicle?', "Flatbed towing is often appropriate for all-wheel-drive vehicles because it keeps all four wheels off the road. However, the manufacturer's towing instructions should always be followed for the specific vehicle model."),
            ('Can you tow a vehicle after an accident?', "Yes. We accept suitable accident and collision towing requests. The towing method depends on the vehicle's damage, wheel condition, accessibility, and loading requirements."),
            ('Do you provide long-distance towing?', 'Yes. We accept long-distance towing requests for selected destinations in Alberta and neighbouring provinces. Contact us with the pickup and delivery addresses to discuss availability and pricing.'),
            ('Which areas do you serve outside Calgary?', 'Selected service requests may be available in Airdrie, Chestermere, Cochrane, Okotoks, Balzac, Canmore, and Banff. Contact us to confirm coverage and any additional travel charges.')]
    acc = {'id': nid(), 'elType': 'widget', 'widgetType': 'nested-accordion', 'isInner': False,
           'settings': {'items': [{'item_title': q, '_id': nid()} for q, _ in faqs],
                        'title_tag': 'h3', 'faq_schema': 'yes', 'default_state': 'expanded', 'max_items_expended': 'one',
                        'accordion_item_title_icon': {'value': 'fas fa-plus', 'library': 'fa-solid'},
                        'accordion_item_title_icon_active': {'value': 'fas fa-minus', 'library': 'fa-solid'},
                        'accordion_item_title_space_between': px(10), 'accordion_item_title_distance_from_content': px(0),
                        'accordion_item_title_position_horizontal': 'stretch', 'accordion_item_title_icon_position': 'end',
                        'accordion_background_normal_background': 'classic', 'accordion_background_normal_color': BG,
                        'accordion_background_hover_background': 'classic', 'accordion_background_hover_color': '#E9EDF6',
                        'accordion_background_active_background': 'classic', 'accordion_background_active_color': BG,
                        'accordion_border_normal_border': 'none', 'accordion_border_hover_border': 'none', 'accordion_border_active_border': 'none',
                        'accordion_border_radius': box(14), 'accordion_padding': box(20, 24),
                        **typo('title_typography', FH, 17, 700, 1.35, msize=16),
                        'icon_size': px(14), 'normal_icon_color': RED, 'hover_icon_color': RED, 'active_icon_color': RED,
                        'content_background_background': 'classic', 'content_background_color': BG,
                        'content_border_border': 'none', 'content_border_radius': box(0, 0, 14, 14)},
           'elements': [C([T(P(a), TEXT, 16)], padding=box(0, 24, 22, 24)) for _, a in faqs]}
    E.append(section([
        row([
            col([eyebrow('FAQs'), H('Frequently Asked Questions About Towing and Roadside Assistance', 'h2', HEAD, 32, 26),
                 T(P("Can't find your answer? Call our dispatch team and we will help you work out the next step.")),
                 btn('Call (403) 991-2265', PHONE_URL, 'red')], w=36, gap=18, sticky='top', sticky_on=['desktop'], sticky_offset=110, sticky_parent='yes'),
            col([acc], w=64),
        ], gap=56, align='flex-start'),
    ], bg=WHITE))

    # 16. CTA BANNER 2 -------------------------------------------------------------
    E.append(cta('Need a tow truck in Calgary right now?',
                 "Don't wait on the side of the road. Call BP Towing Service and share your location and vehicle details. We'll help you determine the next step.",
                 'cta2', 'Available 24 hours, 7 days a week'))

    # 17. CONTACT + FORM -------------------------------------------------------------
    E.append(section([
        row([
            col([eyebrow('Get in Touch', '#FF6B72'), H('Contact BP Towing Service', 'h2', WHITE, 42, 28),
                 T(P('A breakdown, flat tire, discharged battery, or vehicle lockout can interrupt your plans. Getting the right assistance can help you deal with the situation and decide what needs to happen next.',
                     'BP Towing Service provides towing and roadside assistance for drivers who need vehicle transportation or help with common roadside problems.'), '#C6CCDD'),
                 icon_list([('fas fa-map-marker-alt', '324 41 Ave NE, Unit B, Calgary, AB T2E 2N3, Canada', 'https://maps.google.com/?q=324+41+Ave+NE+Unit+B+Calgary+AB+T2E+2N3'),
                            ('fas fa-phone-alt', '(403) 991-2265', PHONE_URL),
                            ('fas fa-envelope', 'info@bptowingservice.ca', 'mailto:info@bptowingservice.ca'),
                            ('fas fa-clock', 'Service availability: 24 hours a day, 7 days a week')], '#E3E7F2', '#FF6B72', 16, gap=14),
                 T(P('<strong>Need help with your vehicle?</strong> Call (403) 991-2265 and share your location and vehicle details. Our team can discuss the available towing or roadside assistance options and help you determine the next step.'), '#E3E7F2'),
                 ], w=48, gap=20),
            col([C([H('Request Towing or Roadside Help', 'div', HEAD, 24, 21, weight=800),
                    T(P('Fill in the form and our team will call you back.'), TEXT, 15), contact_form],
                   background_background='classic', background_color=WHITE, border_radius=box(24),
                   padding=box(32), padding_mobile=box(20),
                   flex_gap={'unit': 'px', 'size': 10, 'column': '10', 'row': '10'},
                   **shadow(40, 80, -30, 'rgba(0,0,0,0.6)'))], w=52),
        ], gap=56, align='center'),
    ], bg=INK, background_background='gradient', background_color=INK, background_color_b=NAVY2,
       background_gradient_angle={'unit': 'deg', 'size': 135, 'sizes': []}))

    E.append(keep['aeecfa2'])  # footer template
    return E


def strip_none(o):
    if isinstance(o, dict):
        return {k: strip_none(v) for k, v in o.items() if v is not None}
    if isinstance(o, list):
        return [strip_none(v) for v in o]
    return o


if __name__ == '__main__':
    src, out = sys.argv[1], sys.argv[2]
    d = json.load(open(src))
    old = json.loads(d['meta']['_elementor_data'])
    # reserve existing ids we keep
    def collect(n):
        for e in n:
            used.add(e['id']); collect(e.get('elements', []))
    collect(old)
    new = strip_none(build(old))
    json.dump(new, open(out, 'w'))
    print('sections', len(new), 'bytes', len(json.dumps(new)))
