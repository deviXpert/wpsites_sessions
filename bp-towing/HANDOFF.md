# BP Towing Service — Handoff

Site: **https://bptowingservice.ca** (Astra child + Elementor Pro). Creds via env `WP_URL` / `WP_USER` / `WP_APP_PASSWORD`.

Header: Elementor template **4486** ("BP Redesign — Header"). All design CSS/JS lives in its HTML widget `f4f1080` (`<style id="bp-ds">`).
Canvas pages embed 4486 directly; blog posts / archives / 404 use Theme Builder header **4523**, which embeds 4486 inside `.elementor-location-header`.

## 2026-10-12 — mobile menu fix
- Bug: on Theme Builder pages (blog posts), the menu opened as a 22px-wide strip. An `.elementor-location-header` override made the dropdown `position:absolute` with `width:auto`, so it took its width from the 46px hamburger widget.
- Also: tapping outside didn't close the menu, and the page behind it kept scrolling.
- Fix: added `<style id="bp-mobfix">` + `<script id="bp-mobfix-js">` to the end of widget `f4f1080` (source: `fix.css`, `fix.js`). The menu now closes on an outside tap, on Esc, or when you tap a link, and page scroll is locked while it's open.
- Rollback: `backup/header-4486-before-mobile-menu-fix.json` (`meta._elementor_data`).
- Not fixed: the Theme Builder header template 4523 embeds the full header; `/auto-towing/` renders the 404 template (that slug isn't a page).

## 2026-10-12 — site-wide check + clean-up
Crawled all 34 public pages/posts at 390px (mobile) and 1440px (desktop), checking: HTTP status, JS errors, failed requests, broken images, horizontal overflow, H1 count, internal links (`tools/crawl.js`, `tools/links.js`).

Fixed:
- **Long dashes (— / –) removed from all copy** (14 pages, 3 posts, header, 404 template), using `tools/dash.py` + `tools/apply.py` (dry run by default; `--go` writes). Rules: "Label – text" → "Label: text"; mid-sentence → comma, or a full stop + capital before "we/you/it…"; "Yes – we" → "Yes, we"; number ranges "20–35" → "20 to 35". Only visible text is touched (CSS, scripts, links and HTML comments are skipped). Ordinary hyphens and non-breaking hyphens (‑) are left as they are.
- Post 4437 (Calgary Zoo story) was stuck in Elementor "builder" mode with no data, so the Single Post template (hero, H1) didn't load → set `_elementor_edit_mode` to empty. Its in-body image (`tow-cars-1024x768.png`, media 4440) had been deleted → swapped for media 4439 `towing-services.jpeg` with alt text.
- Post 4280 (Ram 1500): 4 dead links (`/towing-calgary/`, `/services/flatbed-towing/`, `/services/accident-recovery/`, `/areas/se-calgary/`) → home / auto-towing page / plain text.
- Phone links `tel:(403) 991-2265` → `tel:+14039912265` (header 4486, footer 4487, Home 4478).
- Thank You page heading set to H1.

Not changed (tell user):
- Yoast SEO titles still use "–" as the separator (e.g. "Winch Out Service Calgary | Vehicle Recovery – BP Towing"). Change it under Yoast → Settings → Site basics → Title separator.
- One Google review avatar in the Trustindex widget sometimes fails to load (Google-hosted image, the plugin refreshes it).
- Backup of all content before this pass: `backup/all-content-2026-10-12.json.gz`.

## 2026-10-29 — Home areas section + Junk Car Removal page
- **Home (4478) areas section** (`78b5676`): rewritten from client notes. H2 "Towing Service Areas in Calgary & Surrounding Areas"; Calgary list (NW/NE/SE/SW/N/S/E/W/Downtown + "Balzac & CrossIron Mills Area"); "Nearby Cities & Communities: Pickup on Request" (Airdrie, Cochrane, Chestermere, Canmore, Banff, Okotoks); availability note + call CTA. Backup: `backup/home-4478-before-areas-update.json`.
- **New page 4580 `/junk-car-removal-calgary/`**: built by `tools/build_junk.py`, which copies the Long Distance Towing page (4529) layout and swaps in the client's copy. FAQ wording "BP Towing advertises…" changed to "Yes. BP Towing offers…". The H1 dash became a colon. Photos from the media library: 2281, 2434, 2867, 4418. Tips section removed, timeline cut to 4 steps (`bp-tl-4`).
- **Yoast title/description can be set through the API**: `POST /wp-json/yoast/v1/bulk_editor/update_search` with `{"items":[{"id":…,"seo_title":…,"meta_description":…,"focus_keyphrase":…}]}`. `GET /yoast/v1/bulk_editor/posts?content_type=page` lists the current values.
- Header widget CSS: added `<style id="bp-v9">` (4-column timeline, `.bp-note-c`, `.bp-list-1`, `.bp-areas-txt h3`).
- Not done yet: the new page isn't linked from menus (header mega menu 4486, mobile nav menu, footer services list 4487) or from the home "Cash for Junk Cars" card / junk-car blog post.
- **Junk Car Removal linked site-wide**: home "Cash for Junk Cars" card (now links; photo swapped to media 2434), Services hub card (page 32), header mega menu (new icon-box after Long Distance), mobile/WP menu "Menu 1" (id 34, child of Services, order 13; About/FAQ/Contact/Blog moved to 14 to 17), footer services list (also added the missing Special Vehicle Towing), blog post 4425 ("Cash for junk cars and scrap vehicles" bullet). Backups in `backup/*-before-junk-links.*`.

## AI images replaced with real photos (2026-12-14)

Every AI-generated image on the site was swapped for a real BP Towing job photo from the media library. Backups of the edited Elementor data and post bodies: `backup/ai-images/`. Script: `tools/apply_ai.py`. Re-crawl check: `tools/imgs.js`.

**Elementor elements**
| Where | Element | Was (AI) | Now (real) |
|---|---|---|---|
| Home 4478, "Best Price / Guaranteed / 24/7" section | image 681e2bb | 4333 Flatbed-Towing-to-Calgary-1.webp | 4542 Mercedes SUV on flatbed |
| Home hero slideshow | 827e761 | 4333 | 4603 Porsche |
| Home gallery carousel | 16753a7 | 4097, 4096 | 4567 Corvette, 4599 van |
| Header 4486 mega menu card bg | 430b227 | 4333 | 4598 van |
| Auto Towing 1075 | image ecb6f60 | 4333 | 4604 Porsche |
| Winch Out 1069 hero slideshow | db9aa8d | 2269 (AI off-road) | 3153, 3152, 3151 real snow winch-outs |
| Junk 4580 hero slideshow | 76fdd28 | 4418 | 2434, 2867, 2866 |
| Junk 4580 worth section | image 8686a82 | 4418 | 2281 Cash for Junk Cars |

**Blog featured images** (post → media): 4332→4334, 4425→2281, 4088→4439, 4390→4392, 4280→4284, 4417→4366, 4402→4373, 4622→4370, 4617→4619, 4590→4593, 4430→4433, 4437→4439, 4447→4452, 4465→4365.

**In-article images**: 4088 (4097→4568), 4447 (4450→4367), 4402 (4403→4365).

After saving Elementor data through REST, its CSS cache must be cleared, or background images stay old: `DELETE /wp-json/elementor/v1/cache`.

The firewall starts a browser challenge after bursts of requests; pace writes (a few seconds apart) and retry on an HTML response.

Not replaced (stock photos, not AI; no real photos exist for these services): flat tire, jump start, fuel delivery, warning triangle, winch-in-mud images on the roadside service pages. The AI media files are still in the library but no longer used anywhere.

## Lead webhook on all forms (2026-12-14)

All 28 Elementor forms (17 pages/templates, including the "form global" widget 3358 and the single post template 4527) now have the **Webhook** action added after their existing actions (save to database, email, redirect are unchanged), posting to `https://hub.devixpert.com/api/public/leads/5t-hYkLNwuFCP79izbOM647_AeuPSz1q`.
Forms that had no actions saved (defaulting to email) now explicitly have `email` + `webhook`. Elementor sends the simple payload (field labels → values, form-encoded); "advanced data" is off.
Script: `tools/apply_wh.py`; backups: `backup/webhooks/`.

## Roadside collage + home page rebuild (2026-12-24)

**Roadside Assistance (573):** the "Roadside Assistance Calgary Real-Life Situations" image (f0d82fc) is now the client's collage, media 4643 `2026/12/roadside-assistance-calgary-bp-towing.jpg`. Backup: `backup/roadside-573-before-collage.json`.

**Review count:** the "80 Google reviews" text comes from the Trustindex plugin. It can only be refreshed by the site owner in wp-admin (Trustindex → My Reviews → download new reviews). The user did this; it now shows 151.

**Home (4478)** was rebuilt from the Google Doc (tab t.98h4gngezhzp, the "H1: Towing Calgary…" version). Builder: `tools/build_home.py` (reads the current page JSON and writes new Elementor data). Before/after backups: `backup/home-4478-before-doc-rebuild.json`, `backup/home-4478-after-doc-rebuild.json`.
- Only native widgets: Heading, Text Editor, Button, Image, Icon Box, Icon List, Counter, Nested Accordion (FAQ schema on, h3 titles), Image Carousel, Video, Form, Shortcode. There are no HTML widgets and no custom CSS classes on the page body; all styles are widget settings (Archivo headings, Manrope body, navy #0A1430 / red #E5222D).
- Heading order: 1 H1 → 12 H2 (one per section) → H3 for items. Eyebrow labels and card numbers are `div`.
- Kept: header/footer templates, both forms (same element ids 3819be1 / 00365e6, so the webhook and submissions history carry on), the work gallery carousel, the video, the Trustindex reviews shortcode, and two call-to-action banners.
- Marquee: a row of Heading widgets with Motion Effects → Scrolling → Horizontal Scroll (no code). Add or rename items like any heading.
- The hero is a background slideshow of real job photos with a dark overlay at 100% opacity.
- Removed: the vehicle-brand logo strip (its images were hotlinked from a theme demo site) and the old stats template; counters replace it.
- The Yoast title and description were not touched (verified the same before and after).

### Home redesign v2 (2026-12-24, after client review)
- All sections use a 1440px boxed width, matching the header. Centred heading blocks are boxed containers (820/900px), so they really centre.
- Towing services: native **Nested Tabs**, vertical on desktop and an accordion on mobile. Each tab has a photo, an H3, the text and a button. "Also available" is 3 photo cards (Junk Car Removal, Local Hauling, Special Vehicle Towing).
- Roadside: the collage photo on the left and a white **Nested Accordion** on the right (H3 titles). The theme forces a dark H3 colour, so accordion titles must sit on light backgrounds.
- Quick guide: two comparison cards, "Usually Fixed at the Roadside" and "Usually Needs a Tow", with solution pills.
- Breakdown: a numbered 2-column list. Request steps: a large-number process list beside the intro and a photo.
- Gallery: two edge-to-edge rows of equal 340×250 cover photos that glide with Scrolling Effects, and open in a lightbox. The Pro Media Carousel does not start on this site (its script never runs), so do not use it.
- FAQ: borderless tinted items.
- Backup: `backup/home-4478-after-redesign-v2.json` (the previous version is `home-4478-after-doc-rebuild.json`).

### Home v3 + footer (2026-12-24)
- Roadside accordion: all corners rounded (16px).
- Service Areas: 5 area cards + a red "Not sure we cover your area?" card in a 2-column grid, a full-width "Major routes" card with route pills, and a sticky right column (video + "Outside Calgary" card with town pills).
- Sticky columns (desktop only, Elementor Pro Sticky, offset 110px): roadside accordion, breakdown intro, request intro, service areas right column, FAQ intro.
- Gallery: a continuous marquee (2 rows, opposite directions, pauses on hover). The animation is in each row container's **Advanced → Custom CSS** (speed in seconds there). Each row lists its photos twice for a seamless loop, so add new photos to both halves.
- Mobile: the builder's inner containers use 0 padding (Elementor's default is 10px per level, which stacked up). Sections use 12px side padding on mobile, and cards use 16px.
- Footer (template 4487): Services split into two icon lists (stacked on mobile). The footer columns row is now a native Elementor grid (`1.9fr 0.8fr 1.1fr 1.4fr`, 2 columns on tablet, 1 on mobile) instead of the `bp-fgrid` CSS class. Backups: `backup/footer-4487-before-2col.json`, `backup/footer-4487-before-native-grid.json`.
- Home backup: `backup/home-4478-after-redesign-v3.json`.
