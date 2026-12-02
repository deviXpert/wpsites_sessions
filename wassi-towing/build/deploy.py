"""Deploy the Wassi build to WordPress over the REST API (application password).

  python3 deploy.py check            # auth + discovery only
  python3 deploy.py media            # upload icons/logos -> media.json
  python3 deploy.py all              # kit, templates, menu, home page

Needs WP_URL, WP_USER, WP_APP_PASSWORD in the environment.
"""
import base64, json, os, sys, time, urllib.error, urllib.request, mimetypes, importlib

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.environ['WP_URL'].rstrip('/')
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['WP_USER']}:{os.environ['WP_APP_PASSWORD']}".encode()).decode()
# Cookie-session auth (used when the host strips the Authorization header):
#   WP_COOKIE_JAR = curl/Netscape cookie jar from a wp-login.php session, WP_NONCE = REST nonce
import http.cookiejar
JAR = None
if os.environ.get('WP_COOKIE_JAR'):
    JAR = http.cookiejar.MozillaCookieJar(os.environ['WP_COOKIE_JAR'])
    JAR.load(ignore_discard=True, ignore_expires=True)
OPENER = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(JAR)) if JAR is not None else urllib.request.build_opener()
HANDOFF = os.path.join(HERE, '..', 'handoff', 'Wassi_Towing_Website_Handoff')
STATE_F = os.path.join(HERE, 'state.json')
STATE = json.load(open(STATE_F)) if os.path.exists(STATE_F) else {}

def save_state():
    json.dump(STATE, open(STATE_F, 'w'), indent=1)

def req(method, path, data=None, raw=None, headers=None, tries=5):
    url = path if path.startswith('http') else f'{BASE}/wp-json/{path.lstrip("/")}'
    h = {'Accept': 'application/json'}
    if JAR is not None:
        h['X-WP-Nonce'] = os.environ['WP_NONCE']
    else:
        h['Authorization'] = AUTH
    body = None
    if raw is not None:
        body = raw
    elif data is not None:
        body = json.dumps(data).encode()
        h['Content-Type'] = 'application/json'
    h.update(headers or {})
    for i in range(tries):
        time.sleep(1.5)
        r = urllib.request.Request(url, data=body, method=method, headers=h)
        try:
            with OPENER.open(r, timeout=120) as resp:
                txt = resp.read().decode()
        except (ConnectionError, TimeoutError) as e:
            print('  (connection reset, retrying)', flush=True); time.sleep(20 + 20 * i); continue
        except urllib.error.URLError as e:
            if not isinstance(e, urllib.error.HTTPError):
                print('  (connection reset, retrying)', flush=True); time.sleep(20 + 20 * i); continue
            txt = e.read().decode()
            if 'Imunify360' in txt:
                print('  (bot-protection pause)', flush=True); time.sleep(30 + 30 * i); continue
            if txt.lstrip().startswith('{') or txt.lstrip().startswith('['):
                raise RuntimeError(f'{method} {path} -> {e.code}: {txt[:600]}')
        try:
            return json.loads(txt)
        except ValueError:
            pass
        time.sleep(6 + 4 * i)   # host bot-check page; wait and retry
    raise RuntimeError(f'{method} {path}: non-JSON response after retries')

# ---------------------------------------------------------------- discovery
def check():
    me = req('GET', 'wp/v2/users/me?context=edit')
    print('user:', me['id'], me['name'], me.get('roles'), 'unfiltered_html' in str(me.get('capabilities', {})))
    libs = req('GET', 'wp/v2/elementor_library?per_page=100&context=edit&status=any')
    for t in libs:
        print('lib', t['id'], t['title']['raw'], t['meta'].get('_elementor_template_type'), t['status'])
    print('kit:', find_kit())
    return me

def find_kit():
    libs = req('GET', 'wp/v2/elementor_library?per_page=100&context=edit&status=any')
    kits = [t['id'] for t in libs if t['meta'].get('_elementor_template_type') == 'kit']
    return kits[0] if kits else None

