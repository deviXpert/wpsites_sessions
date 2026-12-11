# Quality Waterproofing — Elementor Rebuild Handoff

**LIVE: https://qualitywaterproofinginc.ca** (copied from staging Nov 2026; same IDs, same login – run tools with `WP_URL=https://qualitywaterproofinginc.ca QW_EXPECTED_HOST=qualitywaterproofinginc.ca`; `el.py` rewrites media URLs to the target host). Staging: https://meteoric-cornflowerblue-pheasant-37.hostingersite.com (WordPress + Astra + Elementor 4.4 / Elementor Pro "Advanced")
Old live site being replaced: https://qualitywaterproofinginc.ca · Client reference (for structure only): https://rccwaterproofing.com
Cloud environment: "Quality WaterProofing" (allowlist has the staging host, the old site and the reference site).

## ⚠️⚠️ Since Dec 9: another admin edits the live site in Elementor
User 2 ("Quality Waterproofing Team", login awais) has edited **every page, header, footer and 404** directly in Elementor (Dec 9–10, e.g. a new "Cost" section on Home).
**Do not rebuild pages from build.py any more.** `el.put()` now refuses to push to anything whose newest revision is by another user (override only with `QW_FORCE=1` after agreeing it with the user).
Make changes by fetching the live `_elementor_data`, patching the specific widget/section, and saving it back.
On Dec 11 my Home rebuild accidentally overwrote their Dec 10 version for a few minutes; it was restored from revision 559 and only the reviews section was patched (backup: `tools/backups/home_rev559_awais_2026-12-10.json`).

## ⚠️ Before doing anything in a new session
1. Credentials come from env vars only: `WP_URL`, `WP_USER`, `WP_APP_PASSWORD`. Never paste them in chat.
2. `tools/wp.py` and `tools/mcp.sh` **refuse to run unless the host is `meteoric-cornflowerblue-pheasant-37.hostingersite.com`** (override with `QW_EXPECTED_HOST` only if the site really moved). Other clients live in this repo.
3. `build.py` **overwrites** a page's Elementor data. If the user has edited a page in the Elementor editor, fetch the live `_elementor_data` and patch it instead of rebuilding.

## User requirements (agreed)
- Built in Elementor with **native widgets**; styling via widget controls + Global Colors/Fonts. Minimal CSS, kept in a global Elementor place.
- Focus areas: Toronto/GTA, Mississauga, Brampton, St. Catharines (added later, Niagara Region), North Bay. Services: exterior waterproofing, interior waterproofing, sump pump, exterior foundation crack repair, underpinning (added later, `/underpinning/` – old-site slug kept), interlocking.
- Logo tagline "Our company will help protect your home's basement from water damage" is used only as text: opening line of the About story and the footer company blurb (also the JSON-LD `slogan`). No standalone tagline/logo band (user asked to remove it).
- **Light theme** (like the reference site): white / cream / light-grey sections. Header: dark top bar + **white main bar** (logo variant for light backgrounds, media 117 `logo_light`); footer stays dark with the original cut-out logo (media 55, dark backgrounds only). Hero photo banners keep a dark overlay for white text.
- Test note: headless Chromium reports touch mode, so SmartMenus dropdowns don't open on synthetic hover in Playwright. Real desktop hover works.
- Images: client photo zips + photos from the old site. The user will revise copy later.

