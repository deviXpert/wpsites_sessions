"""Crawl every page: broken internal/external links, missing #anchors, <img> without alt. Usage: python3 audit_links.py"""
import json, re, urllib.request, urllib.parse, html as H, os
D = os.path.dirname(os.path.abspath(__file__)); U = os.environ['WP_URL'].rstrip('/')
P = json.load(open(os.path.join(D, 'pages.json')))
def get(u, head=False):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, method='HEAD' if head else 'GET', headers={'User-Agent': 'Mozilla/5.0'}), timeout=30)
        return r.status, ('' if head else r.read().decode('utf-8', 'ignore'))
    except urllib.error.HTTPError as e: return e.code, ''
    except Exception as e: return str(e)[:60], ''
pages = {s: U + '/' + ('' if s == 'home' else s + '/') for s in P}
html = {s: get(u)[1] for s, u in pages.items()}
ids = {s: set(re.findall(r'\sid="([^"]+)"', h)) for s, h in html.items()}
links, problems = {}, []
for s, h in html.items():
    for a in re.findall(r'<a\s[^>]*href="([^"]*)"', h):
        a = H.unescape(a)
        if a.startswith(('tel:', 'mailto:', 'javascript')): continue
        if a in ('', '#'): problems.append((s, 'empty/# link')); continue
        if a.startswith('#'):
            if a[1:] not in ids[s]: problems.append((s, 'missing anchor ' + a))
            continue
        base, _, frag = a.partition('#')
        if frag:
            tgt = next((k for k, v in pages.items() if v == base), None)
            if tgt and frag not in ids[tgt]: problems.append((s, 'missing anchor ' + a))
        links.setdefault(base, set()).add(s)
    for img in re.findall(r'<img\s[^>]*>', h):
        alt = re.search(r'\salt="([^"]*)"', img)
        if not alt or not alt.group(1).strip():
            problems.append((s, 'img no alt: ' + (re.search(r'src="([^"]+)"', img) or re.search(r'data-src="([^"]+)"', img) or [None, '?'])[1][-60:]))
for l, src in links.items():
    if '/wp-content/uploads/' in l or l.startswith(U + '/wp-json'): continue
    st = get(l)[0] if l.startswith(U) else get(l, head=True)[0]
    if st not in (200, 301, 302, 303, 307, 308, 405, 403):  # 403/405: sites refusing HEAD/bots
        problems.append((sorted(src)[0], f'{st} {l}'))
    elif st in (403, 405): print('  (unverifiable, bot-blocked)', st, l)
for p in sorted(set(problems)): print(*p, sep=' | ')
print('pages', len(pages), 'unique links', len(links), 'problems', len(set(problems)))