# ---------------------------------------------------------------- media
def upload(path, name=None):
    name = name or os.path.basename(path)
    mt = mimetypes.guess_type(name)[0] or 'application/octet-stream'
    if name.endswith('.svg'):
        mt = 'image/svg+xml'
    data = open(path, 'rb').read()
    return req('POST', 'wp/v2/media', raw=data,
               headers={'Content-Type': mt, 'Content-Disposition': f'attachment; filename="{name}"'})

def media():
    mfile = os.path.join(HERE, 'media.json')
    M = json.load(open(mfile)) if os.path.exists(mfile) else {}
    files = [os.path.join(HERE, 'icons', f) for f in sorted(os.listdir(os.path.join(HERE, 'icons')))]
    files += [os.path.join(HERE, f) for f in ('hero-road.svg', 'symbol-navy.svg')]
    files += [os.path.join(HANDOFF, 'brand', 'logo', 'WassiTowing_horizontal_reversed.svg')]
    for f in files:
        n = os.path.basename(f)
        if n in M:
            continue
        r = upload(f, 'wt-' + n if not n.startswith('Wassi') else n)
        M[n] = {'id': r['id'], 'url': r['source_url']}
        print('uploaded', n, r['id'])
        json.dump(M, open(mfile, 'w'), indent=1)
    return M

def upload_svgs(paths):
    """Upload SVGs through Elementor's one-time media upload (core WP REST blocks SVG)."""
    mfile = os.path.join(HERE, 'media.json')
    M = json.load(open(mfile)) if os.path.exists(mfile) else {}
    todo = [p for p in paths if os.path.basename(p) not in M]
    if not todo:
        return M
    ups = []
    for i in range(0, len(todo), 10):
        tok = req('POST', 'wp-abilities/v1/abilities/elementor/request-media-upload/run',
                  {'input': {'consent': True, 'count': len(todo[i:i + 10])}})
        ups += tok['uploads']
    for p, up in zip(todo, ups):
        n = os.path.basename(p)
        r = req('POST', up['upload_url'], raw=open(p, 'rb').read(),
                headers={'Content-Type': 'image/svg+xml', up['token_header']: up['upload_token'],
                         'X-Elementor-Mcp-Upload-Filename': 'wt-' + n if not n.startswith('Wassi') else n,
                         'X-Elementor-Mcp-Upload-Alt': ''})
        aid = r.get('attachment_id') or r.get('id')
        M[n] = {'id': aid, 'url': r.get('url') or r.get('source_url')}
        print('uploaded', n, aid)
        json.dump(M, open(mfile, 'w'), indent=1)
    return M

