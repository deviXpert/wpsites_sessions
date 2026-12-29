"""Swap stock / AI images for real KTC job photos in Elementor data (client: "use real client images on whole site").

REPLACE: stock media id -> real KTC media id (picked by subject).
REMOVE_FROM_GALLERY: stock photos dropped from image carousels.
"""
import json

REPLACE = {
    317: 3756,   # stock worker securing a car      -> KTC flatbed deck with tie-down straps
    354: 975,    # stock muddy jeep (winch-out)     -> KTC recovery in snow
    1420: 963,   # stock engine fire                -> damaged sedan on KTC impound flatbed
    1424: 1300,  # stock "two men at a car" (lockout) -> KTC flatbed truck
    1483: 3773,  # stock engine bay (battery)       -> KTC truck with "Battery Boost" on its side
    1489: 963,   # stock aerial crash               -> damaged sedan on KTC impound flatbed
    1499: 3770,  # stock wheel-lift lorry           -> KTC wheel-lift hooking up a car
    1527: 3747,  # stock car transporter            -> SUV loaded on KTC flatbed
    1536: 3761,  # stock man changing a tire        -> KTC wheel-lift truck at a Calgary business
    1550: 5198,  # AI night tow                     -> KTC evening tow
    1715: 3768,  # AI dark parkade                  -> KTC wheel-lift moving a car out of a lot
    1719: 941,   # AI "24/7 towing" night truck     -> KTC loading a van at night
    4623: 3770,  # AI parkade truck                 -> KTC wheel-lift hooking up a car
}
REMOVE_FROM_GALLERY = {1409, 1417}   # stock "car breakdown" and "fire truck crash"


def load_urls(wp):
    ids = set(REPLACE.values())
    return {i: wp.get(f"wp/v2/media/{i}?_fields=source_url")["source_url"] for i in ids}


def apply(data, urls):
    """Walk Elementor data in place. Returns the number of changes."""
    n = 0
    def walk(o):
        nonlocal n
        if isinstance(o, dict):
            i = o.get("id")
            if "url" in o and isinstance(i, (int, str)) and str(i).isdigit() and int(i) in REPLACE:
                new = REPLACE[int(i)]
                o["id"], o["url"] = new, urls[new]
                o.pop("alt", None)          # the media library alt text of the new photo is used
                n += 1
            for k, v in list(o.items()):
                if k == "carousel" and isinstance(v, list):
                    keep = [x for x in v if not (str(x.get("id", "")).isdigit() and int(x["id"]) in REMOVE_FROM_GALLERY)]
                    n += len(v) - len(keep)
                    o[k] = v = keep
                walk(v)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(data)
    return n
