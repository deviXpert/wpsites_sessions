from lib import *
from p_home import route_map

def fc(icon, title, text, n=None, cls=''):
    return C([RAW(f'<span><i class="fas fa-{icon}"></i></span>', 'j-ico'), RAW(f'<span aria-hidden="true" data-n="{n}"></span>', 'j-fc-n') if n else None, H(title, 'h3', 'j-h3'), T(text if text.startswith('<') else f'<p>{text}</p>')], f'j-fc j-col rv {cls}')
def ib(title, html, variant='', icon=None):
    return C([RAW(f'<span><i class="fas fa-{icon}"></i></span>', 'j-ico') if icon else None, H(title, 'h3', 'j-h3'), T(html)], f'j-ib j-col rv {variant}')
def info(*blocks): return C(list(blocks), 'j-info')
def split(media_key, els, rev=False, cls='j-white', second=None):
    media = C([IMGW(media_key, 'j-m1'), IMGW(second, 'j-m2')], 'j-media rv rv-l') if second else C([IMGW(media_key, 'j-img j-img-tall')], 'j-col rv ' + ('rv-r' if rev else 'rv-l'))
    return sec([C([media, C(els, 'j-stack j-col rv')], 'j-split' + (' j-split-rev' if rev else ''), fd='row')], cls)
def quick(text):
    import re as _re
    m = _re.search(r'\$\d+', text)
    pts = [('clock', 'Available 24/7'), ('phone-alt', 'Call or text 24/7'), ('map-marker-alt', 'Calgary &amp; area'), ('shield-alt', 'Careful, professional handling')]
    side = RAW(f'<div class="j-qa-side"><div><span class="ic"><i class="fas fa-bolt"></i></span></div><div><b>Quick answer</b><span>The short version — everything you need to know in 20 seconds.</span></div>'
               f'<a href="{TEL}"><i class="fas fa-phone-alt"></i>{PHONE}</a></div>')
    main = C([EB('In short'), T(f'<p>{text}</p>'), RAW('<div class="j-qa-pts">' + ''.join(f'<span><i class="fas fa-{i}"></i>{t}</span>' for i, t in pts) + '</div>')], 'j-qa-main j-col')
    return sec([C([side, main], 'j-qa2 rv')], 'j-paper j-sec-tight')
def chips(items, icon='map-marker-alt', big=False): return RAW(f'<div class="j-chips{" big" if big else ""}">' + ''.join(f'<span><i class="fas fa-{icon}"></i>{c}</span>' for c in items) + '</div>')
def facts(rows): return rows
def phone_link(): return f'<a href="{TEL}">{PHONE}</a>'
def link(slug, text): return f'<a href="{surl(slug)}">{text}</a>'
CR = ('Services', PAGES['services'])

NEIGH = ['Downtown', 'Beltline', 'Mission', 'Kensington', 'Marlborough', 'Falconridge', 'Saddle Ridge', 'Taradale', 'Brentwood', 'Dalhousie', 'Crowfoot', 'Tuscany', 'Seton', 'Mahogany', 'Auburn Bay', 'Douglasdale', 'Signal Hill', 'Aspen Woods', 'Glenmore', 'Evergreen']

def emergency():
    s = 'emergency-towing-calgary'; seed(s)
    hero = page_hero([CR, ('24/7 Emergency Towing', '')], f'24/7 Emergency Towing in {hl("Calgary")}',
        'Breakdowns, accidents and vehicles that are unsafe to drive — <strong>towed safely to your home, mechanic, body shop or dealership</strong>, any hour of the day.',
        [('Service', 'Emergency towing — cars, SUVs, motorcycles, light-duty trucks'), ('Hours', '24 hours a day, 7 days a week'), ('Area', 'All of Calgary + Airdrie, Chestermere, Okotoks, Cochrane'), ('Phone', phone_link())], 'redsuv')
    when = split('winter', [EB('When to call'), H(f'When Do You Need {hl("Emergency Towing?")}', 'h2'),
        P('You need an emergency tow when your vehicle cannot be driven safely or legally. Common situations in Calgary include:'),
        ul(['Engine or transmission failure on Deerfoot Trail, Stoney Trail or Glenmore Trail', 'A collision where the vehicle is not drivable', 'Overheating, fluid leaks or warning lights that tell you to stop driving',
            'A vehicle stuck in snow, ice or a ditch during winter', 'A dead battery that a jump-start cannot fix'], 'j-checks one'),
        BTNS(CALL())], second='suv_op')
    how = steps([('Call ' + PHONE, 'Tell us your location, vehicle type and what happened.'), ('Get an ETA', 'We confirm the details and an arrival estimate before dispatch.'),
                 ('We Dispatch a Truck', 'You get direct communication from our team until we arrive.'), ('Safe Loading &amp; Transport', 'Your vehicle goes to your home, mechanic, body shop or dealership.')],
                title=f'How Emergency Towing {hl("Works")}', eyebrow='Step by step', lead='From your call to safe delivery — clear, simple and fully communicated.')
    blocks = sec([head('Good to know', f'What To Do {hl("While You Wait")}'), info(
        ib('What should I do while waiting for a tow truck?', '<p>Move to a safe place if you can, turn on your hazard lights, stay out of the vehicle if you are on a busy road or highway shoulder, and keep your phone on so the driver can reach you.</p><p><strong>If anyone is injured or there is a fire risk, call 911 first.</strong></p>', 'dark wide', 'shield-alt'))], 'j-paper')
    areas = sec([C([C([EB('Coverage'), H(f'Calgary Neighbourhoods {hl("We Cover")}', 'h2'), P(f'Emergency towing across every quadrant of Calgary — and nearby Airdrie, Chestermere, Okotoks and Cochrane. <a href="{PAGES["areas"]}">View all service areas</a>.')], 'j-col'),
                     C([chips(NEIGH + ['and more'])], 'j-col')], 'j-split', fd='row')], 'j-white j-sec-tight')
    faqs = [('Is Jim Towing available 24/7 in Calgary?', 'Yes. We take emergency calls 24 hours a day, 7 days a week, including holidays.'),
            ('How fast can a tow truck arrive?', 'Arrival time depends on your location and traffic. We confirm an estimated arrival time when you call.'),
            ('Can you tow after a car accident?', 'Yes. We tow accident-damaged vehicles to a body shop, repair shop or your home. If there are injuries, call 911 first.'),
            ('Where will you take my vehicle?', 'Anywhere you choose: your home, a mechanic, a dealership or a repair shop.'),
            ('Do you tow SUVs and motorcycles?', f'Yes. We tow cars, SUVs, motorcycles and light-duty trucks. {link("flatbed-towing-calgary", "Flatbed towing")} is available for AWD and low-clearance vehicles.'),
            ('What information do you need when I call?', 'Your location, vehicle make/model, the problem, and where you want it towed.')]
    body = [hero, quick('Jim Towing Ltd. provides 24/7 emergency towing across Calgary, Alberta for breakdowns, accidents and vehicles that are unsafe to drive. You can call <a href="' + TEL + '">' + PHONE + '</a> any time — including nights, weekends and holidays — for immediate dispatch.'),
            when, how, blocks, areas, faq_section(faqs, cls='j-paper'), related(['flatbed-towing-calgary', 'roadside-assistance-calgary', 'areas']),
            cta(f'Stranded {hl("Right Now?")}', f'Call {PHONE} for immediate dispatch. A real person answers 24/7.')]
    return s, '24/7 Emergency Towing in Calgary', wrap(body), ('24/7 Emergency Towing in Calgary | Fast Dispatch | Jim Towing', 'Need an emergency tow in Calgary? Jim Towing offers 24/7 towing for breakdowns and accidents. Call 587-914-0130.')