# ---------------------------------------------------------------- kit / global settings
def kit():
    kid = find_kit()
    k = req('GET', f'wp/v2/elementor_library/{kid}?context=edit')
    ps = k['meta'].get('_elementor_page_settings') or {}
    if isinstance(ps, str):
        ps = json.loads(ps or '{}')
    col = lambda _id, title, c: {'_id': _id, 'title': title, 'color': c}
    ps['system_colors'] = [col('primary', 'Navy', '#101D32'), col('secondary', 'Orange', '#FF6B00'),
                           col('text', 'Muted', '#5A6577'), col('accent', 'Orange-Text', '#B84D00')]
    ps['custom_colors'] = [col('wtink', 'Ink', '#0B1424'), col('wtnavy2', 'Navy-2', '#1A2B47'),
                           col('wttint', 'Orange-Tint', '#FFF1E6'), col('wtbg', 'BG', '#F5F6F8'),
                           col('wtline', 'Line', '#E2E6EC'), col('wtondark', 'On-Dark', '#C5CEDB'),
                           col('wtwhite', 'White', '#FFFFFF')]
    T = lambda _id, title, fam, w, style=None, size=None: dict(
        {'_id': _id, 'title': title, 'typography_typography': 'custom', 'typography_font_family': fam,
         'typography_font_weight': str(w)},
        **({'typography_font_style': style} if style else {}),
        **({'typography_font_size': {'unit': 'px', 'size': size, 'sizes': []}} if size else {}))
    ps['system_typography'] = [T('primary', 'Display', 'Montserrat', 900, 'italic'),
                               T('secondary', 'Secondary', 'Montserrat', 800),
                               T('text', 'Body', 'Inter', 400, size=16),
                               T('accent', 'Accent', 'Inter', 600)]
    ps.update({
        'container_width': {'unit': 'px', 'size': 1440, 'sizes': []},
        'container_padding': {'unit': 'px', 'top': '0', 'right': '0', 'bottom': '0', 'left': '0', 'isLinked': True},
        'space_between_widgets': {'unit': 'px', 'row': '0', 'column': '0', 'size': 0, 'isLinked': True},
        'body_color': '#5A6577', 'body_typography_typography': 'custom', 'body_typography_font_family': 'Inter',
        'body_typography_font_size': {'unit': 'px', 'size': 16, 'sizes': []},
        'link_normal_color': '#101D32', 'link_hover_color': '#B84D00',
        'custom_css': open(os.path.join(HERE, 'global.css')).read(),
        'site_name': 'Wassi Towing Ltd.', 'site_description': 'Towing & Roadside Assistance in Calgary',
    })
    req('POST', f'wp/v2/elementor_library/{kid}', {'meta': {'_elementor_page_settings': ps}})
    print('kit updated', kid)

# ---------------------------------------------------------------- templates & pages
def upsert_template(key, title, ttype, content, conditions=None):
    meta = {'_elementor_edit_mode': 'builder', '_elementor_template_type': ttype,
            '_elementor_data': json.dumps(content)}
    if conditions is not None:
        meta['_elementor_conditions'] = conditions
    body = {'title': title, 'status': 'publish', 'meta': meta}
    if STATE.get(key):
        r = req('POST', f'wp/v2/elementor_library/{STATE[key]}', body)
    else:
        r = req('POST', 'wp/v2/elementor_library', body)
        STATE[key] = r['id']
        save_state()
    print(title, '->', r['id'])
    return r['id']

def ensure_menu():
    menus = req('GET', 'wp/v2/menus?context=edit')
    m = next((x for x in menus if x['slug'] == 'primary'), None)
    if not m:
        m = req('POST', 'wp/v2/menus', {'name': 'Primary', 'slug': 'primary'})
        for i, (t, u) in enumerate([('Home', '/'), ('Services', '/services/'), ('About', '/about/'), ('FAQs', '/faqs/')]):
            req('POST', 'wp/v2/menu-items', {'title': t, 'url': BASE + u, 'menus': m['id'], 'menu_order': i + 1,
                                             'type': 'custom', 'status': 'publish'})
    print('menu', m['id'])

def load_build():
    sys.path.insert(0, HERE)
    import lib, build
    importlib.reload(lib); importlib.reload(build)
    return build

def deploy_all():
    b = load_build()
    kit()
    ensure_menu()
    S = b.apply_samples
    cb = upsert_template('callband', 'Wassi Call Band', 'container', S(b.callband()))
    upsert_template('header', 'Wassi Header', 'header', S(b.header()), ['include/general'])
    upsert_template('footer', 'Wassi Footer', 'footer', S(b.footer()), ['include/general'])
    home = S(json.loads(json.dumps(b.home()).replace('{{CALLBAND_ID}}', str(cb))))
    hid = STATE.get('home') or 19
    req('POST', f'wp/v2/pages/{hid}', {
        'title': 'Home', 'status': 'publish', 'template': 'elementor_header_footer',
        'meta': {'_elementor_edit_mode': 'builder', '_elementor_template_type': 'wp-page',
                 '_elementor_data': json.dumps(home),
                 '_elementor_page_settings': {'hide_title': 'yes', 'template': 'elementor_header_footer'}}})
    STATE['home'] = hid; save_state()
    req('POST', 'wp/v2/settings', {'show_on_front': 'page', 'page_on_front': hid,
                                   'title': 'Wassi Towing Ltd.',
                                   'description': 'Towing & Roadside Assistance in Calgary'})
    print('home page', hid)
    clear_cache()

