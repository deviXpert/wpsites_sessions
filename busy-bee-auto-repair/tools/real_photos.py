"""Real Busy Bee photos (Google Business Profile originals, Dec 2026) → WebP in the Media Library + media.json keys.

REAL  : new key → (source photo index in the GBP download, alt text).  Keys are SEO file names.
REMAP : the site's original illustrative image keys now point at a real photo, so every page that used them shows the shop's
        own work.  The old files stay in the Media Library (nothing deleted).
Usage: python3 real_photos.py <dir with NNN.jpg working copies>"""
import json, os, sys, tempfile
from PIL import Image
import wp

REAL = {
    # shop / people
    'busy-bee-service-bays-wide-calgary': (26, 'Busy Bee Auto Repair service bays with vehicles on lifts in NE Calgary'),
    'busy-bee-service-bays-interior-calgary': (272, 'Inside the Busy Bee Auto Repair workshop – service bays and lifts'),
    'busy-bee-technician-workshop-calgary': (312, 'Busy Bee technician working in the NE Calgary workshop'),
    'mechanic-honda-on-lift-calgary': (75, 'Mechanic working under a Honda CR-V on a lift at Busy Bee Auto Repair'),
    'mechanic-under-hood-calgary': (111, 'Mechanic working under the hood of a sedan at Busy Bee Auto Repair'),
    'vehicle-inspection-calgary': (133, 'Technician inspecting a Chevrolet engine bay during a vehicle inspection'),
    'busy-bee-storefront-parking-calgary': (36, 'Customer vehicles outside the Busy Bee Auto Repair & Tire Shop sign'),
    'busy-bee-shop-lot-calgary': (27, 'Busy Bee Auto Repair & Tire Shop building and parking lot, 324 41 Ave NE Calgary'),
    'busy-bee-shop-gmc-calgary': (103, 'GMC Sierra parked in front of Busy Bee Auto Repair & Tire Shop'),
    'busy-bee-auto-repair-sign-calgary': (12, 'Busy Bee Auto Repair sign and shop building in NE Calgary'),
    # vehicles
    'ford-super-duty-repair-calgary': (101, 'Ford Super Duty pickup outside Busy Bee Auto Repair'),
    'mercedes-on-lift-calgary': (130, 'Mercedes-Benz raised on a lift with the hood open for service'),
    'bmw-engine-service-calgary': (123, 'BMW with the hood open for engine service'),
    'audi-q7-engine-bay-calgary': (316, 'Audi Q7 engine bay open for engine repair'),
    'mercedes-glk-service-calgary': (40, 'Mercedes-Benz GLK in a Busy Bee service bay'),
    'volvo-xc40-service-calgary': (128, 'Volvo XC40 in for maintenance at Busy Bee Auto Repair'),
    'bmw-x7-service-calgary': (192, 'BMW X7 in the Busy Bee Auto Repair workshop'),
    'ford-f150-service-calgary': (148, 'Ford F-150 in for service in NE Calgary'),
    # engine
    'engine-cylinder-head-repair-calgary': (72, 'Cylinder head and camshafts exposed during an engine repair'),
    'engine-timing-chain-repair-calgary': (54, 'Timing chain and valve train during an engine repair'),
    'engine-removal-engine-stand-calgary': (228, 'Engine removed and mounted on an engine stand in the workshop'),
    # brakes
    'brake-repair-technician-calgary': (29, 'Busy Bee technician replacing brakes on a vehicle'),
    'brake-rotor-caliper-replacement-calgary': (45, 'New brake rotor and red caliper installed during a brake job'),
    'performance-brake-caliper-calgary': (81, 'Drilled brake rotor and red performance caliper'),
    'brake-pad-replacement-calgary': (48, 'Mechanic replacing brake pads and rotors'),
    'truck-brake-rotor-calgary': (145, 'Truck brake rotor and hub during a brake inspection'),
    # oil / maintenance
    'oil-change-underbody-calgary': (66, 'Vehicle underbody and oil pan on a lift during an oil change'),
    'oil-pan-drain-calgary': (165, 'Engine oil pan being drained during an oil change'),
    # tires / alignment
    'new-winter-tires-calgary': (205, 'New winter tires stacked and ready for installation'),
    'tires-stacked-calgary': (106, 'Set of tires ready to be installed at Busy Bee tire shop'),
    'tire-storage-racks-calgary': (217, 'Tire racks stocked with new and used tires'),
    'tire-mounting-machine-calgary': (37, 'Technician mounting a tire on a tire changer'),
    'tire-changer-calgary': (19, 'Tire being changed on a tire machine'),
    'wheel-alignment-clamps-calgary': (113, 'Toyota RAV4 with wheel alignment clamps attached'),
    'vehicle-on-lift-alignment-calgary': (10, 'SUV raised on a lift for suspension and alignment checks'),
    # electrical / battery
    'computer-diagnostics-scan-tool-calgary': (384, 'Technician using a diagnostic scan tool inside a vehicle'),
    'diagnostic-scanner-calgary': (289, 'Professional automotive diagnostic scanner screen'),
    'computer-diagnostic-scan-calgary': (249, 'Diagnostic tablet connected to a vehicle during a computer scan'),
    'electrical-repair-engine-bay-calgary': (181, 'Technician working on electrical components in an engine bay'),
    'battery-alternator-engine-bay-calgary': (196, 'Engine bay with battery and alternator during charging-system service'),
    'charging-system-test-calgary': (283, 'Charging-system test cables connected under the hood'),
    'battery-service-engine-bay-calgary': (364, 'Engine bay open for battery service'),
    # suspension
    'strut-coil-spring-replacement-calgary': (86, 'Strut and coil spring assembly during suspension repair'),
    'wheel-bearing-hub-calgary': (63, 'Wheel hub and bearing exposed during suspension repair'),
    'suspension-hub-repair-calgary': (344, 'Suspension and hub repair in progress'),
    # transmission
    'flywheel-clutch-repair-calgary': (170, 'Flywheel exposed during clutch and transmission repair'),
    'transmission-removal-calgary': (275, 'Busy Bee technicians removing a transmission from a vehicle'),
    'drivetrain-removed-calgary': (211, 'Engine and transmission removed from a vehicle for repair'),
    # cooling
    'radiator-front-end-repair-calgary': (232, 'Front end removed to access the radiator during cooling system repair'),
    'cooling-system-repair-calgary': (230, 'Cooling system and engine bay repair in progress'),
    'radiator-access-calgary': (21, 'Mitsubishi with the hood open for radiator service'),
    # brand pages (Dec 2026) – customer vehicles at the shop, front views only (no plates)
    'acura-rdx-busy-bee-calgary': (74, 'Acura RDX parked outside Busy Bee Auto Repair in NE Calgary'),
    'acura-rdx-service-calgary': (214, 'Acura RDX on a lift for service at Busy Bee Auto Repair'),
    'audi-q5-busy-bee-calgary': (23, 'Audi Q5 parked outside Busy Bee Auto Repair & Tire Shop'),
    'bmw-x7-busy-bee-calgary': (161, 'BMW X7 parked outside Busy Bee Auto Repair in Calgary'),
    'bmw-x5-busy-bee-calgary': (141, 'BMW X5 at Busy Bee Auto Repair in NE Calgary'),
    'chevrolet-malibu-busy-bee-calgary': (107, 'Chevrolet Malibu outside Busy Bee Auto Repair'),
    'chevrolet-blazer-service-calgary': (147, 'Chevrolet Blazer in the service bay at Busy Bee Auto Repair'),
    'dodge-journey-service-calgary': (224, 'Dodge Journey with the hood open for service at Busy Bee Auto Repair'),
    'dodge-grand-caravan-repair-calgary': (328, 'Technician working on a Dodge Grand Caravan engine at Busy Bee Auto Repair'),
    'ford-f150-busy-bee-calgary': (120, 'Ford F-150 parked outside Busy Bee Auto Repair'),
    'ford-escape-busy-bee-calgary': (70, 'Ford Escape parked outside Busy Bee Auto Repair'),
    'gmc-sierra-busy-bee-calgary': (175, 'Red GMC Sierra at Busy Bee Auto Repair in Calgary'),
    'honda-civic-busy-bee-calgary': (30, 'Honda Civic parked outside Busy Bee Auto Repair'),
    'honda-pilot-service-calgary': (292, 'Honda Pilot in the service bay at Busy Bee Auto Repair'),
    'hyundai-kona-service-calgary': (84, 'Hyundai Kona with the hood open for service at Busy Bee Auto Repair'),
    'hyundai-santa-fe-service-calgary': (184, 'Hyundai Santa Fe on a lift with the hood open at Busy Bee Auto Repair'),
    'jeep-compass-busy-bee-calgary': (243, 'Jeep Compass parked outside Busy Bee Auto Repair'),
    'jeep-compass-trailhawk-calgary': (183, 'Jeep Compass Trailhawk outside Busy Bee Auto Repair'),
    'kia-sportage-busy-bee-calgary': (15, 'Kia Sportage parked outside Busy Bee Auto Repair'),
    'kia-forte-busy-bee-calgary': (55, 'Kia Forte parked outside Busy Bee Auto Repair'),
    'range-rover-sport-busy-bee-calgary': (182, 'Range Rover Sport parked outside Busy Bee Auto Repair'),
    'range-rover-sport-on-lift-calgary': (47, 'Range Rover Sport raised on a lift at Busy Bee Auto Repair'),
    'lexus-is-busy-bee-calgary': (24, 'Lexus IS parked outside Busy Bee Auto Repair'),
    'lexus-nx-service-calgary': (97, 'Lexus NX in the service bay at Busy Bee Auto Repair'),
    'lincoln-service-calgary': (234, 'Lincoln SUV in the service bay at Busy Bee Auto Repair'),
    'mazda3-service-calgary': (124, 'Mazda3 in the service bay at Busy Bee Auto Repair'),
    'mazda-cx5-engine-service-calgary': (284, 'Mazda CX-5 with the hood open for engine service at Busy Bee Auto Repair'),
    'mercedes-e-class-busy-bee-calgary': (154, 'Mercedes-Benz E-Class parked outside Busy Bee Auto Repair'),
    'mitsubishi-service-calgary': (153, 'Mitsubishi in the service bay at Busy Bee Auto Repair'),
    'nissan-rogue-busy-bee-calgary': (58, 'Nissan Rogue parked outside Busy Bee Auto Repair'),
    'nissan-rogue-white-busy-bee-calgary': (20, 'White Nissan Rogue at Busy Bee Auto Repair in Calgary'),
    'ram-1500-busy-bee-calgary': (174, 'RAM 1500 parked outside Busy Bee Auto Repair'),
    'ram-1500-classic-busy-bee-calgary': (32, 'RAM 1500 pickup outside Busy Bee Auto Repair'),
    'subaru-engine-service-calgary': (375, 'Subaru with the hood open for engine service at Busy Bee Auto Repair'),
    'toyota-4runner-busy-bee-calgary': (152, 'Toyota 4Runner parked outside Busy Bee Auto Repair'),
    'toyota-rav4-busy-bee-calgary': (299, 'Toyota RAV4 parked outside Busy Bee Auto Repair'),
    'volkswagen-jetta-busy-bee-calgary': (206, 'Volkswagen Jetta parked outside Busy Bee Auto Repair'),
    'volkswagen-tiguan-on-lift-calgary': (10, 'Volkswagen Tiguan raised on a lift at Busy Bee Auto Repair'),
    # service pages, round 2 (Dec 2026) – more job-specific shots so each page has its own photos
    'engine-valve-cover-off-calgary': (92, 'Engine with the valve cover off, camshafts exposed for repair at Busy Bee Auto Repair'),
    'engine-timing-cover-repair-calgary': (131, 'Engine top end opened up for timing and valve work in the Busy Bee workshop'),
    'mercedes-engine-service-calgary': (368, 'Mercedes-Benz CLS with the hood open for engine service at Busy Bee Auto Repair'),
    'engine-top-end-rebuild-calgary': (151, 'Engine top end exposed during a rebuild at Busy Bee Auto Repair'),
    'new-performance-brake-rotors-calgary': (279, 'New drilled and slotted brake rotors and ceramic pads ready to install'),
    'technician-under-car-calgary': (307, 'Busy Bee technician inspecting the underside of a car on a lift'),
    'busy-bee-technician-calgary': (366, 'Busy Bee technician in the service bay next to a vehicle on a lift'),
    'wheel-removed-hub-inspection-calgary': (290, 'Wheel removed for a brake and hub inspection at Busy Bee Auto Repair'),
    'tire-tread-close-up-calgary': (358, 'Close-up of tire tread checked during a tire inspection'),
    'winter-tire-on-lift-calgary': (255, 'Winter tire and wheel on a vehicle raised on the lift'),
    'strut-assembly-replacement-calgary': (286, 'Front strut assembly and knuckle removed during a suspension repair'),
    'steering-knuckle-suspension-calgary': (125, 'Steering knuckle and control arm exposed during suspension work'),
    'suspension-control-arm-repair-calgary': (326, 'Wheel well with the suspension apart for control arm repair'),
}