def flatbed():
    s = 'flatbed-towing-calgary'; seed(s)
    hero = page_hero([CR, ('Flatbed Towing', '')], f'Professional Flatbed Towing in {hl("Calgary")}',
        'All four wheels off the road. <strong>Damage-conscious transport</strong> for AWD vehicles, luxury and lowered cars, motorcycles and accident-damaged vehicles — 24/7.',
        [('Service', 'Flatbed (platform) towing'), ('Best for', 'AWD/4WD, luxury, lowered cars, motorcycles, accident-damaged vehicles'), ('Hours', '24/7'), ('Phone', phone_link())], 'luxury')
    what = split('moto_night', [EB('The basics'), H(f'What Is {hl("Flatbed Towing?")}', 'h2'),
        P('Flatbed towing uses a truck with a flat, tilting platform. The vehicle is winched onto the bed and secured with straps, so <strong>no wheels roll on the road during transport</strong>. This is why it is the safest towing method for many vehicles.'),
        P("If you're unsure which method your vehicle needs, ask us — we'll recommend the right one.", 'j-note'), BTNS(CALL())])
    vs = sec([head('Compare', f'Flatbed vs. Hook-and-Chain (Wheel-Lift): {hl("Which Is Better?")}', center=True),
              RAW('<div class="j-vs rv"><div><span class="tag">Recommended</span><h3>Flatbed towing</h3><p>The better choice for most vehicles that need extra protection.</p><ul>'
                  + ''.join(f'<li><i class="fas fa-check"></i>{x}</li>' for x in ['AWD and 4WD vehicles', 'Low-clearance and luxury vehicles', 'Motorcycles', 'Vehicles with damaged wheels, axles or transmissions', 'Less wear on tires, transmission and drivetrain'])
                  + '</ul></div><div><span class="tag">Situational</span><h3>Wheel-lift towing</h3><p>Can be fine in limited cases.</p><ul>'
                  + ''.join(f'<li><i class="fas fa-minus"></i>{x}</li>' for x in ['Some front-wheel-drive vehicles', 'Short distances only', 'Puts wear on the lifted wheels', 'Not ideal for damaged or low vehicles'])
                  + '</ul></div></div>')], 'j-paper')
    need = sec([head('Who needs it', f'Which Vehicles {hl("Need a Flatbed Tow?")}'), C([
        fc('cogs', 'AWD / 4WD Vehicles', 'Towing with drive wheels on the ground can damage the drivetrain.', '01'),
        fc('gem', 'Luxury &amp; Lowered Cars', 'Low front bumpers and splitters need a low-angle bed.', '02', 'rv-d1'),
        fc('motorcycle', 'Motorcycles', 'Secured upright with proper tie-downs.', '03', 'rv-d2'),
        fc('car-crash', 'Accident-Damaged Vehicles', 'No further stress on damaged parts.', '04'),
        fc('ban', 'Non-Running or Non-Rolling', 'Loaded safely onto the bed by winch.', '05', 'rv-d1'),
        C([H('Not sure?', 'h3', 'j-h3'), P('Tell us your vehicle and situation — we\'ll recommend the right method before we dispatch.'), BTNS(BTN(f'Call {PHONE}', TEL, 'j-btn-dark j-btn-sm'))], 'j-ib red j-col rv rv-d2')], 'j-fgrid j-cols3')], 'j-white')
    protect = split('lift', [EB('Our process'), H(f'How We {hl("Protect Your Vehicle")}', 'h2'),
        ul(['Professional flatbed equipment and winching', 'Wheel straps and safe tie-down methods', 'Careful loading angle for low vehicles', 'Inspection of loading points before we move your car'], 'j-checks one')], rev=True, cls='j-paper')
    faqs = [('Is flatbed towing safer for my car?', 'For most vehicles, yes. All four wheels stay off the road, so there is less wear on tires, transmission and drivetrain.'),
            ('Can you flatbed tow a motorcycle?', 'Yes. We secure motorcycles with proper tie-downs for safe transport.'),
            ('Should I use a flatbed for an AWD vehicle?', 'Yes. AWD and 4WD vehicles are best moved on a flatbed to avoid drivetrain damage.'),
            ("Can you tow a car that won't start or roll?", 'Yes. We winch non-running vehicles onto the flatbed.'),
            ('Do you offer flatbed towing at night?', 'Yes — 24/7, including weekends and holidays.'),
            ('Can you move my vehicle to a dealership or body shop?', 'Yes, to any destination you choose.')]
    body = [hero, quick(f'Flatbed towing carries your whole vehicle on a flat platform with all four wheels off the road. Jim Towing Ltd. offers 24/7 flatbed towing in Calgary for AWD vehicles, luxury and lowered cars, motorcycles and accident-damaged vehicles. Call <a href="{TEL}">{PHONE}</a>.'),
            what, vs, need, protect, gallery(['luxury', 'moto_night', 'moto', 'dealer', 'construction', 'lift', 'equip', 'downtown'], 'j-dark j-grain', 'Flatbed Jobs ' + hl('We\'ve Handled')),
            faq_section(faqs, cls='j-white'), related(['emergency-towing-calgary', 'long-distance-towing-alberta']),
            cta(f'Protect {hl("Your Vehicle.")}', f'Call {PHONE} for flatbed towing in Calgary — careful loading and secure tie-downs, every time.')]
    return s, 'Professional Flatbed Towing in Calgary', wrap(body), ('Flatbed Towing Calgary | AWD, Luxury & Motorcycle | Jim Towing', 'Safe flatbed towing in Calgary for AWD, luxury, lowered cars and motorcycles. Damage-free transport, 24/7. Call 587-914-0130.')

