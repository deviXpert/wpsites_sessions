"""Brand pages data (/brands/<slug>/) – one entry per make in the reference design's "All brands" list.
Each entry: name, slug, group, vehicle phrase, three popular models, a real photo when we have one of that make,
three "what owners should know" notes (general service knowledge, worded as things we check – not promises), and
call_first for makes where we confirm equipment before booking (EV-only, rare or specialist models)."""

EU, AS, DO = 'European', 'Asian', 'Domestic'

# real Busy Bee photos of that make (hero, intro); everything else falls back to the shop photo pool below
REAL = {  # hero = customer vehicle of that make at the shop; intro = second photo of that make (or a shop photo)
    'acura': ('acura-rdx-busy-bee-calgary', 'acura-rdx-service-calgary'),
    'audi': ('audi-q5-busy-bee-calgary', 'audi-q7-engine-bay-calgary'),
    'bmw': ('bmw-x7-busy-bee-calgary', 'bmw-x5-busy-bee-calgary'),
    'chevrolet': ('chevrolet-malibu-busy-bee-calgary', 'chevrolet-blazer-service-calgary'),
    'dodge': ('dodge-journey-service-calgary', 'dodge-grand-caravan-repair-calgary'),
    'ford': ('ford-f150-busy-bee-calgary', 'ford-escape-busy-bee-calgary'),
    'gmc': ('gmc-sierra-busy-bee-calgary', 'busy-bee-shop-gmc-calgary'),
    'honda': ('honda-civic-busy-bee-calgary', 'honda-pilot-service-calgary'),
    'hyundai': ('hyundai-kona-service-calgary', 'hyundai-santa-fe-service-calgary'),
    'jeep': ('jeep-compass-busy-bee-calgary', 'jeep-compass-trailhawk-calgary'),
    'kia': ('kia-sportage-busy-bee-calgary', 'kia-forte-busy-bee-calgary'),
    'land-rover': ('range-rover-sport-busy-bee-calgary', 'range-rover-sport-on-lift-calgary'),
    'lexus': ('lexus-is-busy-bee-calgary', 'lexus-nx-service-calgary'),
    'lincoln': ('lincoln-service-calgary', 'busy-bee-service-bays-wide-calgary'),
    'mazda': ('mazda3-service-calgary', 'mazda-cx5-engine-service-calgary'),
    'mercedes-benz': ('mercedes-e-class-busy-bee-calgary', 'mercedes-glk-service-calgary'),
    'mitsubishi': ('mitsubishi-service-calgary', 'radiator-access-calgary'),
    'nissan': ('nissan-rogue-busy-bee-calgary', 'nissan-rogue-white-busy-bee-calgary'),
    'ram': ('ram-1500-busy-bee-calgary', 'ram-1500-classic-busy-bee-calgary'),
    'subaru': ('subaru-engine-service-calgary', 'busy-bee-technician-workshop-calgary'),
    'toyota': ('toyota-4runner-busy-bee-calgary', 'toyota-rav4-busy-bee-calgary'),
    'volkswagen': ('volkswagen-jetta-busy-bee-calgary', 'volkswagen-tiguan-on-lift-calgary'),
    'volvo': ('volvo-xc40-service-calgary', 'computer-diagnostics-scan-tool-calgary'),
}
# generic real shop photos per group (hero, intro) – rotated so neighbouring pages differ
POOL = {
    EU: [('busy-bee-service-bays-wide-calgary', 'engine-timing-chain-repair-calgary'),
         ('mechanic-under-hood-calgary', 'computer-diagnostic-scan-calgary'),
         ('busy-bee-service-bays-interior-calgary', 'performance-brake-caliper-calgary')],
    AS: [('busy-bee-technician-workshop-calgary', 'brake-rotor-caliper-replacement-calgary'),
         ('busy-bee-service-bays-wide-calgary', 'strut-coil-spring-replacement-calgary'),
         ('mechanic-under-hood-calgary', 'battery-alternator-engine-bay-calgary')],
    DO: [('busy-bee-storefront-parking-calgary', 'truck-brake-rotor-calgary'),
         ('busy-bee-service-bays-interior-calgary', 'transmission-removal-calgary'),
         ('busy-bee-technician-workshop-calgary', 'wheel-bearing-hub-calgary')],
}

