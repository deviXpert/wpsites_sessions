"""Helpers that emit native Elementor (4.x) container/widget JSON.

Everything here maps 1:1 to controls you can see in the Elementor panel.
Icons/images are referenced by local file name and resolved to media-library
IDs/URLs at deploy time via media.json (see deploy.py).
"""
import json, os, random, string

HERE = os.path.dirname(os.path.abspath(__file__))
ICON_PATHS = json.load(open(os.path.join(HERE, 'icon_paths.json')))
try:
    MEDIA = json.load(open(os.path.join(HERE, 'media.json')))
except FileNotFoundError:
    MEDIA = {}

# ---- brand tokens -----------------------------------------------------------
NAVY, INK, NAVY2 = '#101D32', '#0B1424', '#1A2B47'
ORANGE, ORANGE_TXT, ORANGE_TINT = '#FF6B00', '#B84D00', '#FFF1E6'
BG, LINE, MUTED, ON_DARK, WHITE = '#F5F6F8', '#E2E6EC', '#5A6577', '#C5CEDB', '#FFFFFF'
MONT, INTER = 'Montserrat', 'Inter'

PHONE_HREF = 'tel:+14035550199'      # sample, replace with the real [PHONE]
SMS_HREF = 'sms:+14035550199'        # sample, replace with the real [SMS NUMBER]

SERVICE_URL = {
    'flatbed': '/services/flatbed-towing/',
    'roadside': '/services/roadside-assistance/',
    'tire': '/services/flat-tire-change/',
    'fuel': '/services/fuel-delivery/',
    'battery': '/services/battery-boost/',
    'winch': '/services/winch-out/',
    'hauling': '/services/local-hauling/',
    'moto': '/services/motorcycle-towing/',
    'exotic': '/services/exotic-car-towing/',
}

_used = set()
def uid():
    while True:
        i = ''.join(random.choice('0123456789abcdef') for _ in range(7))
        if i not in _used:
            _used.add(i)
            return i

# ---- value helpers ----------------------------------------------------------
def px(v, unit='px'):
    if isinstance(v, str):
        return {'unit': 'custom', 'size': v, 'sizes': []}
    return {'unit': unit, 'size': v, 'sizes': []}

def box(t, r=None, b=None, l=None, unit='px'):
    r = t if r is None else r
    b = t if b is None else b
    l = r if l is None else l
    return {'unit': unit, 'top': str(t), 'right': str(r), 'bottom': str(b), 'left': str(l),
            'isLinked': len({t, r, b, l}) == 1}

def gap(row, col=None):
    col = row if col is None else col
    return {'unit': 'px', 'row': str(row), 'column': str(col), 'size': col, 'isLinked': row == col}

def typo(family=None, weight=None, size=None, lh=None, ls=None, style=None, transform=None,
         prefix='typography', size_m=None, size_t=None, lh_unit='em', decoration=None):
    s = {f'{prefix}_typography': 'custom'}
    if family: s[f'{prefix}_font_family'] = family
    if weight: s[f'{prefix}_font_weight'] = str(weight)
    if size is not None: s[f'{prefix}_font_size'] = px(size)
    if size_t is not None: s[f'{prefix}_font_size_tablet'] = px(size_t)
    if size_m is not None: s[f'{prefix}_font_size_mobile'] = px(size_m)
    if lh is not None: s[f'{prefix}_line_height'] = px(lh, lh_unit) if not isinstance(lh, str) else {'unit': 'custom', 'size': lh, 'sizes': []}
    if ls is not None: s[f'{prefix}_letter_spacing'] = px(ls, 'em')
    s[f'{prefix}_font_style'] = style or 'normal'
    if transform: s[f'{prefix}_text_transform'] = transform
    if decoration: s[f'{prefix}_text_decoration'] = decoration
    return s

def shadow(h, v, blur, spread, color, key='box_shadow'):
    return {f'{key}_box_shadow_type': 'yes',
            f'{key}_box_shadow': {'horizontal': h, 'vertical': v, 'blur': blur, 'spread': spread, 'color': color}}