def roadside():
    s = 'roadside-assistance-calgary'; seed(s)
    h4 = lambda t: f'<h4 class="j-h4">{t}</h4>'
    li = lambda items: '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
    hero = page_hero([CR, ('Roadside Assistance', '')], f'24/7 Emergency Roadside Assistance in {hl("Calgary")}',
        'A dead battery, flat tire, empty fuel tank or locked car can interrupt your journey anywhere in Calgary. <strong>Jim Towing Ltd. provides 24/7 roadside assistance at your location.</strong>',
        [('Services', 'Jump-start, flat tire change, fuel delivery, lockout'), ('Hours', '24 hours a day, 7 days a week'), ('Area', 'Calgary + surrounding communities'), ('Phone', phone_link())], 'job_cones')
    intro = split('job_snow_suv', [EB('Roadside help'), H(f'Help Wherever Your Vehicle {hl("Stops")}', 'h2'),
        P('A vehicle problem can happen anywhere, whether you are leaving home in the morning, travelling to work, driving through downtown Calgary or returning home late at night.'),
        P(f'Jim Towing Ltd. provides 24/7 roadside assistance in Calgary, helping drivers deal with common vehicle problems at their location. Our roadside services include battery jump-starts, flat tire changes, emergency fuel delivery and vehicle lockout assistance. We help drivers understand their options and determine whether the issue can be handled roadside or requires professional vehicle transportation.'),
        P(f'If your vehicle is giving you trouble, call <a href="{TEL}">{PHONE}</a> to speak with our team and arrange roadside assistance.', 'j-note'),
        P('<strong>Available 24 hours a day, 7 days a week</strong> | Calgary and surrounding communities'), BTNS(CALL())], cls='j-white')
    inc_head = sec([head("What's included", f'What Is Included in Our {hl("Roadside Assistance Services?")}',
        'Roadside assistance is designed to help when a vehicle becomes temporarily unusable because of a common problem that may not require a visit to a repair shop. The appropriate solution depends on the condition of the vehicle, the type of problem and whether the work can be completed safely at its current location. Jim Towing offers the following roadside assistance services for Calgary drivers.'),
        C([fc('car-battery', 'Battery Jump-Start', '<p>Boost for weak or discharged batteries.</p>', '01'),
           fc('life-ring', 'Flat Tire Change', '<p>Spare installed where it is safe to do so.</p>', '02', 'rv-d1'),
           fc('gas-pump', 'Emergency Fuel Delivery', '<p>Fuel brought to your location.</p>', '03', 'rv-d2'),
           fc('key', 'Car Lockout Assistance', '<p>Help regaining access to your vehicle.</p>', '04', 'rv-d3')], 'j-fgrid j-cols4')], 'j-paper j-sec-tight')
    battery = split('job_night_pickup', [EB('Service 01'), H('1. Battery Boost and Jump-Start Service in Calgary', 'h3', 'j-h2'),
        P("A vehicle that will not start because of a weak or discharged battery can leave you stranded in a parking lot, driveway, workplace or roadside location. Battery problems are particularly common during Calgary's colder months, when low temperatures can affect battery performance."),
        P('A battery jump-start provides temporary assistance by supplying the electrical power needed to start a vehicle when its battery has insufficient charge.'),
        T(h4('Common signs of a weak or discharged battery') + li(['The engine turns slowly or struggles when starting.', 'You hear clicking sounds when turning the ignition.', 'Interior lights or headlights appear unusually dim.', 'Dashboard lights flicker or fail to turn on.', 'The vehicle does not respond when you press the start button.']), 'j-checks'),
        P('Our team can attend your location with professional boost equipment and assess whether a jump-start is an appropriate solution.'),
        P('It is important to understand that a successful jump-start does not necessarily mean the battery is healthy. An ageing battery, faulty alternator, damaged electrical connection or another charging-system problem may cause the same issue to return. If your vehicle starts after receiving a boost, consider having the battery and charging system tested by an automotive professional.', 'j-note'),
        P(f'Learn more about our {link("battery-jump-start-calgary", "Battery Jump-Start Service in Calgary")}.')], cls='j-white')
    tire = split('job_sedan', [EB('Service 02'), H('2. Flat Tire Change and Roadside Tire Assistance', 'h3', 'j-h2'),
        P('A flat tire can happen because of a nail, sharp road debris, a damaged tire valve, a puncture or a sudden loss of tire pressure. Driving on a flat tire can damage the wheel and make the vehicle difficult to control. Jim Towing provides roadside flat tire change assistance for drivers who need help getting their vehicles back on the road.'),
        T(h4('When should you request roadside tire assistance?') + li(['Your tire has lost pressure and the vehicle cannot be driven safely.', 'You notice a puncture or visible tire damage.', 'Your vehicle has a flat tire in a parking area or roadside location.', 'You have a usable spare tire but cannot safely install it yourself.']), 'j-checks'),
        P('Where a suitable spare tire is available and the location allows the work to be performed safely, assistance may involve removing the damaged wheel and installing the spare. Before requesting service, check whether your vehicle has a spare tire, wheel lock key and the necessary equipment. Some modern vehicles come with a tire repair kit instead of a traditional spare.'),
        T(h4('What if you do not have a spare tire?') + f'<p>A spare is necessary for a conventional roadside wheel replacement. If one is unavailable, the tire is severely damaged or the wheel itself is affected, driving further may not be safe. In that situation, {link("emergency-towing-calgary", "emergency towing in Calgary")} may be the more appropriate option.</p>'),
        P('<strong>Never attempt to change a tire beside moving traffic or on an unstable surface.</strong>', 'j-note')], rev=True, cls='j-paper')
    fuel = split('job_pickup', [EB('Service 03'), H('3. Emergency Fuel Delivery in Calgary', 'h3', 'j-h2'),
        P('Running out of fuel can happen when travelling through unfamiliar areas, dealing with unexpected traffic delays or misjudging the remaining fuel in your tank. If your vehicle stops because the fuel tank is empty, moving it to the nearest gas station may not be practical or safe. Jim Towing offers emergency fuel delivery in Calgary, bringing fuel directly to your location.'),
        T(h4('How does emergency fuel delivery work?') + '<ol>' + ''.join(f'<li>{x}</li>' for x in ['Contact our team and explain that your vehicle has run out of fuel.', 'Provide your exact location, including the road name, nearby intersection, exit or recognizable landmark.', "Confirm your vehicle's fuel requirements so the correct type can be arranged.", 'Our team coordinates the delivery to an accessible and safe location.', 'Once the fuel is added, the vehicle can be restarted if no additional mechanical issue is present.']) + '</ol>', 'j-ol'),
        P('Fuel delivery is intended to provide enough fuel to help you reach a nearby gas station, rather than replace a complete refuelling stop.'),
        T(h4('What should you do if your car runs out of gas on a highway?') + '<p>Turn on your hazard lights and move the vehicle away from moving traffic if it can be done safely. Avoid walking along a busy highway to find a gas station. If you are in immediate danger, contact emergency services.</p>'),
        P(f'For fuel assistance, visit our dedicated {link("emergency-fuel-delivery-calgary", "Emergency Fuel Delivery Calgary")} service page.')], cls='j-white')
    lock = split('job_black_suv', [EB('Service 04'), H('4. Car Lockout Assistance in Calgary', 'h3', 'j-h2'),
        P('Locking your keys inside your vehicle can happen while shopping, at work, at home or when making a quick stop. It can be particularly stressful when the vehicle is running, the weather is extremely cold or you need to get somewhere urgently. Jim Towing provides vehicle lockout assistance to help drivers regain access to their locked vehicles.'),
        T(h4('Common situations that may require car lockout help') + li(["Keys left on the driver's or passenger's seat.", 'The vehicle locks automatically while the keys remain inside.', 'A key is accidentally left in the trunk.', "The vehicle's remote or keyless entry system stops responding.", 'The key fob battery is no longer functioning.']), 'j-checks'),
        P('Modern vehicles use different locking systems, so the appropriate unlocking method depends on the make, model and security features of the vehicle. Our team can assess the situation and use an appropriate method to help regain access without relying on forced entry.'),
        P("When requesting assistance, provide your vehicle's make, model and approximate year. You may also be asked to confirm that you are authorized to access the vehicle."),
        P('<strong>If a child, vulnerable person or pet is locked inside a vehicle and is at immediate risk, contact 911</strong> rather than waiting for routine roadside assistance.', 'j-note')], rev=True, cls='j-paper')
    rows = [('Discharged battery', 'Battery jump-start'), ('Flat tire with a usable spare', 'Flat tire change'), ('Empty fuel tank', 'Emergency fuel delivery'), ('Keys locked inside the vehicle', 'Car lockout assistance'),
            ('Engine overheating', 'Stop driving and arrange professional assessment or towing'), ('Major engine or transmission failure', 'Emergency towing'), ('Damaged axle or wheel assembly', 'Towing'), ('Vehicle damaged in a collision', 'Towing and appropriate emergency response')]
    table = '<div class="j-tbl-w rv"><table class="j-tbl"><thead><tr><th scope="col">Vehicle problem</th><th scope="col">Recommended assistance</th></tr></thead><tbody>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows) + '</tbody></table></div>'
    vs = sec([head('Roadside or tow?', f'Roadside Assistance or Towing: {hl("Which Service Do You Need?")}',
        'Not every vehicle breakdown requires a tow truck. Some problems can be addressed at the location, while others involve mechanical damage that makes driving unsafe. Understanding the difference can help you request the appropriate service and avoid unnecessary vehicle movement.'),
        RAW(table),
        P('For example, if your vehicle starts normally after a battery boost and has no other warning signs, you may be able to continue your journey. However, if the engine continues to malfunction, there is a fluid leak or the vehicle makes unusual mechanical noises, a jump-start will not resolve the underlying issue.'),
        P('Our team can help assess whether roadside assistance is suitable or whether your vehicle should be transported instead.'),
        P(f'For vehicles that cannot be driven safely, explore our {link("emergency-towing-calgary", "24/7 Emergency Towing Service in Calgary")}.'),
        BTNS(BTN('Emergency towing', surl('emergency-towing-calgary'), 'j-btn-dark', 'arrow-right', True), CALL('j-btn-line'))], 'j-white')
    how = steps([('Call Our 24/7 Dispatch Team', f'Contact Jim Towing at {PHONE}. Explain what happened and whether you need a battery boost, tire change, fuel delivery or lockout assistance.'),
                 ('Share Your Exact Location', 'Street address or nearby intersection, highway name and exit number, parking lot or business name, direction of travel and a nearby landmark. Accurate location information helps our team coordinate the service more effectively.'),
                 ('Provide Your Vehicle Details', "Share the vehicle's make, model and approximate year, where it is parked (driveway, underground parkade, commercial lot or roadside) and any access restrictions such as a low-clearance parkade or limited working space."),
                 ('Confirm the Service and Arrival Estimate', 'Our team will review the information, confirm the appropriate assistance and provide an estimated arrival time based on your location and current conditions.'),
                 ('Receive Assistance at Your Location', 'Once the service provider reaches your vehicle, the situation can be assessed and the appropriate roadside solution carried out where conditions allow. If the vehicle cannot be made safe to drive, towing may be recommended instead.')],
                title=f'How to Request Roadside Assistance from {hl("Jim Towing")}', eyebrow='Step by step', lead='When your vehicle stops working, knowing what information to provide can make the service coordination process easier.')
    always = split('job_winter_night', [EB('Any hour'), H(f'24/7 Roadside Assistance for {hl("Calgary Drivers")}', 'h2'),
        P('Vehicle problems do not follow a convenient schedule. A dead battery before an early shift, a flat tire after work or an empty fuel tank late at night can affect your plans regardless of the time.'),
        P('Jim Towing accepts roadside assistance calls 24 hours a day, seven days a week, including weekends and holidays. Our service is intended for drivers who need assistance at different locations throughout Calgary, including residential neighbourhoods, workplaces, commercial parking areas and accessible roadside locations.'),
        P('Whether you are dealing with a starting problem or need help accessing your locked vehicle, you can contact our dispatch team to discuss the situation.'),
        P(f'Call <a href="{TEL}">{PHONE}</a> whenever you need roadside assistance in Calgary.', 'j-note'), BTNS(CALL())], cls='j-white')
    quads = [('Central Calgary', 'Downtown, Beltline, Mission and Kensington'), ('Northeast Calgary', 'Marlborough, Falconridge, Saddle Ridge and Taradale'), ('Northwest Calgary', 'Brentwood, Dalhousie, Crowfoot and Tuscany'),
             ('Southeast Calgary', 'Seton, Mahogany, Auburn Bay and Douglasdale'), ('Southwest Calgary', 'Signal Hill, Aspen Woods, Glenmore and Evergreen')]
    areas = sec([head('Service areas', f'Roadside Assistance Across Calgary and {hl("Nearby Communities")}', 'Jim Towing provides roadside assistance across Calgary, covering residential, commercial and roadside locations throughout the city. Our commonly served areas include:'),
        T(li([f'<strong>{q}:</strong> {n}.' for q, n in quads]), 'j-checks'),
        P('We also serve nearby communities, including Airdrie, Chestermere, Cochrane and Okotoks, subject to dispatch availability and service location. If your neighbourhood is not listed, contact us directly to confirm whether assistance can be arranged.'),
        chips(['Airdrie', 'Chestermere', 'Cochrane', 'Okotoks']),
        P(f'<a href="{PAGES["areas"]}">Explore our complete Calgary and surrounding service areas</a>.')], 'j-paper')
    wait = sec([head('Stay safe', f'What Should You Do While Waiting for {hl("Roadside Assistance?")}', 'Your safety should always come before getting your vehicle running again. A breakdown in a parking lot is different from one on a busy highway, so your response should depend on the surroundings. Consider these precautions while waiting for help:'), C([
        fc('road', 'Move Away From Moving Traffic', 'If your vehicle can be moved safely, position it away from active traffic lanes. Do not attempt to drive a vehicle with serious mechanical or tire damage.', None),
        fc('exclamation-triangle', 'Turn On Hazard Lights', 'Use your hazard lights when your vehicle is stopped in a location where other motorists need to see it.', None, 'rv-d1'),
        fc('shield-alt', 'Choose a Safe Waiting Location', 'On a busy road, remain away from traffic and use a safe location behind a barrier where one is available. Avoid standing between vehicles or beside the traffic-facing side of your car.', None, 'rv-d2'),
        fc('mobile-alt', 'Share Accurate Location Details', 'Keep your phone accessible and respond if the dispatch team needs additional directions.', None),
        fc('ban', 'Do Not Attempt Unsafe Repairs', 'Avoid working beneath a vehicle supported only by a jack, handling damaged electrical components or attempting repairs in moving traffic.', None, 'rv-d1')], 'j-fgrid j-cols3')], 'j-white')
    rules = sec([head('Alberta rules', f'Important Roadside Safety Rules in {hl("Alberta")}', 'Alberta has specific rules designed to protect roadside workers, including tow truck operators.'),
        P('When approaching a stopped roadside vehicle with flashing lights activated, motorists must move into the far lane when it is safe to do so. If moving over is not safe, drivers must slow down to 60 km/h or the posted speed limit, whichever is lower. These requirements apply to stopped tow trucks and other protected roadside vehicles.'),
        P('Read the official Government of Alberta <a href="https://www.alberta.ca/roadside-worker-safety" target="_blank" rel="noopener">Roadside Worker Safety guidelines</a> before travelling.'),
        P('For changing road conditions, closures, traffic delays and weather-related travel information, drivers can also consult <a href="https://511.alberta.ca/" target="_blank" rel="noopener">511 Alberta</a>, the Government of Alberta\'s official traveller information service.')], 'j-dark j-grain')
    why = sec([head('Why Jim Towing', f'Why Choose Jim Towing for Roadside Assistance in {hl("Calgary?")}', 'When your vehicle becomes unusable, you need clear communication and a practical solution rather than unnecessary delays or confusion. Jim Towing focuses on providing accessible roadside support for common vehicle problems.'), C([
        fc('clock', '24/7 Service Availability', 'Our dispatch team accepts calls throughout the day and night, including weekends and holidays. You can contact us when a vehicle problem interrupts your plans outside regular business hours.', None),
        fc('tools', 'Multiple Roadside Services', 'From battery jump-starts and flat tire changes to fuel delivery and lockout assistance, we handle several common situations through one roadside assistance service.', None, 'rv-d1'),
        fc('map-marked-alt', 'Local Calgary Coverage', 'We serve Calgary neighbourhoods and nearby communities, allowing drivers to contact one team for assistance across different parts of the area.', None, 'rv-d2'),
        fc('headset', 'Clear Service Coordination', 'Providing accurate vehicle and location information helps our team understand the problem and coordinate the appropriate service.', None),
        fc('thumbs-up', 'Practical Recommendations', 'Not every problem can be resolved beside the road. If a vehicle has significant mechanical damage or cannot be operated safely, towing may be the more suitable solution. Our aim is to help you understand the available options and choose the appropriate assistance for your situation.', None, 'rv-d1')], 'j-fgrid j-cols3')], 'j-paper')
    gal = gallery(['job_cones', 'job_snow_suv', 'job_pickup', 'job_accident', 'job_black_suv', 'job_sedan', 'job_night_pickup', 'job_winter_night'], title=f'Recent Jobs Across {hl("Calgary")}', lead='Real calls from our team — roadside stops, flatbed transport, accident recovery and late-night winter tows across Calgary.')
    faqs = [('Does Jim Towing provide 24/7 roadside assistance in Calgary?', f'Yes. Jim Towing accepts roadside assistance calls 24 hours a day, seven days a week, including weekends and holidays. Call {phone_link()} to explain your vehicle problem and arrange service.'),
            ('What types of roadside assistance can I request?', "You can request battery jump-starts, flat tire changes, emergency fuel delivery and vehicle lockout assistance. The appropriate service depends on your vehicle's condition and the problem you are experiencing."),
            ('How much does roadside assistance cost in Calgary?', f'The cost depends on the type of service, your location, vehicle requirements and the work involved. Contact Jim Towing at {phone_link()} to discuss your situation and confirm the applicable service charges before arranging assistance.'),
            ('How long does it take for roadside assistance to arrive?', 'Arrival times vary according to your location, traffic conditions, weather and current service demand. Contact our dispatch team for an estimated arrival time based on your circumstances.'),
            ('Can you jump-start my car if the battery is completely dead?', 'A jump-start may help when a battery is discharged but otherwise capable of accepting a charge. However, a battery that has failed internally or a vehicle with an alternator or starter problem may require additional diagnosis or repair.'),
            ('Can you change a tire if I do not have a spare?', 'A conventional roadside tire change requires a suitable spare tire and the necessary vehicle equipment. If you do not have a spare, we can discuss whether towing to a tire shop is a more suitable option.'),
            ('Can I request fuel delivery if my car runs out of gas on the highway?', 'Yes, roadside fuel delivery can be arranged for accessible and safe locations in Calgary and nearby areas. Provide your exact location and vehicle fuel requirements when calling. If you are in immediate danger, contact 911 first.'),
            ('Can you unlock my car if the keys are inside?', "Yes. Jim Towing offers vehicle lockout assistance. The available method depends on your vehicle's locking system, and you may need to verify that you are authorized to access it."),
            ('Do I need a roadside assistance membership?', 'No membership is required to contact Jim Towing for assistance. Call our team to discuss the service you need and confirm the applicable charges.'),
            ('What if my vehicle still does not work after roadside assistance?', f'If a jump-start does not resolve the starting problem, or if the vehicle has mechanical damage, it may require professional diagnosis or transportation to a repair facility. Jim Towing also offers {link("emergency-towing-calgary", "emergency towing in Calgary")}.'),
            ('Do you provide roadside assistance in Airdrie, Chestermere and Cochrane?', 'Jim Towing serves Calgary and nearby communities, including Airdrie, Chestermere, Cochrane and Okotoks. Contact the team to confirm availability for your exact location.'),
            ('What information should I provide when requesting roadside assistance?', 'Provide your exact location, vehicle make and model, the type of problem and any important access details. For fuel delivery, specify the required fuel type. For a tire change, mention whether a spare is available.')]
    body = [hero, intro, inc_head, battery, tire, fuel, lock, vs, how, always, areas, wait, rules, why, gal,
            faq_section(faqs, title=f'Frequently Asked Questions About Roadside Assistance in {hl("Calgary")}', cls='j-white'),
            related(['battery-jump-start-calgary', 'emergency-fuel-delivery-calgary', 'emergency-towing-calgary']),
            cta(f'Need 24/7 Roadside Assistance in {hl("Calgary?")}', 'A vehicle problem should not leave you wondering where to turn for help. Whether you need a battery boost, a flat tire change, emergency fuel delivery or vehicle lockout assistance, Jim Towing is available to discuss your situation and arrange roadside support. Call our team to explain what happened, share your location and find out which service is appropriate for your vehicle.')]
    return s, '24/7 Emergency Roadside Assistance in Calgary', wrap(body), ('24/7 Roadside Assistance in Calgary | Jim Towing', '24/7 roadside assistance in Calgary: battery jump-starts, flat tire changes, emergency fuel delivery and car lockouts. Call Jim Towing at 587-914-0130.')

