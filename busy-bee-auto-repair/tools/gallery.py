"""'Our work' gallery – real Busy Bee photos (Google Business Profile, uploaded to the Media Library Dec 2026).
Native Elementor Pro Gallery widget (filterable galleries, masonry, lightbox) in ONE global template (build_globals key
'gallery'), embedded on every page – edit the images once in Templates → Saved Templates → "Busy Bee – Global: Work gallery".
Alt text is written to each image in the Media Library (python3 gallery.py)."""
import wp

# media id → alt text, grouped by gallery tab.  Front views only for customer cars (Alberta has no front plate).
GALLERIES = {
    'In the shop': [
        (1049, 'Busy Bee mechanics removing a transmission from a vehicle on a lift'),
        (1050, 'Technicians working on a car in a Busy Bee service bay in NE Calgary'),
        (1101, 'Mechanic working under the hood of a white car at Busy Bee Auto Repair'),
        (1143, 'Technician repairing a minivan engine in the Busy Bee workshop'),
        (1202, 'Mechanic working under a red Chevrolet on a lift'),
        (1221, 'Technician inspecting the underside of a Honda on a two-post lift'),
        (1064, 'Mechanic inspecting the suspension of a lifted pickup truck'),
        (1067, 'Mercedes-Benz raised on a lift for service at Busy Bee Auto Repair'),
    ],
    'Engine & repairs': [
        (1033, 'Engine bay being repaired at Busy Bee Auto Repair Calgary'),
        (1036, 'Cylinder head with camshafts exposed during an engine repair'),
        (1068, 'Engine removed and mounted on an engine stand in the workshop'),
        (1108, 'Engine bay stripped down for a major engine repair'),
        (1373, 'Timing components exposed during engine repair'),
        (1353, 'Valve train and timing chain inspection on a car engine'),
        (1026, 'BMW with the hood open for engine diagnostics'),
        (1028, 'Audi Q7 engine bay during service'),
    ],
    'Tires & brakes': [
        (1080, 'New winter tires ready for installation at Busy Bee tire shop'),
        (1123, 'Tire storage racks full of new and used tires'),
        (1063, 'Technician mounting a tire on a tire changer'),
        (1051, 'Tire balancing machine at Busy Bee Auto Repair & Tire Shop'),
        (1160, 'Mechanic replacing brakes on a car in the shop'),
        (1292, 'New performance brake rotor and red caliper installed'),
        (1397, 'Drilled brake rotor with red caliper after a brake job'),
        (1310, 'Front brake rotor and suspension during a brake inspection'),
    ],
    'Vehicles we service': [
        (1035, 'Volvo XC40 in a Busy Bee service bay'),
        (1037, 'Mercedes-Benz C-Class in for service'),
        (1092, 'Audi Q3 with the hood open for maintenance'),
        (1171, 'Acura MDX on a lift for service'),
        (1311, 'BMW X7 in the Busy Bee workshop'),
        (1215, 'GMC Sierra pickup in for repairs'),
        (1230, 'Honda Passport in a service bay'),
        (1347, 'Ford F-150 in for service in NE Calgary'),
    ],
    'Our shop': [
        (1021, 'Busy Bee Auto Repair & Tire Shop storefront at 324 41 Ave NE, Calgary'),
        (1127, 'Busy Bee Auto Repair building and parking lot in NE Calgary'),
        (1104, 'Customer vehicles parked outside Busy Bee Auto Repair'),
        (1069, 'RAM pickup outside the Busy Bee Auto Repair shop'),
        (1261, 'Lexus RX parked at Busy Bee Auto Repair in Calgary'),
        (1323, 'Audi Q3 outside the Busy Bee Auto Repair shop'),
        (1356, 'BMW X7 parked outside Busy Bee Auto Repair'),
        (1308, 'Toyota RAV4 at the Busy Bee shop in NE Calgary'),
    ],
}


# 4 per tab keeps the section compact on every page; the rest stay in GALLERIES for easy swapping
KEEP = {'In the shop': [1049, 1050, 1143, 1221], 'Engine & repairs': [1033, 1036, 1068, 1373],
        'Tires & brakes': [1080, 1123, 1063, 1292], 'Vehicles we service': [1037, 1171, 1311, 1347],
        'Our shop': [1021, 1127, 1104, 1356]}


