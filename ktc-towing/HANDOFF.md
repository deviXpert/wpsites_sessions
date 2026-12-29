# KTC Towing — Home Page SEO Handoff

Site: **https://ktctowing.ca** (WordPress + Astra + Elementor / Elementor Pro, Yoast, LiteSpeed Cache, Trustindex)
Home page = page **1729** (`elementor_header_footer`). Header template 3707, footer 3713, gallery 4661, bottom form 3953.
Content source: `KTC_Towing_Homepage_Content_Final_Order.docx` (user upload, 2026-10-21).

## Before doing anything
- Credentials from env only: `WP_URL`, `WP_USER`, `WP_APP_PASSWORD`. `tools/wp.py` refuses to run unless the host is `ktctowing.ca`.
- Original home page data + templates backed up in `tools/wp-backup/` (restore: POST `meta._elementor_data` from `page-1729.json`).

## How to rebuild / re-push
```bash
cd ktc-towing/tools
python3 build.py                         # wp-backup/page-1729.json -> built_home.json
python3 -c "import wp;wp.post('wp/v2/pages/1729',{'meta':{'_elementor_data':open('built_home.json').read()}})"
# then clear Elementor CSS/element cache (empty response = OK):
python3 -c "import wp;wp.req('DELETE','elementor/v1/cache')"
node shot.js https://ktctowing.ca/ new   # desktop + mobile full-page screenshots in shots/
```

## Done (2026-10-21)
- No desktop/mobile duplicate sections remain. The only desktop-only content (service-areas card) now shows on every device. The remaining `elementor-hidden-mobile` items are a decorative divider and the header's top bar (address/email).
- Flip cards: the back side repeated the front title as a second `<h3>` (32 headings for 16 services), so the back title was removed. The Condo & Parkade card had a dead button and now links to the underground parkade page.
- Fixed duplicate headings ("Why the right truck" cards renamed). Result: 1 H1, 16 H2, no duplicate heading text.
- The second marquee was a word-for-word copy of the first and now lists service areas. Fixed a JS `const track` redeclaration error caused by the two marquee scripts.
- Heading hierarchy follows the doc. New sections from the doc: How it works (4 steps), Pricing, Towing by situation (7 cards), Winter towing. Section order follows the doc. Added areas Skyview/Inglewood/Beltline, 2 FAQs (FAQPage schema auto-updates, now 11 Qs), and the Section 5 CTA button.
- Alt text: 28 gallery images that had camera-filename alts (e.g. "WhatsApp Image...") or none, both logos, and image 1868 ("KTC Towing tow truck in Calgary").

## Design pass (2026-10-21, later)
- Fleet section ("Why the right tow truck matters"): darker overlay, solid cards with orange top edge and hover lift, orange icon tiles, orange "Best for" pills (now in normal flow, so no overlap on mobile), restyled 4-point strip. CSS lives in an HTML widget inside the section (`.ktc-fleet`).
- FAQ: two columns, with a sticky intro and 24/7 dispatcher card on the left and numbered question cards on the right; the open card is highlighted orange (`.ktc-faq`, `.ktc-acc`). FAQPage schema unchanged.
- Footer (template 3713, **site-wide**): `build_footer.py` -> `built_footer.json`. Orange CTA card, brand row with a big call button and trust badges, orange accents under column headings, horizontal social icons, gradient wordmark. Quick links: About / Services / Blog / Contact (was "Help"). Fixed the broken relative Google-review link and the copyright text. Backup: `wp-backup/tpl-3713.json`.
- Mobile: service flip cards 2 per row, How-it-works and Pricing cards 2 per row, compact cards, readable body copy. Mobile page is about 2,000px shorter.
- Widgets take `_css_classes`; containers take `css_classes`. Boxed containers wrap children in `.e-con-inner`.
- Push footer: `python3 -c "import wp;wp.post('wp/v2/elementor_library/3713',{'meta':{'_elementor_data':open('built_footer.json').read()}})"`, then clear the Elementor cache.

## Services mega menu (2026-10-21)
- Elementor > Custom Code > **"KTC – Services mega menu"** (snippet ID in `tools/snippet_id`, location `<head>`). Source with comments: `mega-menu-snippet.html`.
- The links still come from the WordPress menu "Main". Add or rename services in Appearance > Menus under one of the 3 groups and the panel updates automatically.
- Desktop (at least 1025px): 3 columns plus a 24/7 dispatch card. Mobile/tablet drawer: dark theme, groups shown as labels with their links listed (no nested taps), visible close button, fixed Call/WhatsApp buttons, and the list scrolls between them. If the JS fails, the menu falls back to the normal dropdown.
- Test mobile without publishing: `node mobmenu.js mob 1`.
- Test without publishing: `node megatest.js https://ktctowing.ca/about-us/ mm 1` (injects the local file and hovers Services).