def purge_litespeed():
    """LiteSpeed Cache 'Purge All' (the toolbox button's own link and nonce)."""
    import re
    for i in range(5):
        try:
            with OPENER.open(urllib.request.Request(f'{BASE}/wp-admin/admin.php?page=litespeed-toolbox'), timeout=90) as r: t = r.read().decode()
            m = re.search(r'(https?://[^"\'\s<>]*LSCWP_CTRL=purge[^"\'\s<>]*litespeed_type=purge_all)(?![_a-z])', t)
            if m:
                with OPENER.open(urllib.request.Request(m.group(1).replace('&#038;', '&').replace('&amp;', '&')), timeout=90) as r2: r2.read()
                print('litespeed cache purged'); return True
        except Exception:
            pass
        time.sleep(15)
    print('litespeed purge link not found'); return False

def clear_cache():
    for i in range(5):
        time.sleep(2)
        r = urllib.request.Request(f'{BASE}/wp-json/elementor/v1/cache', method='DELETE',
                                   headers={'X-WP-Nonce': os.environ.get('WP_NONCE', ''), 'Authorization': AUTH} if JAR is None
                                   else {'X-WP-Nonce': os.environ['WP_NONCE']})
        try:
            with OPENER.open(r, timeout=60) as resp:
                body = resp.read().decode()
                if 'One moment' not in body:
                    print('elementor cache cleared'); purge_litespeed(); return
        except urllib.error.HTTPError as e:
            if 'Imunify' not in e.read().decode():
                raise
        except (urllib.error.URLError, ConnectionError, TimeoutError):
            pass
        time.sleep(15)

def upsert_page(key, slug, title, content, parent=0, page_id=None):
    b = load_build()
    data = b.apply_samples(content)
    data = json.loads(json.dumps(data).replace('{{CALLBAND_ID}}', str(STATE['callband'])))
    body = {'title': title, 'slug': slug, 'status': 'publish', 'parent': parent, 'template': 'elementor_header_footer',
            'meta': {'_elementor_edit_mode': 'builder', '_elementor_template_type': 'wp-page',
                     '_elementor_data': json.dumps(data),
                     '_elementor_page_settings': {'hide_title': 'yes', 'template': 'elementor_header_footer'},
                     # Astra: full-width, no sidebar, no title/featured image (matches Home)
                     'site-sidebar-layout': 'no-sidebar', 'ast-site-content-layout': 'full-width-container',
                     'site-post-title': 'disabled', 'ast-featured-img': 'disabled'}}
    pid = page_id or STATE.get('page_' + key)
    if not pid:
        found = req('GET', f'wp/v2/pages?slug={slug}&status=publish,draft&context=edit' + (f'&parent={parent}' if parent else ''))
        pid = found[0]['id'] if found else None
    r = req('POST', f'wp/v2/pages/{pid}' if pid else 'wp/v2/pages', body)
    STATE['page_' + key] = r['id']; save_state()
    print(f"{title:45s} -> {r['id']}  {r['link']}")
    return r['id']

def deploy_pages(only=None):
    load_build()
    import pages, importlib
    importlib.reload(pages)
    want = lambda k: (only is None) or (k in only)
    if want('services') or not STATE.get('page_services'):
        upsert_page('services', 'services', 'Services', pages.services_hub())
    parent = STATE['page_services']
    for k in pages.ORDER:
        if want(k):
            s_ = pages.SERVICES[k]
            upsert_page(k, s_['slug'], _strip(s_['name']), pages.service_page(k), parent=parent)
    if want('about'):
        upsert_page('about', 'about', 'About', pages.about(), page_id=STATE.get('page_about') or 22)
    if want('faqs'):
        upsert_page('faqs', 'faqs', 'FAQs', pages.faqs())
    clear_cache()

