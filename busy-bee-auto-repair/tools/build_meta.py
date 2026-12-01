"""SEO titles + meta descriptions live in Yoast only (one source → never two <meta name="description"> tags).
Written through Yoast's own ability (MCP yoast-seo/update-post-seo-data).  Pages whose title/description were already typed into
Yoast (home + the 11 service pages, set by the client) are left alone unless listed in FORCE.  The old per-page
"Busy Bee – Meta: …" Elementor Custom Code snippets are kept as drafts only, so nothing outputs a second description.
Usage: python3 build_meta.py          (dry run: python3 build_meta.py --dry)"""
import json, sys
import wp
from build_pages import PAGES as INNER

ids = json.load(open('ids.json'))
DRY = '--dry' in sys.argv

# post id → (SEO title ≤ 60 chars, meta description 70–160 chars).  None keeps what Yoast has.
SEO = {
    ids['services']: ('Car Repair Services in Calgary | Busy Bee Auto Repair',
                      'Complete car repair and maintenance in NE Calgary: engine, brakes, tires, alignment, oil changes, batteries, and '
                      'diagnostics. All makes and models.'),
    ids['page_about']: ('About Us | Family-Owned Auto Repair Shop in NE Calgary', INNER['about'][4]),
    ids['page_contact']: ('Contact Busy Bee Auto Repair | 324 41 Ave NE, Calgary', INNER['contact'][4]),
    ids['page_blog']: ('Car Care Tips & Auto Repair Advice | Busy Bee Calgary',
                       'Car care tips from Busy Bee Auto Repair in NE Calgary: warning lights, winter tires, oil changes, brakes and the '
                       'maintenance that keeps your car running.'),
}
POST_TITLES = {  # blog posts: Yoast SEO title (the post title stays the H1)
    'how-often-oil-change-calgary': 'How Often Should You Change Your Oil in Calgary?',
    'winter-tires-calgary-when-to-switch': 'When to Switch to Winter Tires in Calgary | Busy Bee',
    'check-engine-light-calgary': 'Check Engine Light On? What It Means & What to Do',
}
FORCE = {ids['home']: {'meta_description': 'Looking for auto repair in Calgary? We offer car diagnostics, brake repair, oil changes, tire '
                                           'services and maintenance for all models.'}}  # client's text, "We offers" typo fixed

import re
for p in wp.get('wp/v2/posts?per_page=100&_fields=id,slug,excerpt'):
    if p['slug'] in POST_TITLES:
        SEO[p['id']] = (POST_TITLES[p['slug']], re.sub('<[^>]+>', '', p['excerpt']['rendered']).strip()[:158])

for pid, (title, desc) in SEO.items():
    assert len(title) <= 60, (title, len(title))
    assert 70 <= len(desc) <= 160, (desc, len(desc))
    cur = wp.mcp('yoast-seo/get-post-seo-data', {'post_id': pid})['data'][0]
    upd = {k: v for k, v in (('seo_title', title), ('meta_description', desc)) if (cur.get(k) or '') != v}
    print(f"{pid} {cur['permalink'].replace('https://busybeeautorepair.ca', ''):40} {'no change' if not upd else 'set ' + ','.join(upd)}")
    if upd and not DRY:
        r = wp.mcp('yoast-seo/update-post-seo-data', {'post_id': pid, **upd})
        assert r.get('success'), r
for pid, upd in FORCE.items():
    print(pid, 'force', ','.join(upd))
    if not DRY:
        assert wp.mcp('yoast-seo/update-post-seo-data', {'post_id': pid, **upd}).get('success')

# retire the old Elementor meta snippets (kept as drafts for reference)
for key, sid in ids.get('meta_snippets', {}).items():
    if not DRY:
        wp.post(f'wp/v2/elementor_snippet/{sid}', {'status': 'draft'})
print('meta snippets drafted:', len(ids.get('meta_snippets', {})))

# ---- Archives: Yoast outputs no share image for the posts page / category archives and can't hold a category description
# over the API → two small commented Elementor Custom Code snippets (Yoast prints neither tag there, so nothing doubles).
import html as _h
_media = json.load(open('media.json'))['busy-bee-auto-repair-calgary-workshop-hero']
_img = _media['url'].replace('papayawhip-ostrich-717285.hostingersite.com', 'busybeeautorepair.ca')
ARCHIVE_SNIPPETS = {
    'snippet_og_archive': ('Busy Bee – Share image: blog & archives', ('include', 'archive', ''),
        f'<!-- Busy Bee – social share image for /blog/ and archive pages (Yoast has none there) -->\n'
        f'<meta property="og:image" content="{_img}">\n<meta property="og:image:width" content="{_media["w"]}">\n'
        f'<meta property="og:image:height" content="{_media["h"]}">\n<meta property="og:image:type" content="image/webp">\n'
        f'<meta name="twitter:image" content="{_img}">'),
    'snippet_meta_category': ('Busy Bee – Meta: category archives', ('include', 'archive', 'category'),
        '<!-- Busy Bee – description for category archives (Yoast term descriptions are not writable over the API) -->\n'
        + '\n'.join(f'<meta {a}="{k}" content="{_h.escape(v, quote=True)}">' for a, k, v in (
            ('name', 'description', 'All car care articles from Busy Bee Auto Repair in NE Calgary: warning lights, winter tires, '
                                    'oil changes, brakes and routine maintenance.'),
            ('property', 'og:description', 'All car care articles from Busy Bee Auto Repair in NE Calgary: warning lights, winter '
                                           'tires, oil changes, brakes and routine maintenance.')))),
}
for key, (title, (t, n, sub), code) in ARCHIVE_SNIPPETS.items():
    if DRY:
        print('would set', title); continue
    body = {'title': title, 'status': 'publish',
            'meta': {'_elementor_location': 'elementor_head', '_elementor_priority': 5, '_elementor_code': code}}
    d = wp.post(f'wp/v2/elementor_snippet/{ids[key]}', body) if key in ids else wp.post('wp/v2/elementor_snippet', body)
    ids[key] = d['id']
    wp.req('PUT', f'elementor/v1/site-editor/templates-conditions/{d["id"]}',
           {'conditions': [{'type': t, 'name': n, 'sub_name': sub, 'sub_id': ''}]})
    print(title, d['id'])
json.dump(ids, open('ids.json', 'w'), indent=1)