# Full-size real photos (real_photos.py keys) – 4 per tab
GALLERY_KEYS = {
    'In the shop': ['transmission-removal-calgary', 'mechanic-honda-on-lift-calgary', 'mechanic-under-hood-calgary',
                    'busy-bee-technician-workshop-calgary'],
    'Engine & repairs': ['engine-cylinder-head-repair-calgary', 'engine-timing-chain-repair-calgary', 'engine-removal-engine-stand-calgary',
                         'audi-q7-engine-bay-calgary'],
    'Tires & brakes': ['new-winter-tires-calgary', 'tire-storage-racks-calgary', 'tire-mounting-machine-calgary',
                       'brake-rotor-caliper-replacement-calgary'],
    'Vehicles we service': ['mercedes-glk-service-calgary', 'volvo-xc40-service-calgary', 'bmw-x7-service-calgary', 'ford-f150-service-calgary'],
    'Our shop': ['busy-bee-shop-lot-calgary', 'busy-bee-storefront-parking-calgary', 'busy-bee-shop-gmc-calgary',
                 'busy-bee-auto-repair-sign-calgary'],
}


def items(ids_alts):
    out = []
    for mid, _ in ids_alts:
        m = wp.get(f'wp/v2/media/{mid}?_fields=id,source_url')
        out.append({'id': m['id'], 'url': m['source_url']})
    return out


if __name__ == '__main__':
    for tab, imgs in GALLERIES.items():
        for mid, alt in imgs:
            wp.post(f'wp/v2/media/{mid}', {'alt_text': alt, 'title': alt[:60]})
        print(tab, len(imgs), 'alt texts set')


def section():
    """Global 'Our work' section: centred heading + native Gallery widget (filter tabs, masonry, lightbox)."""
    import build_home as home
    from common import C, H, T, W, M, INK, BEE, PAPER, ink, cu, px, uid
    import json as _j
    media = _j.load(open('media.json'))
    galleries = [{'_id': uid(), 'gallery_title': tab, 'multiple_gallery': [{'id': media[k]['id'], 'url': media[k]['url']} for k in keys]}
                 for tab, keys in GALLERY_KEYS.items()]
    gal = W('gallery', 'Work gallery (edit images here)', gallery_type='multiple', galleries=galleries,
            gallery_layout='grid', aspect_ratio='1:1', columns=5, columns_tablet=4, columns_mobile=3, gap=px(12), gap_mobile=px(6),
            link_to='file', open_lightbox='yes', lazyload='yes', thumbnail_image_size='full',
            show_all_galleries='yes', show_all_galleries_label='All work', image_border_radius={'unit': 'px', 'top': 14, 'right': 14,
                                                                                                 'bottom': 14, 'left': 14, 'isLinked': True},
            overlay_background='yes', image_hover_animation='grow', cls='bb-work-gallery')
    eyebrow = home.eyebrow_dot('Our work')
    eyebrow['settings']['flex_justify_content'] = 'center'   # centred like the heading and intro under it
    head = C('Gallery heading', [
        eyebrow,
        H('Real Repairs from Our Calgary Workshop', 'h2', INK, M(44, 800, 1.06, tt='uppercase', size_m=28), align='center',
          mar=(12, 0, 0, 0), name='Heading (H2)'),
        T('<p>A look inside Busy Bee Auto Repair &amp; Tire Shop: engines, brakes, tires and the vehicles Calgary drivers trust us with '
          'every week.</p>', ink(0.72), M(16, 400, 28, size_m=15, lh_m=26), align='center', mar=(14, 0, 0, 0), name='Intro text'),
    ], w=cu('min(760px, 100%)'), mar=(0, 'auto', 32, 'auto'), ai='center')
    return C('Our work gallery', [C('Content', [head, gal], w=cu('min(1152px, 100%)'), mar=(0, 'auto'))], tag='section',
             id_='gallery', pad=(88, 32), pad_mobile=(48, 16), bg=PAPER, cls='bb-hs bb-gallery-sec')
