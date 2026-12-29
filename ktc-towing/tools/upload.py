"""Upload a local image to the WP media library: python3 upload.py <file> <slug-name.jpg> "<alt text>" "<title>" """
import sys, json, urllib.request, wp
path, name, alt, title = sys.argv[1:5]
r = urllib.request.Request(wp.U + "/wp-json/wp/v2/media", data=open(path, "rb").read(), method="POST",
    headers={"Authorization": wp.AUTH, "Content-Type": "image/jpeg", "Content-Disposition": f'attachment; filename="{name}"', "User-Agent": "ktc-tools"})
m = json.loads(urllib.request.urlopen(r, timeout=120).read())
m = wp.post(f"wp/v2/media/{m['id']}", {"alt_text": alt, "title": title})
print(m["id"], m["source_url"])
