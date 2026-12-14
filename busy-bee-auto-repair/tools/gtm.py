"""Google Tag Manager (GTM-PDJMBB3X: GA4 G-FRP6S09Y9B + Google Ads conversions) as Elementor Pro Custom Code, Google's standard two-part snippet.
Replaces the non-standard Header Footer Code Manager snippet (no gtm.start push, no <noscript>, stray gtag('js') line).
Usage: python3 gtm.py   (snippet ids kept in ids.json)"""
import json
import wp

GTM_ID = 'GTM-PDJMBB3X'

HEAD = f"""<!-- Busy Bee – Google Tag Manager (head). Loads GA4 (G-FRP6S09Y9B) and any other tags configured in GTM.
     Standard snippet from Google: pushes the gtm.start / gtm.js event, then loads the container asynchronously. -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','{GTM_ID}');</script>
<!-- End Google Tag Manager -->"""

BODY = f"""<!-- Busy Bee – Google Tag Manager (noscript). Fallback for visitors with JavaScript disabled; must open the <body>. -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->"""

SNIPPETS = {
    'snippet_gtm_head': ('Busy Bee – Google Tag Manager (head)', 'elementor_head', HEAD),
    'snippet_gtm_body': ('Busy Bee – Google Tag Manager (body)', 'elementor_body_start', BODY),
}

if __name__ == '__main__':
    ids = json.load(open('ids.json'))
    for key, (title, loc, code) in SNIPPETS.items():
        body = {'title': title, 'status': 'publish',
                'meta': {'_elementor_location': loc, '_elementor_priority': 1, '_elementor_code': code}}
        d = wp.post(f'wp/v2/elementor_snippet/{ids[key]}', body) if key in ids else wp.post('wp/v2/elementor_snippet', body)
        ids[key] = d['id']
        wp.req('PUT', f'elementor/v1/site-editor/templates-conditions/{d["id"]}',
               {'conditions': [{'type': 'include', 'name': 'general', 'sub_name': '', 'sub_id': ''}]})
        print(title, d['id'])
    json.dump(ids, open('ids.json', 'w'), indent=1)
