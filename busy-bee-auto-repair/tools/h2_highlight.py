"""Highlight ONE key word in every H2 with the theme yellow (<span class="bb-hl">word</span>).
- Elementor heading widgets (header_size h2 – Elementor's default) and <h2> inside Text Editor widgets.
- Blog post content (<h2> in post_content).
Headings that already carry a <span> (designed two-tone headings) are left alone. The span is plain HTML inside the
heading text, so the SEO team can move it to another word (or remove it) in Elementor.
bb.css colours it: yellow text on dark backgrounds, a yellow marker box on light ones (bb.js picks per background).

Run: python3 h2_highlight.py            (applies to every live page / template / post, then regenerates CSS)"""
import json, re

# first match wins: specific topic words, then the city, then generic shop words
PRIORITY = ['Brakes', 'Brake', 'Tires', 'Tire', 'Oil', 'Engine', 'Batteries', 'Battery', 'Suspension', 'Transmission',
            'Radiator', 'Cooling', 'Overheat', 'Alignment', 'Balancing', 'Rotation', 'Diagnostics', 'Diagnostic', 'Diagnosis',
            'Electrical', 'Starter', 'Maintenance', 'Winter', 'Winters', 'Warning', 'Pricing', 'Dealership', 'Warranty',
            'Calgary', 'Mechanic', 'Signs', 'Customers', 'Questions', 'Story', 'Repair', 'Repairs', 'Services', 'Service']
SKIP_TEXT = re.compile(r'\$|^\s*free\s*$', re.I)


def pick(text):
    words = re.findall(r"[A-Za-z][A-Za-z'’]*", text)
    if len(words) < 2:
        return None
    for p in PRIORITY:
        if re.search(rf'\b{p}\b', text, re.I):
            return p
    return max(words, key=len)   # otherwise the longest word


def highlight(text):
    """Return text with one word wrapped, or None if nothing to change. Two-tone headings that used <em> for their
    grey second line are converted (the <em> is dropped, one word goes yellow); headings with links/other spans are left."""
    if not text or 'bb-hl' in text or '<span' in text or '<a' in text:
        return None
    text = re.sub(r'</?em>', '', text)
    plain = re.sub('<[^>]+>', ' ', text)
    if SKIP_TEXT.search(plain) or re.sub(r'<br\s*/?>', '', text).count('<'):
        return None
    w = pick(plain)
    if not w:
        return None
    return re.sub(rf'\b({w})\b', r'<span class="bb-hl">\1</span>', text, count=1, flags=re.I)


def highlight_html(html):
    def rep(m):
        new = highlight(m.group(2))
        return f'<h2{m.group(1)}>{new}</h2>' if new else m.group(0)
    return re.sub(r'<h2([^>]*)>(.*?)</h2>', rep, html, flags=re.S)


def apply(elements):
    """Mutates Elementor element tree; returns number of headings changed."""
    n = 0
    stack = list(elements)
    while stack:
        e = stack.pop()
        stack.extend(e.get('elements', []))
        s = e.get('settings') or {}
        if e.get('widgetType') == 'heading' and s.get('header_size', 'h2') == 'h2':
            new = highlight(s.get('title', ''))
            if new:
                s['title'] = new; n += 1
        elif e.get('widgetType') == 'text-editor' and '<h2' in (s.get('editor') or ''):
            new = highlight_html(s['editor'])
            if new != s['editor']:
                s['editor'] = new; n += 1
    return n


if __name__ == '__main__':
    import wp, el
    ids = json.load(open('ids.json'))
    total = 0
    for kind in ('pages', 'elementor_library'):
        page = 1
        while True:
            rows = wp.get(f'wp/v2/{kind}?context=edit&per_page=50&page={page}&status=publish&_fields=id,title,meta')
            if not isinstance(rows, list) or not rows:
                break
            for r in rows:
                raw = (r.get('meta') or {}).get('_elementor_data')
                if not raw:
                    continue
                data = json.loads(raw) if isinstance(raw, str) else raw
                n = apply(data)
                if n:
                    wp.post(f'wp/v2/{kind}/{r["id"]}', {'meta': {'_elementor_data': json.dumps(data)}})
                    el.regen(r['id'])
                    total += n
                    print(f'{kind}/{r["id"]} {r["title"]["raw"][:40]}: {n} H2s')
                    if r['id'] == ids.get('home'):   # keep the home builder's overwrite guard in step
                        ids['home_v2_deployed_modified'] = wp.get(f'wp/v2/pages/{r["id"]}?context=edit&_fields=modified_gmt')['modified_gmt']
            if len(rows) < 50:
                break
            page += 1
    for p in wp.get('wp/v2/posts?context=edit&per_page=50&_fields=id,title,content'):
        c = p['content']['raw']
        new = highlight_html(c)
        if new != c:
            wp.post(f'wp/v2/posts/{p["id"]}', {'content': new})
            print('post', p['id'], p['title']['raw'][:40])
    json.dump(ids, open('ids.json', 'w'), indent=1)
    print('total', total)