def border(width, color, style='solid', radius=None, prefix='border'):
    s = {f'{prefix}_border': style, f'{prefix}_width': width if isinstance(width, dict) else box(width),
         f'{prefix}_color': color}
    if radius is not None:
        s[f'{prefix}_radius' if prefix == 'border' else f'{prefix}_radius'] = radius if isinstance(radius, dict) else box(radius)
    return s

def media(name):
    m = MEDIA.get(name)
    if m:
        return {'url': m['url'], 'id': m['id'], 'source': 'library'}
    return {'url': f'https://wassitowing.ca/wp-content/uploads/wt/{name}', 'id': '', 'source': 'library'}

def icon_value(name, sw=2):
    fname = f'{name}-{str(sw).replace(".", "_")}.svg'
    write_icon(name, sw, fname)
    return {'value': media(fname), 'library': 'svg'}

def write_icon(name, sw, fname):
    path = os.path.join(HERE, 'icons', fname)
    if os.path.exists(path):
        return
    inner = ICON_PATHS[name]
    import re
    # explicit fill="none" on every shape so Elementor's svg{fill:color} rule
    # can't flood-fill stroke icons; stroke follows the icon colour control.
    inner = re.sub(r'<(path|circle|rect|line|polyline|polygon)\b', r'<\1 fill="none"', inner)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
           f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>')
    open(path, 'w').write(svg)

# ---- elements -----------------------------------------------------------------
def con(*children, dir='column', **s):
    """Inner flex container (full width content, zero default padding/gap)."""
    base = {'content_width': 'full', 'flex_direction': dir, 'padding': box(0), 'flex_gap': gap(0)}
    base.update(s)
    return {'id': uid(), 'elType': 'container', 'isInner': True, 'settings': base,
            'elements': [c for c in children if c]}

def section(*children, bg=None, pt=88, pb=88, pt_m=None, pb_m=None, dir='column', **s):
    """Top-level boxed container: 1200px incl. 24px side padding."""
    base = {'content_width': 'boxed', 'boxed_width': px(1440), 'flex_direction': dir,
            'padding': box(pt, 24, pb, 24), 'flex_gap': gap(0)}
    if pt_m is not None or pb_m is not None:
        base['padding_mobile'] = box(pt if pt_m is None else pt_m, 20, pb if pb_m is None else pb_m, 20)
    if bg:
        base.update({'background_background': 'classic', 'background_color': bg})
    base.update(s)
    base['css_classes'] = (base.get('css_classes', '') + ' e-no-lazyload').strip()
    return {'id': uid(), 'elType': 'container', 'isInner': False, 'settings': base,
            'elements': [c for c in children if c]}

def full(*children, dir='column', **s):
    """Top-level full-bleed container."""
    base = {'content_width': 'full', 'flex_direction': dir, 'padding': box(0), 'flex_gap': gap(0)}
    base.update(s)
    base['css_classes'] = (base.get('css_classes', '') + ' e-no-lazyload').strip()
    return {'id': uid(), 'elType': 'container', 'isInner': False, 'settings': base,
            'elements': [c for c in children if c]}

def widget(wtype, **s):
    return {'id': uid(), 'elType': 'widget', 'widgetType': wtype, 'settings': s, 'elements': []}

def flex_item(basis=None, grow=None, shrink=None, widget_=True, mobile_full=False):
    """Flex sizing equivalent to CSS `flex: grow shrink basis`."""
    s = {}
    if grow is not None or shrink is not None:
        s['_flex_size'] = 'custom'
        s['_flex_grow'] = grow if grow is not None else 0
        s['_flex_shrink'] = shrink if shrink is not None else 1
    if basis is not None:
        if widget_:
            s['_element_width'] = 'initial'
            s['_element_custom_width'] = px(basis)
            if mobile_full:
                s['_element_width_mobile'] = 'inherit'
        else:
            s['width'] = px(basis)
    return s

def heading(text, tag='h2', color=NAVY, link=None, **s):
    d = {'title': text, 'header_size': tag, 'title_color': color}
    if link:
        d['link'] = {'url': link, 'is_external': '', 'nofollow': ''}
    d.update(s)
    return widget('heading', **d)

def text(html, color=MUTED, **s):
    d = {'editor': html, 'text_color': color, 'paragraph_spacing': px(0)}
    d.update(s)
    return widget('text-editor', **d)

