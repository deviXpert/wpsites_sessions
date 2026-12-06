"""Custom 404 page (Elementor Pro theme template, type error-404) in the site's design language:
dark hero with the H1 + recovery actions → service cards grid → location.  Replaces the AutoWorks demo 404.
WordPress still answers with HTTP 404 and Yoast titles it "Page not found - Busy Bee Auto Repair" (not indexed).
Usage: python3 build_404.py"""
import json
import el
from build_globals import tpl
from build_inner import ensure_template, set_conditions
import build_services as svc
from common import *

DK2 = svc.DK2


def build():
    el.seed('error-404')
    hero = svc.hero(
        h1='Page not <em>found</em>',
        intro='Sorry, the page you were looking for has moved or no longer exists. Pick a service below, head back to the home page, '
              'or call the shop and we’ll point you in the right direction.',
        eyebrow='ERROR 404 · BUSY BEE AUTO REPAIR', slides=[('busy-bee-repair-bay-calgary', '')],
        actions=[svc.yellow_btn('Back to home page', '/', name='Home'),
                 BTN('Browse services', '/services/', S(13, 800, 19.5), color=PAPER, bg='rgba(0,0,0,0)', pad=(14, 22), radius=6,
                     border=(1, 'rgba(255,255,255,0.5)'), hover_bg=PAPER, hover_color=DK2, name='Services'),
                 BTN('Call ' + PHONE, TEL, S(13, 800, 19.5), color=PAPER, bg='rgba(0,0,0,0)', ic='phone', ic_pos='before', ic_size=16,
                     pad=(14, 22), radius=6, border=(1, 'rgba(255,255,255,0.5)'), hover_bg=PAPER, hover_color=DK2, name='Call')],
        aside=False, select=False, trust=None)
    return el.book_popup([hero, tpl('services_grid'), tpl('location')], json.load(open('ids.json'))['popup_book'])


if __name__ == '__main__':
    tid = ensure_template('tpl_404', 'Busy Bee – 404 page', 'error-404')
    el.save('elementor_library', tid, build(), extra={'title': 'Busy Bee – 404 page'})
    set_conditions(tid, [('include', 'singular', 'not_found404')])
    el.regen(tid)
    print('404 template', tid)