def longdist():
    s = 'long-distance-towing-alberta'; seed(s)
    hero = page_hero([CR, ('Long-Distance Transport', '')], f'Long-Distance Vehicle Transport &amp; Towing {hl("Across Alberta")}',
        'From Calgary to Airdrie, Chestermere, Okotoks, Cochrane, Red Deer, Edmonton and beyond — <strong>secure transport with flatbed available</strong>.',
        [('Service', 'Long-distance towing / vehicle transport'), ('Popular routes', 'Calgary to Airdrie, Red Deer, Edmonton, Okotoks, Cochrane, Chestermere'), ('Method', 'Flatbed available'), ('Phone', phone_link())], 'longdist')
    when = split('heavy_night', [EB('Common reasons'), H(f'When Do People Need {hl("Long-Distance Towing?")}', 'h2'),
        ul(['Moving a vehicle after relocating within Alberta', 'Taking a non-running vehicle to a specialist shop or dealership', 'Transporting a vehicle after an accident to a preferred body shop',
            'Moving a purchased or sold vehicle (private sale, auction)', 'A breakdown far from Calgary that needs a ride home'], 'j-checks one'), BTNS(CALL())])
    routes = [('Calgary → Airdrie / Chestermere / Cochrane / Okotoks', 'Short regional runs.'), ('Calgary → Red Deer', 'About 150 km along Highway 2.'),
              ('Calgary → Edmonton', 'About 300 km along Highway 2.'), ('Other Alberta destinations', 'On request — ask us about your destination.')]
    rl = ''.join(f'<div class="j-route-i"><i class="fas fa-route"></i><div><b>{a}</b><span>{b}</span></div></div>' for a, b in routes)
    pop = sec([C([C([EB('Popular routes'), H(f'Where We {hl("Transport Vehicles")}', 'h2'), RAW(f'<div class="j-routes">{rl}</div>'),
                     P(f'Most popular routes run along Highway 2 — but we cover communities across Alberta. <a href="{PAGES["areas"]}">See service areas</a>.')], 'j-stack j-col rv rv-l'),
                   C([RAW(route_map())], 'j-col rv rv-r')], 'j-split', fd='row')], 'j-paper')
    quote = sec([info(
        ib('How to book fast', '<p>Have these ready when you call:</p>' + '<ul class="j-mini">' + ''.join(f'<li>{x}</li>' for x in ['Pickup address', 'Destination', 'Vehicle make, model and year', 'Whether it runs', 'Your preferred timing']) + '</ul>', 'wide', 'clipboard-list'))], 'j-white')
    faqs = [('Can you tow my car from Calgary to Edmonton?', 'Yes. We provide long-distance towing between Calgary and Edmonton. Call to book.'),
            ('Do you offer flatbed for long distances?', f'Yes — {link("flatbed-towing-calgary", "flatbed transport")} is recommended for AWD, luxury and non-running vehicles.'),
            ('How long does the trip take?', 'It depends on distance, weather and traffic. We give an estimate when you book.'),
            ('Can you tow a non-running vehicle?', 'Yes, we load it on a flatbed.'),
            ('Do you tow to places other than Alberta cities?', 'We cover communities across Alberta. Call us to confirm your route.'),
            ('Can I schedule a transport in advance?', f'Yes. Call {PHONE} to plan a pickup time.')]
    body = [hero, quick(f'Jim Towing Ltd. provides long-distance towing and vehicle transport from Calgary to cities across Alberta, including Airdrie, Chestermere, Okotoks, Cochrane, Red Deer and Edmonton. Call <a href="{TEL}">{PHONE}</a> to book.'),
            when, pop, quote, faq_section(faqs, cls='j-paper'), related(['flatbed-towing-calgary', 'areas']),
            cta(f'Moving a Vehicle {hl("Across Alberta?")}', f'Call {PHONE} to plan your long-distance vehicle transport across Alberta.')]
    return s, 'Long-Distance Vehicle Transport & Towing Across Alberta', wrap(body), ('Long-Distance Towing from Calgary | Edmonton, Red Deer | Jim Towing', 'Secure long-distance towing from Calgary to Airdrie, Red Deer, Edmonton and across Alberta. Affordable, safe vehicle transport. Call 587-914-0130.')

