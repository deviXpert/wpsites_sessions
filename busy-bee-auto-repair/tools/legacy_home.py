"""Previous homepage design (pre-Dec-2026 doc) on a private, noindex page for reference.
Uses the original illustrative images (_original_* in media.json) because the old hero hotspots were positioned on them."""
import json, el, wp, build_home as old

ORIG = [k[len('_original_'):] for k in el.MEDIA if k.startswith('_original_')]


def build():
    saved = {k: el.MEDIA[k] for k in ORIG}
    try:
        for k in ORIG:
            el.MEDIA[k] = el.MEDIA['_original_' + k]
        return old.build()
    finally:
        el.MEDIA.update(saved)


if __name__ == '__main__':
    ids = json.load(open('ids.json'))
    pid = ids.get('page_home_legacy')
    if not pid:
        p = wp.req('POST', 'wp/v2/pages', {'title': 'Home – previous design', 'slug': 'home-previous-design', 'status': 'publish',
                                           'template': 'elementor_header_footer'})
        pid = ids['page_home_legacy'] = p['id']
        json.dump(ids, open('ids.json', 'w'), indent=1)
    el.save('pages', pid, build(), page_settings=old.PAGE_SETTINGS, extra={'template': 'elementor_header_footer'})
    el.regen(pid)
    wp.mcp('yoast-seo/update-post-seo-data', {'post_id': pid, 'noindex': True, 'seo_title': 'Home – previous design (private)'})
    print('legacy home', pid, wp.get(f'wp/v2/pages/{pid}?_fields=link')['link'])
