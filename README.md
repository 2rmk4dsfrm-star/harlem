# Harlem Group

Brand board and website for Harlem Group, a last-mile parcel delivery subcontractor working from a depot in Leeds.

```
index.html               the website (one page)
assets/css/styles.css    all styles; brand colours are the --hg-* tokens at the top
assets/js/main.js        WhatsApp links, mobile menu, pay calculator
assets/img/              logo files (SVG), favicon, social share image
brand/index.html         brand board: logo, hex codes, type, components, voice
docs/site-plan.md        site plan, content notes and launch checklist
```

## Preview

Open `index.html` in a browser, or run a local server:

```bash
python3 -m http.server 8000   # then visit http://localhost:8000
```

## Publish

The site is live at **https://harlemgroup.co.uk** (brand board: https://harlemgroup.co.uk/brand/).

It is hosted on **Cloudflare Workers**. Cloudflare watches the `main` branch and republishes the site within a minute or two of every merge (Workers Builds, deploy command `npx wrangler deploy`).

- `wrangler.jsonc` tells Cloudflare the site is plain files served from the repo root.
- `.assetsignore` lists the repo files that are not part of the website (`tools/`, `docs/`, this README and so on), so they are never published.

If you add a new folder that isn't part of the website, add it to `.assetsignore`.

If the domain ever changes, find and replace `https://harlemgroup.co.uk/` in `index.html` and `robots.txt`, change `SITE` in `tools/shared.py` and run `python3 tools/make_town_pages.py` (each spot is marked `SITE URL`). Then update the sitemap in Google Search Console.

## Common edits

| To change | Edit |
| --- | --- |
| A route or its rate | The `<tbody>` rows in the `#routes` table in `index.html`, the map labels below it, and the calculator's rate options in `#calc` |
| A pre-filled WhatsApp message | The `data-wa="…"` text on that link in `index.html` |
| The WhatsApp number | `WHATSAPP_NUMBER` in `assets/js/main.js`, then find and replace `447933997943` and `07933 997943` in `index.html` |
| Colours | The `--hg-*` tokens at the top of `assets/css/styles.css` (keep them in step with the brand board) |
| The business email | Search for `enquiries@example.com` |

## Photos

The page has four photo slots. Each one holds a brand-style stand-in illustration until a real photo is taken:

| Slot | Where | Stand-in file | Real photo to take |
| --- | --- | --- | --- |
| 1 | Top of the page, under the buttons | `assets/img/photos/depot-van.svg` | A van loading at the depot |
| 2 | Routes, under the heading | `assets/img/photos/loading-bay.svg` | The loading bay in the morning, cages and parcels |
| 3 | What you need | `assets/img/photos/car-boot.svg` | A car boot full of parcels |
| 4 | For businesses | `assets/img/photos/vans-row.svg` | A row of vans, or the team at the depot |

To swap in a real photo:
1. Blur number plates, parcel labels and anyone who hasn't agreed to be shown, and keep client logos out of shot.
2. Strip location data, resize to about 1280px wide (landscape) and save as JPEG at about 150KB, e.g. `assets/img/photos/depot-van.jpg`.
3. In `index.html`, search for `PHOTO SLOT`, change the `img` `src` (and `width`/`height` to the photo's), and add `real` to the figure's class for the light navy tint.

Keep one photo per slot, with no text on top and no slideshows.

## Brand at a glance

| Colour | Hex | Job |
| --- | --- | --- |
| Depot Navy | `#0C2543` | Background |
| Hi-Vis Lime | `#C6F432` | Money only (pay figures and rates) |
| Signal Sky | `#5FCFFA` | Action and contact |
| Van White | `#FFFFFF` | Headlines, logo |
| Night Run | `#081B33` | Deepest panels |
| Route Navy | `#102F52` | Photo frames, alternate rows |
| Lane Blue | `#13335A` | Tiles, cards |
| Kerb Line | `#2B4D78` | Borders |
| Mist | `#C9D6E6` | Body text |
| Slate | `#A9BCD3` | Captions |
| Steel | `#8FA3BC` | Muted details |
| Brake Light | `#F2545B` | Errors only |

Typeface: **Inter** (Google Fonts). The logo wordmark uses Montserrat SemiBold, already converted to outlines in the SVG files.

## Town pages and blog

There is one page per route town (`/leeds/`, `/york/` and so on) and a blog at `/blog/`. They are built by scripts, so don't edit those `index.html` files by hand. Run this from the repo root to rebuild all of them and `sitemap.xml`:

```bash
python3 tools/make_town_pages.py
```

| To change | Edit |
| --- | --- |
| A town's local detail, pay, start time or questions | The `TOWNS` list in `tools/make_town_pages.py` (update `TOWNS_UPDATED` too) |
| Wording that's the same on every town page | `page()` and `faqs_for()` in the same file |
| Who Harlem delivers for | `CLIENT` in `tools/shared.py`, then search for "Yodel" in `tools/make_town_pages.py` and `index.html` |
| A town photo | Save it in `assets/img/photos/` and set `photo` and `photo_alt` for that town. With no photo set, nothing shows |
| A blog post | Add a file to `tools/posts/`. The steps are at the top of `tools/make_blog.py` |

## Showing in Google

The site launched on 2026-11-25, so every page is open to Google (`HIDE_FROM_GOOGLE = False` in `tools/make_town_pages.py`). The brand board at `/brand/` stays hidden with its own noindex tag. To hide the site again, set `HIDE_FROM_GOOGLE = True` and run `python3 tools/make_town_pages.py`. Don't block the site in `robots.txt` instead: Google needs to crawl the pages to see the noindex tag.