# (name, slug, group, phrase, models, notes, call_first)
B = [
    ('Acura', 'acura', AS, 'premium sedans and SH-AWD crossovers', ['MDX', 'RDX', 'TLX'], [
        ('SH-AWD service', 'Rear differential and transfer-unit fluid changes are easy to miss. We check the service history and fluid condition on AWD models.'),
        ('Timing belt on V6 engines', 'Many Acura V6 engines use a timing belt with a set replacement interval. We confirm your engine and its due point.'),
        ('Brakes and rotors', 'Heavier SUVs like the MDX wear pads and rotors faster in stop-and-go driving. We measure them and show you the results.')], False),
    ('Alfa Romeo', 'alfa-romeo', EU, 'Italian sport sedans and SUVs', ['Giulia', 'Stelvio', 'Tonale'], [
        ('Electronics first', 'Modern Alfa Romeos rely on many control modules. Diagnosis starts with a proper scan before any parts are replaced.'),
        ('Correct fluids', 'Engine oil and coolant must meet the specifications for your engine. We confirm them before an oil change or cooling repair.'),
        ('Brakes', 'Performance-focused brakes can wear quickly. We check pad and rotor thickness and explain how much life is left.')], True),
    ('Audi', 'audi', EU, 'European sedans and quattro-equipped SUVs', ['A4', 'Q5', 'Q7'], [
        ('Direct-injection engines', 'Many Audi TFSI engines can build carbon on the intake valves over time, causing rough idle or misfires. We diagnose before recommending a clean.'),
        ('Cooling-system parts', 'Plastic thermostat housings, water pumps and coolant pipes are common leak points. We pressure-test and find the exact source.'),
        ('quattro and tires', 'All-wheel-drive systems need tires that wear evenly. We check tread depth across all four before seasonal swaps.')], False),
    ('BMW', 'bmw', EU, 'sport sedans and xDrive SUVs', ['3 Series', 'X3', 'X5'], [
        ('Oil leaks', 'Valve-cover and oil-filter-housing gaskets are common leak points on many BMW engines. We find the source before quoting.'),
        ('Cooling system', 'Electric water pumps, thermostats and expansion tanks wear with age. Rising temperatures or coolant warnings need a prompt check.'),
        ('Run-flat tires and brake sensors', 'Many BMWs use run-flat tires and brake-wear sensors. We fit the right parts and reset the service indicators.')], False),
    ('Buick', 'buick', DO, 'comfortable crossovers and family SUVs', ['Encore', 'Envision', 'Enclave'], [
        ('Turbocharged engines', 'Smaller turbo engines rely on clean, correct-spec oil. Regular synthetic oil changes protect the turbo and timing components.'),
        ('Suspension and steering', 'Clunks over bumps or wandering steering often come from links, bushings or struts. We inspect before replacing anything.'),
        ('Battery and charging', 'Start-stop systems and plenty of electronics put extra demand on the battery. Ask for a free battery test before winter.')], False),
    ('Cadillac', 'cadillac', DO, 'luxury sedans and full-size SUVs', ['XT5', 'Escalade', 'CT5'], [
        ('Electrical diagnosis', 'Infotainment, lighting and driver-assist faults need careful scanning and testing. We trace the cause before replacing modules.'),
        ('Air ride and magnetic suspension', 'Some models use adaptive or air suspension. Sagging or warning messages need a proper inspection. Call first so we can confirm.'),
        ('Brakes on heavy SUVs', 'Full-size SUVs work their brakes hard. We measure pads and rotors and check the fluid condition.')], False),
    ('Chevrolet', 'chevrolet', DO, 'trucks, SUVs and everyday cars', ['Silverado', 'Equinox', 'Malibu'], [
        ('Truck brakes and steering', 'Work trucks and towing wear brakes, tie rods and ball joints faster. We inspect the front end during brake service.'),
        ('Engine and transmission', 'Shift concerns or engine warning lights need a scan and road test first. We explain the findings before any repair.'),
        ('Cooling and heater', 'Coolant leaks, weak cabin heat or overheating get a pressure test to find the source.')], False),
    ('Chrysler', 'chrysler', DO, 'minivans and family sedans', ['Pacifica', 'Grand Caravan', '300'], [
        ('Minivan maintenance', 'Family vans rack up short trips and cold starts. Oil changes and brake inspections on schedule prevent bigger repairs.'),
        ('Transmission concerns', 'Harsh or delayed shifts need a scan for codes and a fluid check before any repair decision.'),
        ('Electrical faults', 'Power sliding doors, sensors and warning lights can involve wiring or modules. We test before replacing parts.')], False),
    ('Dodge', 'dodge', DO, 'muscle cars, SUVs and family vehicles', ['Charger', 'Durango', 'Challenger'], [
        ('HEMI and V6 engines', 'Ticking noises, misfires or oil leaks need careful diagnosis. We explain whether it is urgent or can be planned.'),
        ('Brakes and tires', 'Performance models wear brakes and tires faster. We check both and quote the work before replacement.'),
        ('Cooling system', 'Overheating, leaks or weak heat get a pressure test and inspection of the radiator, hoses and water pump.')], False),
    ('Fiat', 'fiat', EU, 'compact city cars and crossovers', ['500', '500X', '500L'], [
        ('Small turbo engines', 'MultiAir and turbo engines need the right oil and regular changes. We confirm the correct specification.'),
        ('Clutch and transmission', 'Slipping, grinding or delayed engagement needs an inspection and test drive first.'),
        ('Suspension wear', 'Calgary potholes are hard on small cars. We check struts, links and bushings when you hear clunks.')], True),
    ('Ford', 'ford', DO, 'trucks, SUVs and work vehicles', ['F-150', 'Escape', 'Explorer'], [
        ('EcoBoost engines', 'Turbo engines depend on clean oil and a healthy cooling system. We check for leaks and follow the right oil spec.'),
        ('Truck brakes and front end', 'Towing and heavy loads wear brakes, ball joints and wheel bearings. We inspect all of them during brake work.'),
        ('Super Duty diesel care', 'Ask us about maintenance on diesel Super Duty trucks. Call first so we can confirm the work and parts.')], False),
    ('Genesis', 'genesis', AS, 'luxury sedans and SUVs', ['GV70', 'GV80', 'G70'], [
        ('Maintenance on schedule', 'Following the factory maintenance schedule keeps your records complete. Bring your service history and we will plan the next visit.'),
        ('Driver-assist and electronics', 'Warning messages need a proper scan. We investigate before replacing sensors or modules.'),
        ('Brakes and tires', 'Heavier luxury SUVs wear brakes and tires steadily. We measure and show you what is left.')], True),
    ('GMC', 'gmc', DO, 'pickups and full-size SUVs', ['Sierra', 'Yukon', 'Acadia'], [
        ('Truck brakes and bearings', 'Towing and highway miles wear brakes, rotors and wheel bearings. We inspect them together.'),
        ('Engine diagnostics', 'Misfires, rough idle or check-engine lights get a scan and test before any parts are quoted.'),
        ('4x4 and drivetrain', 'Transfer case and differential fluids need changing too. We check them during maintenance.')], False),
    ('Honda', 'honda', AS, 'reliable cars, SUVs and minivans', ['Civic', 'CR-V', 'Accord'], [
        ('Maintenance Minder', 'Honda service codes (A, B and sub-items) tell you what is due. We read them and explain each item.'),
        ('Oil and turbo engines', 'Newer 1.5L turbo engines rely on correct oil and change intervals, especially with short winter trips.'),
        ('Brakes, tires and alignment', 'Uneven tire wear often points to alignment. We check it with brakes and tires.')], False),
    ('Hyundai', 'hyundai', AS, 'compact cars and family SUVs', ['Elantra', 'Tucson', 'Santa Fe'], [
        ('Engine checks', 'Knocking, oil consumption or warning lights should be checked promptly. Some engines are covered by manufacturer campaigns, so ask about your VIN.'),
        ('Oil change intervals', 'Regular oil changes with the right grade protect GDI and turbo engines. Keep your receipts for your records.'),
        ('Brakes and suspension', 'We inspect pads, rotors and suspension links for noises and uneven wear.')], False),
    ('Infiniti', 'infiniti', AS, 'luxury sedans and SUVs', ['QX60', 'QX50', 'Q50'], [
        ('CVT and transmission care', 'Some models use a CVT. Fluid condition and the right fluid type matter. We check before recommending service.'),
        ('Cooling and engine', 'Overheating, leaks or rough running get a full diagnosis before repair.'),
        ('Brakes on SUVs', 'Larger SUVs like the QX60 wear brakes steadily. We measure pads and rotors.')], False),
    ('Jeep', 'jeep', DO, 'SUVs and off-road 4x4s', ['Grand Cherokee', 'Wrangler', 'Cherokee'], [
        ('Steering and front end', 'Wandering steering or "death wobble" on solid-axle models needs a careful front-end inspection.'),
        ('4x4 fluids', 'Transfer case and differential fluids are often overlooked. We check them during maintenance.'),
        ('Electrical gremlins', 'Warning lights and module faults get a proper scan and wiring check.')], False),
    ('Kia', 'kia', AS, 'compact cars and family SUVs', ['Sportage', 'Sorento', 'Forte'], [
        ('Engine checks', 'Knocking, oil consumption or warning lights should be checked promptly. Some engines are covered by manufacturer campaigns, so ask about your VIN.'),
        ('Oil change intervals', 'Correct oil and regular changes protect GDI and turbo engines, especially in Calgary winters.'),
        ('Brakes and tires', 'We inspect brakes, tires and alignment together to stop uneven wear.')], False),
    ('Land Rover', 'land-rover', EU, 'luxury 4x4 SUVs', ['Range Rover', 'Discovery', 'Defender'], [
        ('Air suspension', 'Many models use air suspension. Sagging or suspension warnings need an inspection. Call first to confirm.'),
        ('Coolant and oil leaks', 'Coolant pipes and gaskets are common leak points. We find the exact source before quoting.'),
        ('Electronics', 'Land Rovers rely on many modules. A full scan comes before any part replacement.')], True),
    ('Lexus', 'lexus', AS, 'luxury sedans, SUVs and hybrids', ['RX', 'NX', 'ES'], [
        ('Maintenance schedule', 'Regular oil changes, filters and inspections keep a Lexus running for years. We follow the factory schedule.'),
        ('Hybrid models', 'For hybrid models, call first so we can confirm the service and equipment needed.'),
        ('Brakes and suspension', 'We inspect pads, rotors and suspension wear and explain what can wait.')], False),
    ('Lincoln', 'lincoln', DO, 'luxury SUVs and sedans', ['Navigator', 'Aviator', 'Nautilus'], [
        ('EcoBoost engines', 'Turbo engines need correct oil and a healthy cooling system. We check for leaks during service.'),
        ('Air suspension', 'Some models use air or adaptive suspension. Warnings or sagging need an inspection. Call first.'),
        ('Heavy-SUV brakes', 'Large SUVs work their brakes hard. We measure pads and rotors and check the fluid.')], False),
    ('Mazda', 'mazda', AS, 'sporty cars and crossovers', ['CX-5', 'Mazda3', 'CX-50'], [
        ('Skyactiv engines', 'Correct oil grade and regular changes protect Skyactiv engines, especially with short winter trips.'),
        ('Brakes and rust', 'Calgary road salt is hard on brake hardware. We clean and lubricate slides during brake jobs.'),
        ('Suspension', 'Clunks or uneven tire wear get a suspension and alignment check.')], False),
    ('Mercedes-Benz', 'mercedes-benz', EU, 'luxury sedans, SUVs and vans', ['C-Class', 'GLC', 'GLE'], [
        ('Service A and B', 'Mercedes maintenance follows Service A and B intervals. We read the reminder and explain what is included.'),
        ('Oil leaks and engine mounts', 'Valve-cover gaskets, oil coolers and mounts are common wear items. We find the source before quoting.'),
        ('Electronics and air suspension', 'A full scan comes first for warning messages. For Airmatic or Sprinter vans, call first so we can confirm.')], False),
    ('Mitsubishi', 'mitsubishi', AS, 'compact SUVs and cars', ['Outlander', 'RVR', 'Eclipse Cross'], [
        ('CVT care', 'Many models use a CVT. Fluid condition and the correct fluid matter. We check before recommending service.'),
        ('Cooling system', 'Leaks or overheating get a pressure test and inspection of the radiator, hoses and thermostat.'),
        ('AWD maintenance', 'All-wheel-drive models benefit from tires that wear evenly. We check tread on all four.')], False),
    ('Nissan', 'nissan', AS, 'cars, SUVs and trucks', ['Rogue', 'Altima', 'Pathfinder'], [
        ('CVT transmission', 'Shudder, whine or hesitation from a CVT needs diagnosis and a fluid check before any decision.'),
        ('Brakes and tires', 'We inspect brakes, tires and alignment together to prevent uneven wear.'),
        ('Engine diagnostics', 'Warning lights or rough running get a scan and test before parts are quoted.')], False),
    ('Porsche', 'porsche', EU, 'sports cars and performance SUVs', ['Cayenne', 'Macan', '911'], [
        ('Call first', 'Porsche models vary widely. Call first so we can confirm the equipment and parts for your model.'),
        ('Brakes', 'Performance brakes and sensors need correct parts. We measure and quote before replacing anything.'),
        ('Fluids and maintenance', 'Correct oil and fluid specifications matter. We follow the requirements for your engine.')], True),
    ('RAM', 'ram', DO, 'pickups and work trucks', ['1500', '2500', 'ProMaster'], [
        ('Truck brakes and front end', 'Heavy loads wear brakes, ball joints and tie rods. We inspect the whole front end.'),
        ('HEMI engines', 'Ticking, misfires or oil leaks need careful diagnosis. We explain what is urgent and what can be planned.'),
        ('Diesel and vans', 'For Cummins diesels and ProMaster vans, call first so we can confirm the work.')], False),
    ('Skoda', 'skoda', EU, 'European hatchbacks and SUVs', ['Octavia', 'Kodiaq', 'Superb'], [
        ('VW Group engines', 'Skoda shares engines with Volkswagen and Audi. TSI engines need correct-spec oil and regular changes.'),
        ('Parts availability', 'Skoda is uncommon in Canada. Call first so we can confirm parts for your model.'),
        ('DSG transmissions', 'Dual-clutch gearboxes need scheduled fluid service. We check the interval for your car.')], True),
    ('Smart', 'smart', EU, 'compact city cars', ['fortwo', 'forfour', 'EQ fortwo'], [
        ('Call first', 'Many Smart cars are electric. Call first so we can confirm the work and equipment for your car.'),
        ('Brakes and tires', 'Small, light cars still need regular brake and tire checks for Calgary winters.'),
        ('12-volt battery', 'Even electric Smarts have a 12-volt battery that can fail in the cold. Ask for a free battery test.')], True),
    ('Subaru', 'subaru', AS, 'all-wheel-drive cars and SUVs', ['Outback', 'Forester', 'Crosstrek'], [
        ('Symmetrical AWD and tires', 'Subaru AWD needs tires matched in size and wear. We check tread on all four at every swap.'),
        ('Boxer engine care', 'Oil leaks and oil level matter on boxer engines. We check for leaks and use the correct oil.'),
        ('CVT service', 'Most newer Subarus use a CVT. We check fluid condition and discuss service intervals.')], False),
    ('Suzuki', 'suzuki', AS, 'compact cars and small SUVs', ['Grand Vitara', 'SX4', 'Swift'], [
        ('Older models', 'Suzuki no longer sells cars in Canada, so most on the road are older vehicles. We check wear, rust and leaks carefully.'),
        ('Parts', 'Call first so we can confirm parts availability for your model.'),
        ('4x4 maintenance', 'Transfer case and differential fluids on 4x4 models are worth checking.')], True),
    ('Toyota', 'toyota', AS, 'reliable cars, SUVs, trucks and hybrids', ['RAV4', 'Corolla', 'Tacoma'], [
        ('Maintenance schedule', 'Toyotas last when maintenance stays on schedule. We follow the factory intervals and keep your records clear.'),
        ('Hybrid models', 'For hybrids, call first so we can confirm the service and equipment needed.'),
        ('Brakes, tires and alignment', 'Uneven tire wear often means alignment. We check it with brakes and tires.')], False),
    ('Volkswagen', 'volkswagen', EU, 'European cars and SUVs', ['Jetta', 'Tiguan', 'Atlas'], [
        ('TSI engines', 'VW turbo engines need oil that meets the VW specification and regular changes. We confirm it for your engine.'),
        ('Water pumps and coolant leaks', 'Plastic cooling parts are common leak points. We pressure-test to find the source.'),
        ('DSG transmissions', 'Dual-clutch gearboxes need scheduled fluid service. We check the interval for your car.')], False),
    ('Volvo', 'volvo', EU, 'safety-focused SUVs and wagons', ['XC60', 'XC90', 'XC40'], [
        ('Maintenance and oil', 'Volvo engines need correct-spec oil and regular changes. We follow the right specification.'),
        ('Electronics', 'Warning messages need a full scan before any parts are replaced.'),
        ('AWD and tires', 'All-wheel drive needs tires that wear evenly. We check all four at each swap.')], False),
]