def icon(name, color, size, sw=2, **s):
    d = {'selected_icon': icon_value(name, sw), 'view': 'default', 'primary_color': color,
         'size': px(size), '_element_width': 'auto', 'align': 'start'}
    d.update(s)
    return widget('icon', **d)

def button(label, url, *, bg=None, color=NAVY, font=MONT, weight=800, size=15, height=48, padx=20,
           radius=14, icon_name=None, icon_sw=2.4, icon_px=None, icon_gap=10, icon_end=False,
           border_w=None, border_c=None, attrs=None, classes='', full_width=False, **s):
    lh = round(size * 1.2)
    content_h = max(lh, icon_px or 0)
    bw = border_w or 0
    pady = round((height - content_h) / 2, 2)   # design min-height is content-box: border adds on top
    d = {'text': label,
         # Elementor splits link custom attributes on commas ("key|value, key|value")
         'link': {'url': url, 'is_external': '', 'nofollow': '', 'custom_attributes': (attrs or '').replace('\n', ', ')},
         'button_text_color': color, 'hover_color': color,
         'border_radius': box(radius), 'text_padding': box(pady, padx, pady, padx)}
    d.update(typo(font, weight, size, lh, lh_unit='px'))
    if bg:
        d.update({'background_background': 'classic', 'background_color': bg,
                  'button_background_hover_background': 'classic', 'button_background_hover_color': bg})
    else:
        d.update({'background_background': 'classic', 'background_color': 'rgba(0,0,0,0)',
                  'button_background_hover_background': 'classic', 'button_background_hover_color': 'rgba(255,255,255,0.06)'})
    if bw:
        d.update({'border_border': 'solid', 'border_width': box(bw), 'border_color': border_c,
                  'button_hover_border_color': border_c})
    if icon_name:
        d['selected_icon'] = icon_value(icon_name, icon_sw)
        d['icon_align'] = 'row-reverse' if icon_end else 'row'
        d['icon_indent'] = px(icon_gap)
        if icon_px and icon_px != size:
            classes = (classes + f' wt-i{icon_px}').strip()
    if classes:
        d['_css_classes'] = classes
    if full_width:
        d['align'] = 'justify'
    d.update(s)
    return widget('button', **d)

def image(name, width=None, link=None, alt='', **s):
    d = {'image': media(name), 'image_size': 'full'}
    if width:
        d['width'] = width if isinstance(width, dict) else px(width)
    if link:
        d['link_to'] = 'custom'
        d['link'] = {'url': link, 'is_external': '', 'nofollow': ''}
    d.update(s)
    return widget('image', **d)

def html(code, **s):
    return widget('html', html=code, **s)

def eyebrow(label, color=ORANGE_TXT, ls=0.14, tag='span'):
    return heading(label, tag, color, **typo(MONT, 800, 13, 'normal', ls, transform='uppercase'))

def h2(label, color=NAVY, tag='h2', size='clamp(1.9rem, 3.4vw, 2.8rem)', lh=1.08, ls=-0.01, **s):
    return heading(label, tag, color, **typo(MONT, 900, size, lh, ls, style='italic'), **s)

def body(label, color=MUTED, size=18, lh=1.7, tag='p', **s):
    return heading(label, tag, color, **typo(INTER, 400, size, lh), **s)

def save(path, content, title, ttype='page', page_settings=None):
    data = {'version': '0.4', 'title': title, 'type': ttype, 'content': apply_samples(content),
            'page_settings': page_settings or {}}
    json.dump(data, open(os.path.join(HERE, path), 'w'), indent=1)


# ---- sample content for unconfirmed facts ------------------------------------
# The client hasn't confirmed these yet. Edit here and redeploy to swap in real values.
SAMPLES = {
    '[PHONE]': '(403) 555-0199',
    '[SMS NUMBER]': '(403) 555-0199',
    '[EMAIL]': 'info@wassitowing.ca',
    '[24/7, confirm]': '9am–11pm daily',
    '[24/7 — confirm]': '9am–11pm daily',
    '[X] min away': '12 min away',
    '[X] min': '25–35 min',
    '[X–Y] min': '20–40 min',
    '[PLATE]': 'CKX 4821',
    '[Founder name]': 'A. Wassi',
    '+10000000000': '+14035550199',
    'mailto:[EMAIL]': 'mailto:info@wassitowing.ca',
}
QUOTE_PRICES = {
    "Won't start": '$79–$99', 'Flat tire': '$89–$119', 'Out of gas': '$69–$89', 'Locked out': '$79–$99',
    'Stuck in snow/ditch': '$129–$199', 'Accident': '$149–$249', 'Needs a tow': '$119–$179',
}

