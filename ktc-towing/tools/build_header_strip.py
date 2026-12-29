"""Put the trust strip (built_trust_strip.json + trust_strip.css) at the very top of the header template 3707."""
import json, wp
t = wp.get("wp/v2/elementor_library/3707?context=edit")
json.dump(t, open("wp-backup/tpl-3707-pre-strip.json", "w"), indent=1)
d = json.loads(t["meta"]["_elementor_data"])
for e in d:
    print(e["id"], {k: v for k, v in e["settings"].items() if "sticky" in k or "position" in k})
d = [e for e in d if "ktc-trust-w" not in e["settings"].get("css_classes", "")]   # idempotent
strip = json.load(open("built_trust_strip.json"))
w = strip["elements"][0]["settings"]
if "<style>" not in w["html"]:
    w["html"] = "<style>\n" + open("trust_strip.css").read() + "\n</style>\n" + w["html"]
d.insert(0, strip)
json.dump(d, open("built_tpl_3707_strip.json", "w"))
print("header containers:", [e["id"] for e in d])