GROUP_LABEL = {EU: 'European', AS: 'Asian', DO: 'Domestic'}

BRANDS = []
_rot = {EU: 0, AS: 0, DO: 0}
for name, slug, group, phrase, models, notes, call_first in B:
    if slug in REAL:
        hero, intro = REAL[slug]
    else:
        hero, intro = POOL[group][_rot[group] % len(POOL[group])]
        _rot[group] += 1
    BRANDS.append(dict(name=name, slug=slug, group=group, phrase=phrase, models=models, notes=notes, call_first=call_first,
                       hero=hero, intro_photo=intro, real_make=slug in REAL))
BY_SLUG = {b['slug']: b for b in BRANDS}
URL = {b['name']: f"/brands/{b['slug']}/" for b in BRANDS}

# Logos: monochrome brand marks uploaded as icons "brand-<slug>" – simple-icons (CC0) for most makes, car-makes-icons (MIT) for
# Buick, Genesis, Lexus and Lincoln; Dodge and GMC use the logo files already in the Media Library.
import os as _os
_HERE = _os.path.dirname(_os.path.abspath(__file__))
for _b in BRANDS:
    _b['logo_icon'] = 'brand-' + _b['slug'] if _os.path.exists(_os.path.join(_HERE, 'lucide', f"brand-{_b['slug']}.svg")) else None
    _b['logo_img'] = {'dodge': 'dodge-logo', 'gmc': 'gmc-logo'}.get(_b['slug'])