def apply_samples(obj):
    s = json.dumps(obj, ensure_ascii=False)
    for k, v in QUOTE_PRICES.items():
        s = s.replace(f'\\"{k}\\":\\"[PRICE RANGE]\\"', f'\\"{k}\\":\\"{v}\\"')
    s = s.replace('mailto:[EMAIL]', 'mailto:info@wassitowing.ca')
    for k in sorted(SAMPLES, key=len, reverse=True):
        s = s.replace(k, SAMPLES[k])
    return json.loads(s)

LEAD_EMAIL = 'info@wassitowing.ca'

def lead_form(source, service='Not chosen yet'):
    """Native Elementor Pro Form: emails each lead to LEAD_EMAIL and stores it in Elementor > Submissions.
    global.js moves it into the quote card's result step and fills the hidden quote fields on submit."""
    def f(cid, ftype, label, **kw):
        return {'_id': uid(), 'custom_id': cid, 'field_type': ftype, 'field_label': label, 'width': '100', **kw}
    fields = [
        f('intro', 'html', 'Intro', field_html='<p class="wt-lead-h">Prefer a call back?</p>'
          '<p class="wt-lead-p">Leave your name and number. A dispatcher calls you within minutes with this quote.</p>'),
        f('name', 'text', 'Your name', placeholder='First name is fine', required='true'),
        f('phone', 'tel', 'Phone number', placeholder='(403) 555-0123', required='true'),
        f('service', 'hidden', 'Service', field_value=service),
        f('details', 'hidden', 'Quote details'),
        f('estimate', 'hidden', 'Estimate shown'),
        f('maplink', 'hidden', 'Shared location'),
        f('source', 'hidden', 'Form', field_value=source),
        f('website', 'honeypot', 'Website'),
    ]
    return widget('form',
        form_name=f'Quote lead: {source}', form_fields=fields, input_size='sm', show_labels='true',
        mark_required='', button_text='Call me back', button_size='md', button_width='100',
        form_validation='custom',
        submit_actions=['save-to-database', 'email'],
        email_to=LEAD_EMAIL,
        email_subject='New quote request: [field id="service"] from [field id="name"]',
        email_content='[all-fields]', email_content_type='html',
        email_from='website@wassitowing.ca', email_from_name='Wassi Towing website',
        custom_messages='yes',
        success_message='Got it. A dispatcher will call you within a few minutes. Urgent? Call (403) 555-0199.',
        error_message='Please check the highlighted fields and try again.',
        server_message='Sorry, that did not send. Please call (403) 555-0199.',
        invalid_message='Please check the highlighted fields.',
        required_field_message='Please fill in this field.',
        column_gap=px(8), row_gap=px(10), label_spacing=px(4),
        label_color=NAVY, **typo(INTER, 600, 13, 1.3, prefix='label_typography'),
        html_color=MUTED, **typo(INTER, 400, 14, 1.45, prefix='html_typography'),
        field_text_color=NAVY, field_background_color=WHITE, field_border_color='#8792A2',
        field_border_width=box(1), field_border_radius=box(12),
        **typo(INTER, 400, 15, 1.4, prefix='field_typography'),
        button_background_color=ORANGE, button_text_color=NAVY,
        button_background_hover_color=NAVY, button_hover_color=WHITE,
        __globals__={'button_background_color': '', 'button_text_color': '', 'button_background_hover_color': '', 'button_hover_color': ''},
        button_border_radius=box(14), button_text_padding=box(15, 20),
        **typo(MONT, 800, 15, 1.2, prefix='button_typography'),
        success_message_color='#1E6B3A', error_message_color='#B3261E', inline_message_color='#B3261E',
        **typo(INTER, 600, 14, 1.45, prefix='message_typography'),
        _css_classes='wt-lead')
