"""Custom 404 page: Elementor Theme Builder 'error-404' template. Usage: python3 p404.py"""
import json
from lib import *
from wp import req, ability
from p_home import svc_cards
from p_services import phone_link

def build():
    seed('404')
    hero = page_hero([('Page not found', '')], f'Page Not {hl("Found")}',
        "The page you're looking for has moved or no longer exists. <strong>If you need a tow right now, call us — we're dispatching 24/7.</strong>",
        [('Error', '404 — page not found'), ('Hours', 'Open 24/7'), ('Area', 'Calgary &amp; surrounding areas'), ('Phone', phone_link())], 'night_sedan')
    links = BTNS(BTN('Back to home', PAGES['home'], 'j-btn-line'), BTN('All services', PAGES['services'], 'j-btn-line'), BTN('Service areas', PAGES['areas'], 'j-btn-line'), BTN('Contact us', PAGES['contact'], 'j-btn-line'))
    grid = sec([head('Popular pages', f'Find What You {hl("Need")}', 'Pick a service below or head back to the home page.', True), links, C(svc_cards(), 'j-svc-grid')], 'j-paper')
    return wrap([hero, grid, cta()])

if __name__ == '__main__':
    c = json.load(open('created.json'))
    if not c.get('tpl404'):  # created once via REST: type error-404, conditions include/singular/not_found404
        raise SystemExit('create the 404 template first')
    if False:
        r = ability('elementor/manage-site-parts', {'operations': [{'action': 'create', 'type': 'error-404', 'title': 'Jim 404', 'conditions': ['include/singular/not_found404']}]})
        print(r); c['tpl404'] = r['results'][0]['id']; json.dump(c, open('created.json', 'w'), indent=1)
    r = req(f"wp/v2/elementor_library/{c['tpl404']}", 'POST', {'status': 'publish', 'meta': {'_elementor_data': json.dumps(build()), '_elementor_edit_mode': 'builder', '_elementor_page_settings': {'hide_title': 'yes'}}})
    print('404', c['tpl404'], r.get('status'), r.get('_err') or '')
    req('elementor/v1/cache', 'DELETE')