## Design system (Elementor kit, post 5, written by `tools/kit.py`)
- Colours: Ink `#0E1420` (primary), Gold `#C9A24B` (secondary), Steel blue `#2B5EA7` (accent), text `#4B5565`, plus custom: Ink card `#161E2D`, Gold light/dark, Blue dark, Cream `#F7F4EC`, Light `#EEF2F7`, Muted `#A9B3C4`, Line `#2A3448`.
- Content width **1440px** (kit). Side gutters: 20px on desktop/tablet, 16px on mobile, the same in header, sections and footer. Nested containers have 0 padding so everything lines up on one left edge.
- Favicon: QW mark on a dark rounded square (media 116, WordPress Site Icon).
- Fonts: **Sora** (headings/buttons/nav), **DM Sans** (body), **Cinzel** (serif eyebrows + tagline, matching the logo's tagline).
- Global typography presets: Hero H1, Section Title, Card Title, Eyebrow, Tagline, Body, Lead, Small, Button, Stat, Nav.
- **Custom CSS** (≈10 lines) lives in **Site Settings → Custom CSS** (kit `custom_css`): `.qw-hl` gold highlight words in headings, `.qw-hl-ink`, card hover lift. Elementor → Custom Code could not be used because its code and location fields can't be written over REST; to move it there, paste the same CSS into a Custom Code snippet in wp-admin.
- Sections carry the classes `qw-dark` / `qw-light` (set in the native "CSS Classes" field) so the highlight colour adapts.
- Logo: transparent PNG cut from the client logo (media 55). It is designed for dark backgrounds only.
- Home hero: background video loop (media 56, ~1.4 MB, built from 3 client clips) with a dark gradient overlay.

## IDs
| Item | ID |
|---|---|
| Header (Theme Builder, entire site) | 60 |
| Footer (Theme Builder, entire site) | 61 |
| Pages | see `tools/pages.json` (Home 63 = front page) |
| Menu "QW Main Menu" (slug `qw-main-menu`) | 4 – all items link to their pages (demo mode ended; `restore_menu.py` + `menu_backup.json` kept in case placeholder mode is needed again). Footer links are generated only for published pages (`live()` in build.py). |
| Media | see `tools/media.json` (key → id/url); sources + alt text in `tools/media_src.py` |

Pages (**all 15 published** – client demo mode ended; `build.py`/`yoast.py` keep each page's current status; Astra full-width / no title, template `elementor_header_footer`): Home, About, Services hub, 6 service pages (`/underpinning/`, `/exterior-waterproofing/`, `/interior-waterproofing/`, `/sump-pump-installation/`, `/foundation-crack-repair/`, `/interlocking/`), 5 location pages (`/basement-waterproofing-toronto|mississauga|brampton|st-catharines|north-bay/`), Projects (filterable gallery), Contact.

## How to rebuild / resume
```bash
cd qw-quality-waterproofing/tools
python3 build.py --dry all           # build JSON locally into out/
python3 build.py home contact        # push only some parts (header, footer, home, services, about-us, projects, contact, <slug>)
python3 kit.py && ./mcp.sh elementor/publish-document '{"post_id":5}'   # kit changes (always sends the full settings)
node shot.js /exterior-waterproofing/ /tmp/x.png [m]                   # Playwright screenshot (m = iPhone)
node overflow.js 360 390 768 1024 1440 1920                            # horizontal-overflow sweep of every page
node align.js /basement-waterproofing-toronto/                          # left-edge alignment check
python3 yoast.py                                                        # push Yoast metas (run after build.py)
```
- `el.py` = widget helpers (C/SECTION/H/T/BTN/IBOX/CARD/SERVICE_CARD (Pro CTA widget)/FAQ (accordion + FAQ schema)/FORM (Pro form)/…). Element IDs are seeded per page, so rebuilds keep the same IDs.
- `content.py` = all service + location copy (signs, steps, benefits, galleries, FAQs, neighbourhoods).
- After pushing, `build.py` calls MCP `elementor/clear-cache` (**required** – Elementor caches rendered HTML, so without it the live page keeps showing old content; `mcp.sh` now auto-reconnects when the MCP session expires); CSS is regenerated on the next page view.
- Elementor lazy-loads background images and gallery thumbnails. Screenshots need a slow scroll (shot.js already does this).

## SEO done
- One H1 per page with the keyword + city; H2/H3 hierarchy; descriptive image filenames and alt text in the media library.
- FAQ accordions output FAQPage schema. A LocalBusiness (HomeAndConstructionBusiness) JSON-LD sits in an HTML widget in the header template (areas served, services, social).
- Internal linking: services ↔ locations ↔ contact, plus the footer link lists.
- `seo_meta.md` lists meta titles and descriptions for every page, and the 301 redirect map from the old URLs.

## Open items / to confirm with client
1. **Yoast is installed** and every page's SEO title, meta description, focus keyphrase and social title/description are set by `tools/yoast.py` (Yoast bulk-editor REST). That endpoint only writes post meta, so the script re-saves each page to refresh Yoast's indexables. Pages show `noindex` because WordPress "Discourage search engines" is on; turn it off at launch. Set up the 301 redirects in `seo_meta.md` at go-live.
2. **Form emails** go to the WordPress admin email (default). Set "Email To" in the form widgets (Home hero, service/location pages, Contact) to the client's address. Submissions are also saved under Elementor → Submissions.
3. Claims used: "10+ years residential & commercial experience" and "free estimates" (both from the old site). The old About page also claimed "since 1961" and a "Consumer's Choice Award 25 years". These contradict the 10+ years and look like template text, so they were **not** used. No warranty terms, review counts or testimonials were added. Add real Google reviews when available.
4. No street address or hours on the old site, so the site uses service areas only. Add NAP details to the footer and the JSON-LD if the client has a business address.
5. Old-site services not requested (underpinning, walkouts, concrete, landscaping) are only mentioned in About/FAQ text.
6. The "Hello world!" post and the draft Privacy Policy page are still the WordPress defaults. A privacy policy page should be written before launch.
7. WordPress "Search engine visibility" was not changed. Check it at launch.

8. **Underpinning media:** real client footage (4 WhatsApp videos, Nov 19). Stills `up_*` (media 125–131) were pulled from the sharpest video frames (768px – fine for cards/gallery). Hero = 10s loop `up_video` (media 132). The Projects page has an Underpinning filter tab. The client also sent 3 underpinning photos as pasted images; they weren't received as files, so they still need adding.

## Reviews feature (live site)
- Plugin **Site Reviews** 8.3.8 (installed on live only). Native Elementor widgets: `site_reviews_summary`, `site_reviews` (list), `site_reviews_form`.
- Page `/reviews/` (ID 134) – hero, rating summary + review list, "Share your experience" + form (`#write-review`), CTA. Built by `reviews()` in build.py.
- When /reviews/ is published, build.py automatically adds a "What Our Customers Say" block on Home (before the FAQ) and a Reviews link in the footer (`live('reviews')`).
- **Status: LIVE** (Nov 22). Require Approval = Yes (set by the user in Site Reviews → Settings → General; verified by `reviews_go_live.py` – test review held as pending, then deleted). Notifications are all OFF – suggest sending to the client's email. Form button restyled gold in kit Custom CSS (`.glsr-review-form .glsr-button`).
- Go live: `python3 reviews_go_live.py` – submits a test review through the real form, refuses to publish if it went public, deletes it, then publishes the page, adds the menu item (before Contact), rebuilds reviews/home/footer and refreshes Yoast.
- Google button: set `GOOGLE_REVIEW_URL` in build.py to the client's Google Business Profile review link, then rebuild `reviews home`.
- Draft previews are unstyled (Elementor only writes post-CSS for published pages) – check styling after publishing.

## Hero videos (Nov 27 → changed Nov 28)
- **Nov 28: client asked for photos instead of video on inner pages** ("just maybe pictures, nice ones"). Now only Home uses a video (`hero_general`); every other hero uses a sharp client photo (`hero=` key in content.py / `bg=` in build.py). The other loops stay in the media library.
- (Nov 27, superseded) Every page hero had a muted background video loop (`hero(video=<MEDIA key>)`, default `hero_general`; `video=None` = photo only). The `bg` image is the fallback.
- Loops built by `tools/make_videos.py <scratchpad> <out>` from the client's phone clips: `hero_general` (Home, About, Services, Projects, Reviews, Contact, all area pages), `hero_exterior` (Exterior + Crack Repair), `hero_interior`, `hero_sump`, `hero_interlock`; Underpinning keeps `up_video`.
- Portrait clips are shown sharp in the centre over a blurred copy of themselves (cropping 576px-wide portrait video to 16:9 looked blurry).
- Better source footage = landscape (phone held sideways), 1080p+. Swap a loop by re-running make_videos.py with new clips and uploading.

## Business details (Nov 28)
- Address: 1 Deauville Ln, North York, ON M3C 1Z6, Canada (`ADDRESS`, `ADDRESS_HTML`, `MAPS_URL` in el.py). Shown in footer, "Book Your Free Estimate" sections, Contact page ("Our Office" card + "Visit Our Office" Google map), and LocalBusiness JSON-LD `address`.
- All Elementor forms email submissions to waterproofingquality@gmail.com (`email_to=EMAIL`), reply-to = the customer's email. Submissions also saved in Elementor → Submissions.

## QA pass (Dec 2) – live site
- **Links:** `tools/audit_links.py` crawls every page (internal links, #anchors, img alt). All internal links/anchors OK. "Service Areas" menu parent → `/#service-areas` (anchor on the areas section). Estimate buttons on pages without a form (About, Projects) go to `/contact/#estimate` (`el.ESTIMATE`). Facebook/Instagram/Google Maps can't be reached from the build environment – verify by hand.
- **Alt text:** every image in the media library and on every page has alt text.
- **Contrast:** `tools/contrast.js <axe.min.js>` (axe-core 4.10, desktop + 390px) → 0 issues. Gold Dark (`qwgolddk`) changed #A9822F → #86651C (AA on white/cream/grey); light-card stat numbers use it; `.qw-light .qw-hl` darker; service photo cards overlay 0.55 → 0.70.
- **Forms:** Elementor forms: required name/phone/email + browser email validation + server-side tel validation + hidden honeypot field (`website`). Site Reviews: own honeypot + nonce + form signature, approval required. reCAPTCHA v3 not added (needs Google keys).
- **404:** Theme Builder error-404 template ID 178 (`build.py error404`), condition include/singular/not_found404; kit CSS removes Astra's boxed wrapper on `.error404`.
- **Speed:** `tools/speed.js` (desktop + throttled Moto G4 4G). After fixes: desktop LCP ~1.0–2.2s, mobile 4G LCP ~1.9–2.7s. Home video re-encoded 3.2 → 1.7 MB (`hero_general_lite`); mobile hero backgrounds use the 768px rendition (`img_m`, passed by URL – with an id Elementor re-resolves to full size); section images use `medium_large`.
- **Exposure:** readme.html deleted (SG Security), REST user list 403, xmlrpc 403, folders 403. SG Security REST toggles return HTTP 500 – use its admin UI. User 2 author slug → `qw-editor`. User "admin" can't be edited via API (SG blocks the username) – create a new admin account and delete "admin".

## Business details update (Dec 8)
- Address → **31 St Dennis Dr, North York, ON** (no postal code given by client – add it to `ADDRESS*`, `MAPS_URL` in el.py and the JSON-LD in build.py when known). Replaces 1 Deauville Ln everywhere (footer, estimate sections, Contact card + map, schema).
- Email → **qualitywaterproofinginc@gmail.com** (display, mailto links, all form notifications via `EMAIL`).
- Facebook/Instagram icons in header top bar (desktop/tablet), footer + Contact. Links (`FB`/`IG` in build.py, updated Dec 8 by client): facebook.com/profile.php?id=61574993967402, instagram.com/qualitywaterproofing/ – also in the LocalBusiness JSON-LD `sameAs`.

## Home review carousel (Dec 11)
- The Site Reviews list in Home's "What Our Customers Say" section is a CSS scroll-snap carousel: widget class `qw-rv-carousel` (display 12, no pagination) + HTML widget "Review Carousel Controls" (`RV_CAROUSEL_JS` in build.py: arrows, dots, 6s autoplay that pauses on hover/focus/touch, off for reduced-motion). Styles in kit Custom CSS. 3 per slide desktop, 2 tablet, 1 (88% + peek) mobile.
- Stays dynamic: newly approved reviews appear automatically. Patched into the live page (not rebuilt).