## Home page v2 content (2026-12-29)
- Source: Google Doc https://docs.google.com/document/d/1XAxFJ_HkDBvIhYaRmdoHbyOfZnhd36h1mrxul6LQUgs (the user's new home page copy).
- `tools/build_v2.py` reads `tools/live_v1.json` (the live page before this change; backup `wp-backup/page-1729-pre-v2.json`) and writes `built_home_v2.json`. **This replaces `build.py` as the source of the home page.**
- Removed: only the dark "Why the right tow truck matters" fleet section (client asked to redo it). Kept at the client's request: "Towing Calgary by situation" (after Pricing), "Calgary's trusted towing team" (before the gallery), all 5 stats, and the "average arrival about 20 minutes" line in the FAQ and mega-menu cards.
- New: "Stranded right now?" dark checklist (in place of the fleet section), "Tow or roadside fix" table, "Roadside assistance" flip cards, collision rights, impound steps, winter tips (H3 cards), closing CTA. New CSS was appended to the page CSS widget (`7120fa2`, "v2" block).
- Client photos (zip, 2026-12-29): media 5197 (About), 5198 (Emergency card and dark section background), 5199 (Flatbed card), 5200 (Collision). All 4 were also added to the front of the gallery template 4661 (backup `wp-backup/tpl-4661-pre-v2.json`). The 2 videos in the zip are not used yet.

## Dec 29 later: header, layout, fonts, video, real photos
- **Header (3707, site-wide)**: `tools/build_header_v2.py` (from `wp-backup/tpl-3707-pre-redesign.json`) -> `built_tpl_3707_v2.json` + `header-design-snippet.html`. The script is the source of the snippet CSS: edit CSS there, not in the .html. Layout: orange trust strip at the very top, then the black bar (green "Dispatch open 24/7" pulse, address, email, WhatsApp; plain HTML widgets), then the white main bar. The main bar is sticky (Elementor sticky; shadow and smaller logo on scroll), with an orange-underline menu and a "24/7 Emergency Towing (587) 435-0770" call block. Snippet: Elementor > Custom Code > "KTC – Header design" (`tools/snippet_header_id`).
- **Trust strip**: lives in the header (`build_header_strip.py`, uses `built_trust_strip.json` + `trust_strip.css` exported by build_v2). The looping copy uses data-attribute text, so the text isn't duplicated.
- **Width**: every section on home, header and footer uses a 1440px box with 20px side padding (`tools/widths.py`). Edge-to-edge exceptions: the two marquees and the photo gallery (gallery template 4661 restored to full width). Plain inner columns have 0 padding so their edges line up.
- **Body font**: Manrope (Elementor global "Text" typography + Custom Code "KTC – Body font (Manrope)", `manrope-body-font-snippet.html`). Headings, buttons and menu stay Generel Sans.
- **Sticky columns (desktop)**: About, Collision and Winter photos; the Arrival text column (`.ktc-sticky-img`).
- **Map card**: height follows its content.
- **Hero video**: media 5208 (16 s loop of the KTC heavy wrecker towing a semi, cut from media 3739, 3 MB) + poster 5209. Plays on desktop/tablet; phones show the poster.
- **Real photos**: `tools/real_images.py` maps 13 stock/AI images to real KTC photos and drops 2 stock photos from the gallery. Applied to home (in build_v2), Services, Accident Recovery, Underground Parkade, Fuel Delivery, Winch-Out, the gallery and a saved template. Backups: `wp-backup/pre-real-images/`. Featured images: Accident Recovery -> 963, Underground Parkade -> 3768.

- **Client videos (zip, Dec 29)**: section "Watch KTC Towing at work" (after the photo gallery). Two vertical clips re-encoded to 540px with sound: media 5212 (evening roadside call beside a highway, poster 5213) and 5214 (flatbed winter haul, poster 5215). They use `preload="none"`, so nothing loads until play, and carry VideoObject JSON-LD. Data: `tools/reel_videos.json`.
- **Header logo**: an explicit size in the header CSS (110px desktop, 96 tablet, 88 phone; 78/66px once the bar sticks). A stale rule was shrinking it to 66px.

- **Footer credit**: "Designed & developed by DeviXpert" (link to https://devixpert.com/, new tab) in the footer bottom bar (template 3713), orange link. The bar has 100px right padding on desktop so it clears the WhatsApp bubble. Backup: `wp-backup/tpl-3713-pre-credit.json`.

## Open / for the user
1. Yoast social-share images on Accident Recovery and Underground Parkade are still the old stock/AI images (set by hand in Yoast, not editable over REST). Change them in each page's Yoast > Social tab.
1. Claims the new doc dropped but that still appear: the "Stuck in Calgary" bottom form template 3953 (shared with other pages) shows "20-Min Average Response". The LocalBusiness schema in Header Footer Code Manager says "Tows start at $50 CAD and average arrival... about 20 minutes". Neither can be edited over REST.
1. Yoast meta description can't be set via REST. Paste the doc's version (adds "Call (587) 435-0770.") in Yoast on the home page.
2. Conflicting facts: counter "25 min Average Arrival" vs "about 20 minutes" in the text. Counter "25+ Years of Experience" vs `foundingDate: 2023` in the LocalBusiness schema (HFCM). Confirm and fix one side.
3. Doc items marked [VERIFY] were used as already on the site ($50 start, 20 min, flat-rate long distance). The doc's "93 Google reviews" and review quotes were not added as static text; the Trustindex widget already shows the live count.
4. `http://www` → `https://www` → `https://` is a 2-hop redirect (server/host level), which could be made one hop.
5. Yoast breadcrumb schema shows "Home > Home" on the front page (Yoast setting).