def jump():
    s = 'battery-jump-start-calgary'; seed(s)
    hero = page_hero([CR, ('Battery Jump-Start', '')], f'Battery Jump-Start Service in {hl("Calgary")}',
        'Dead battery at home, at work, in a parking lot or at the roadside? <strong>We come to you 24/7</strong> with professional boost equipment.',
        [('Service', 'Mobile battery jump-start'), ('Hours', '24/7'), ('Where', 'Home, work, parking lots, roadside in Calgary'), ('Phone', phone_link())], 'dusk')
    signs = sec([head('Warning signs', f'How Do I Know My {hl("Battery Is Dead?")}'), C([
        fc('volume-up', 'Clicking, No Crank', 'The engine clicks but does not turn over.', '01'),
        fc('lightbulb', 'Dim Lights', 'Headlights or interior lights are dim.', '02', 'rv-d1'),
        fc('tachometer-alt', 'Flickering Dash', 'Dashboard lights flicker or stay off.', '03', 'rv-d2'),
        fc('key', 'Nothing Happens', 'Nothing happens when you turn the key or press start.', '04', 'rv-d3')], 'j-fgrid j-cols4')], 'j-white')
    how = steps([('Confirm by Phone', 'We check your location and confirm the issue by phone.'), ('Technician Arrives', 'A technician arrives with professional jump equipment.'),
                 ('Safe Connection', 'We connect it safely to avoid electrical damage.'), ('Start &amp; Advise', "We start your vehicle and advise you to drive for a while so the battery can charge. If it won't start, we offer a tow to a shop.")],
                title=f'What Happens During a {hl("Jump-Start?")}', eyebrow='The process', light=True)
    winter = split('winter', [EB('Calgary winters'), H(f'Why Do Batteries Die More in {hl("Calgary Winters?")}', 'h2'),
        P('Cold weather slows the chemical reaction inside a battery and makes the engine harder to turn over. Older batteries are more likely to fail in extreme cold.'),
        P('Short trips, leaving lights on and a failing alternator also drain batteries.'),
        P('Tip: have your battery tested before winter sets in.', 'j-note')], rev=True, cls='j-white')
    after = sec([info(
        ib('After the jump: what next?', '<p>Drive for at least <strong>20–30 minutes</strong> if possible, and have the battery and alternator tested soon. If it dies again, the battery or charging system likely needs replacement.</p>', 'dark', 'road'),
        ib('Can a jump-start damage my car?', '<p>Done properly, no. Modern vehicles have sensitive electronics, so professional equipment and the correct connection order matter — a good reason to call a trained technician.</p>', '', 'microchip'))], 'j-paper')
    faqs = [('How long does a jump-start take?', 'The jump itself usually takes only a few minutes once we arrive.'),
            ("What if my car still won't start?", f'It may need a new battery, starter or alternator. We can {link("emergency-towing-calgary", "tow it to your mechanic")}.'),
            ('Do you do jump-starts in underground parkades?', 'Often yes, depending on access. Tell us the location when you call.'),
            ('Is this available at night and on weekends?', 'Yes, 24/7.')]
    body = [hero, quick(f'If your car battery is dead in Calgary, Jim Towing Ltd. can come to your location 24/7 and jump-start your vehicle safely. If the vehicle still will not start, we can tow it to a repair shop. Call <a href="{TEL}">{PHONE}</a>.'),
            signs, how, winter, after, faq_section(faqs, cls='j-white'), related(['roadside-assistance-calgary', 'emergency-towing-calgary', 'emergency-fuel-delivery-calgary']),
            cta(f'Dead {hl("Battery?")}', f'Call {PHONE} now — we come to you with professional boost equipment, day or night.')]
    return s, 'Battery Jump-Start Service in Calgary', wrap(body), ('Battery Jump-Start Calgary | Dead Battery Help 24/7 | Jim Towing', 'Dead battery in Calgary? Jim Towing offers fast, safe 24/7 jump-start service at your location. Call 587-914-0130.')

