"""Parts shared by the town pages and the blog: links, header, footer, icons.
Used by make_town_pages.py and make_blog.py. Not run on its own."""
import html, json, re
from pathlib import Path

SITE = "https://harlemgroup.co.uk/"   # SITE URL
WA = "447933997943"

# Who Harlem delivers for. Yodel was renamed InPost in July 2026, and drivers search for both names.
CLIENT = "Yodel, now called InPost"

ORG = {"@type": "Organization", "@id": f"{SITE}#org", "name": "Harlem Group", "legalName": "Harlem Group Ltd",
       "url": SITE, "telephone": "+447933997943", "email": "harlemgroupltd@gmail.com",
       "sameAs": [SITE, "https://www.facebook.com/61596924187472"],
       "logo": f"{SITE}assets/img/logo-mark-512.png"}

sprite = re.search(r'<svg width="0" height="0".*?</svg>\n', Path("index.html").read_text(), re.S).group(0)

def icon(name): return f'<svg class="ic" aria-hidden="true"><use href="#i-{name}"/></svg>'
def tick(name, bold, small): return f'<li><span class="tile" aria-hidden="true">{icon(name)}</span><div><b>{bold}</b><small>{small}</small></div></li>'
def plain(s): return html.unescape(re.sub(r"<[^>]+>", "", s))

def head(root, url, title, desc, og_title, ld, noindex=""):
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
{noindex}<meta name="theme-color" content="#0C2543">
<link rel="icon" href="{root}assets/img/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="{url}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{og_title}">
<meta property="og:image" content="{SITE}assets/img/og-image.png?v=2">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap">
<link rel="stylesheet" href="{root}assets/css/styles.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2).replace("</", "<\\/")}
</script>
</head>
'''

def header(root, back_href, back_text):
    return f'''<a class="skip" href="#main">Skip to content</a>
{sprite}
<header class="site-header" id="top">
  <div class="wrap header-in">
    <a class="brand" href="{root}" aria-label="Harlem Group home">
      <img src="{root}assets/img/logo-horizontal-white.svg" width="191" height="34" alt="Harlem Group">
    </a>
    <a class="back-link" href="{back_href}">{icon("arrow")}{back_text}</a>
  </div>
</header>
'''

def footer(root, towns, wa_msg, wa_text):
    towns_line = ' · '.join(f'<a href="{root}{o["slug"]}/">{o["name"]}</a>' for o in towns)
    return f'''
<footer class="site-footer">
  <div class="wrap legal">
    <p>Drivers: WhatsApp <a href="https://wa.me/{WA}" target="_blank" rel="noopener">07933 997943</a> · Businesses: <a href="mailto:harlemgroupltd@gmail.com">harlemgroupltd@gmail.com</a></p>
    <p class="f-towns">Towns we cover: {towns_line}</p>
    <p class="f-towns"><a href="{root}#about">About Harlem Group</a> · <a href="{root}blog/">Blog</a></p>
    <p>© 2026 Harlem Group Ltd. Registered in England and Wales, company no. 17192003. Registered office: 17 Hilton Road, Leeds, England, LS8 4HB.</p>
  </div>
</footer>

<div class="mobile-bar">
  <a class="btn sky" href="https://wa.me/{WA}" data-wa="{html.escape(wa_msg)}" target="_blank" rel="noopener"><svg class="ic wa" aria-hidden="true"><use href="#i-wa"/></svg>{wa_text}</a>
</div>
<script src="{root}assets/js/main.js" defer></script>
</body>
</html>
'''
