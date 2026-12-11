"""Symptom checker: real Busy Bee customer-vehicle photo per make (and per model where we have one).
Makes without a photo fall back to DEFAULT (GMC Sierra outside the shop). Injected into bb.js as window.BB_VEH."""
import json

DEFAULT = 'busy-bee-shop-gmc-calgary'
BY_MAKE = {
    'GMC': 'busy-bee-shop-gmc-calgary', 'Ford': 'ford-super-duty-repair-calgary', 'Mercedes-Benz': 'mercedes-glk-service-calgary',
    'Volvo': 'volvo-xc40-service-calgary', 'BMW': 'bmw-x7-service-calgary', 'Honda': 'mechanic-honda-on-lift-calgary',
    'Chevrolet': 'vehicle-inspection-calgary', 'Toyota': 'wheel-alignment-clamps-calgary', 'Volkswagen': 'vehicle-on-lift-alignment-calgary',
    'Audi': 'audi-q7-engine-bay-calgary', 'Mitsubishi': 'radiator-access-calgary',
}
BY_MODEL = {'Ford F-150': 'ford-f150-service-calgary', 'Ford Super Duty': 'ford-super-duty-repair-calgary'}
LABEL = {  # what the photo actually shows (caption + alt)
    'busy-bee-shop-gmc-calgary': 'GMC Sierra outside our shop', 'ford-super-duty-repair-calgary': 'Ford Super Duty at our shop',
    'ford-f150-service-calgary': 'Ford F-150 in our service bay', 'mercedes-glk-service-calgary': 'Mercedes-Benz GLK in our service bay',
    'volvo-xc40-service-calgary': 'Volvo XC40 in our service bay', 'bmw-x7-service-calgary': 'BMW X7 in our service bay',
    'mechanic-honda-on-lift-calgary': 'Honda CR-V on our lift', 'vehicle-inspection-calgary': 'Chevrolet Malibu under inspection',
    'wheel-alignment-clamps-calgary': 'Toyota RAV4 on our alignment rack', 'vehicle-on-lift-alignment-calgary': 'Volkswagen Tiguan on our lift',
    'audi-q7-engine-bay-calgary': 'Audi Q7 engine service', 'radiator-access-calgary': 'Mitsubishi Outlander front-end repair',
}


def js_data():
    m = json.load(open('media.json'))
    ph = {k: {'u': m[k]['url'], 'l': LABEL[k]} for k in set(BY_MAKE.values()) | set(BY_MODEL.values()) | {DEFAULT}}
    return 'window.BB_VEH=' + json.dumps({'d': DEFAULT, 'mk': BY_MAKE, 'md': BY_MODEL, 'ph': ph}, separators=(',', ':')) + ';'