def fuel():
    s = 'emergency-fuel-delivery-calgary'; seed(s)
    hero = page_hero([CR, ('Emergency Fuel Delivery', '')], f'Emergency Fuel Delivery in {hl("Calgary")}',
        'Ran out of gas? We deliver emergency fuel to your location, 24/7 — <strong>enough to get you to the nearest station</strong>.',
        [('Service', 'Emergency fuel delivery'), ('Hours', '24/7'), ('Where', 'Anywhere in Calgary and nearby communities'), ('Phone', phone_link())], 'night_sedan')
    what = steps([('Hazards On', 'Turn on hazard lights and move to the shoulder or a safe spot if the car still rolls.'), ('Stay Clear of Traffic', 'Stand behind a barrier if possible. Do not walk along highways or Stoney Trail.'),
                  ('Call ' + PHONE, 'Give your exact location — cross streets, exit number or a landmark.'), ('We Bring Fuel', 'We bring fuel and get you moving again.')],
                 title=f'What Should I Do If I {hl("Run Out of Gas?")}', eyebrow='Stay safe', light=True)
    blocks = sec([info(
        ib('How much fuel do you deliver?', '<p>Enough to reach the nearest gas station safely — not a full tank. Fill up right after.</p>', '', 'gas-pump'),
        ib('Why is it unsafe to wait on the shoulder?', '<p>Highway shoulders are dangerous, especially at night, in snow or in low visibility. A fast fuel delivery gets you off the roadside sooner.</p>', 'dark', 'exclamation-triangle'))], 'j-white')
    tips = split('heavy_night', [EB('Prevention'), H(f'Tips to Avoid Running Out of Fuel {hl("in Calgary")}', 'h2'),
        ul(['Refuel at a quarter tank, especially in winter.', 'Do not rely on the "distance to empty" number in extreme cold.', 'Watch for long gaps between stations on highways outside the city.'], 'j-checks one'),
        BTNS(CALL())], cls='j-paper')
    faqs = [('How fast can fuel arrive?', 'Arrival depends on your location and traffic. We provide an estimate when you call.'),
            ('Will fuel delivery fix my car?', f'If it only ran out of fuel, yes. Sometimes a car needs to be primed or restarted a few times. If it still will not start, we can {link("emergency-towing-calgary", "tow it")}.'),
            ('Is fuel delivery available at night?', 'Yes, 24/7.'),
            ('Can you deliver fuel on the highway?', 'Yes, to safe roadside locations in Calgary and nearby areas. Call 911 if you are in immediate danger.')]
    body = [hero, quick(f'If you run out of gas in Calgary, Jim Towing Ltd. delivers emergency fuel directly to your location, 24/7. We bring enough fuel to get you to the nearest station. Call <a href="{TEL}">{PHONE}</a> for dispatch.'),
            what, blocks, tips, faq_section(faqs, cls='j-white'), related(['roadside-assistance-calgary', 'battery-jump-start-calgary', 'emergency-towing-calgary']),
            cta(f'Out of {hl("Gas?")}', f'Call {PHONE} now — fuel delivered to your location anywhere in Calgary, day or night.')]
    return s, 'Emergency Fuel Delivery in Calgary', wrap(body), ('Emergency Fuel Delivery Calgary | Out of Gas? | Jim Towing', 'Ran out of gas in Calgary? Jim Towing delivers emergency fuel to your location 24/7 so you can reach the station. Call 587-914-0130.')

def build_all():
    for f in (emergency, flatbed, roadside, longdist, jump, fuel):
        s, title, data, seo = f()
        yield s, title, data, seo