# original (illustrative) key → real key
REMAP = {
    'busy-bee-auto-repair-calgary-workshop-hero': 'busy-bee-service-bays-wide-calgary',
    'busy-bee-auto-repair-calgary-workshop-hero-mobile': 'busy-bee-technician-workshop-calgary',
    'pickup-truck-repair-calgary': 'ford-super-duty-repair-calgary',
    'mercedes-repair-calgary': 'mercedes-on-lift-calgary',
    'bmw-repair-calgary': 'bmw-engine-service-calgary',
    'busy-bee-repair-bay-calgary': 'mechanic-honda-on-lift-calgary',
    'engine-repair-audi-calgary': 'audi-q7-engine-bay-calgary',
    'busy-bee-service-bays-calgary': 'busy-bee-service-bays-interior-calgary',
    'winter-tire-change-calgary': 'new-winter-tires-calgary',
    'mobil-1-synthetic-oil-change-calgary': 'oil-change-underbody-calgary',
    'battery-alternator-service-calgary': 'battery-alternator-engine-bay-calgary',
    'brake-repair-calgary': 'brake-repair-technician-calgary',
    'computer-diagnostics-calgary': 'computer-diagnostics-scan-tool-calgary',
}

if __name__ == '__main__':
    src = sys.argv[1]
    media = json.load(open('media.json'))
    for key, (idx, alt) in REAL.items():
        if key in media:
            continue
        im = Image.open(os.path.join(src, f'{idx:03d}.jpg')).convert('RGB')
        im.thumbnail((1600, 1600), Image.LANCZOS)
        with tempfile.NamedTemporaryFile(suffix='.webp', delete=False) as f:
            im.save(f.name, 'WEBP', quality=80, method=6)
            d = wp.upload(f.name, key + '.webp', 'image/webp', alt)
        wp.post(f"wp/v2/media/{d['id']}", {'title': alt[:70]})
        media[key] = {'id': d['id'], 'url': d['source_url'], 'w': im.size[0], 'h': im.size[1]}
        json.dump(media, open('media.json', 'w'), indent=1)
        print(key, d['id'], im.size)
    for old, new in REMAP.items():
        media.setdefault('_original_' + old, media[old]) if not media[old].get('real') else None
        media[old] = dict(media[new], real=True)
    json.dump(media, open('media.json', 'w'), indent=1)
    print('remapped', len(REMAP))