def _strip(s):
    import html
    return html.unescape(s)

def apply_seo():
    """Write title tag, meta description and focus keyword to Rank Math for every page."""
    meta = json.load(open(os.path.join(HERE, 'seo_meta.json')))
    for k, m in meta.items():
        pid = STATE.get('home') if k == 'home' else STATE.get('page_' + k)
        r = req('POST', 'rankmath/v1/updateMeta', {'objectType': 'post', 'objectID': pid, 'meta': {
            'rank_math_title': m['title'], 'rank_math_description': m['description'],
            'rank_math_focus_keyword': m['focus_keyword']}})
        print(k, pid, 'ok' if r else r)

def apply_yoast(only=None):
    """Save Yoast title / meta description / focus keyphrase the way the block editor does
    (meta-box-loader post of the metabox form). Content and Elementor data are untouched."""
    import re, urllib.parse
    meta = json.load(open(os.path.join(HERE, 'seo_meta.json')))
    def get(url):
        for i in range(8):
            try:
                with OPENER.open(urllib.request.Request(url), timeout=120) as r: t = r.read().decode()
                if 'One moment' not in t and 'being verified' not in t and 'metabox-base-form' in t: return t
            except Exception as e: pass
            time.sleep(15 + 5 * i)
        raise RuntimeError('could not load ' + url)
    for k, m in meta.items():
        if only and k not in only: continue
        pid = STATE.get('home') if k == 'home' else STATE.get('page_' + k)
        h = get(f'{BASE}/wp-admin/post.php?post={pid}&action=edit')
        form = re.search(r'<form[^>]*metabox-base-form[^>]*>(.*?)</form>', h, re.S).group(1)
        fields = {}
        for inp in re.findall(r'<input[^>]*>', form):
            n = re.search(r'name=["\']([^"\']+)', inp); v = re.search(r'value=["\']([^"\']*)', inp)
            if n: fields[n.group(1)] = (v.group(1) if v else '').replace('&#038;', '&')
        for inp in re.findall(r'<input[^>]*name="(?:yoast_wpseo_[^"]+|yoast_free_metabox_nonce)"[^>]*>', h):
            n = re.search(r'name="([^"]+)"', inp).group(1); v = re.search(r'value="([^"]*)"', inp)
            fields[n] = v.group(1) if v else ''
        fields.update({'yoast_wpseo_title': m['title'], 'yoast_wpseo_metadesc': m['description'],
                       'yoast_wpseo_focuskw': m['focus_keyword'].split(',')[0]})
        if m.get('noindex'):
            fields['yoast_wpseo_meta-robots-noindex'] = '1'
        mbl = re.search(r'meta-box-loader-nonce[\\"\s:=]+([a-f0-9]{10})', h).group(1)
        url = f'{BASE}/wp-admin/post.php?post={pid}&action=edit&meta-box-loader=1&meta-box-loader-nonce={mbl}&_locale=user'
        body = urllib.parse.urlencode(fields).encode()
        for i in range(6):
            try:
                with OPENER.open(urllib.request.Request(url, data=body, method='POST',
                        headers={'Content-Type': 'application/x-www-form-urlencoded'}), timeout=120) as r:
                    code = r.status; break
            except urllib.error.HTTPError as e:
                code = e.code
                if e.code < 500: break
            except Exception: code = None
            time.sleep(15)
        print(f'{k:9s} page {pid}: HTTP {code}  title={m["title"][:50]!r}')
        time.sleep(3)

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    {'check': check, 'media': media, 'kit': kit, 'all': deploy_all, 'pages': deploy_pages, 'seo': apply_seo, 'yoast': apply_yoast}[cmd]()
