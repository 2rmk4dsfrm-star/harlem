"""Builds the blog from tools/posts/. Run through make_town_pages.py, not on its own.

To add a post, save it as tools/posts/<web-address>.html, starting with:
  title: What insurance do I need for parcel delivery?
  description: One sentence for Google.
  date: 2026-12-23
then a blank line, then the post in simple HTML (<p>, <h2>, <ul>). Links start from
the site root, written as {root}, e.g. <a href="{root}leeds/">."""
from datetime import date
from pathlib import Path
from shared import SITE, ORG, icon, head, header, footer

APPLY = "Hi Harlem Group, I'd like to apply to drive.\nVehicle: \nTown: "

def nice(d):
    x = date.fromisoformat(d)
    return f"{x.day} {x:%B %Y}"

def load():
    posts = []
    for f in Path("tools/posts").glob("*.html"):
        meta, body = f.read_text().split("\n\n", 1)
        posts.append(dict(line.split(": ", 1) for line in meta.splitlines()) | {"slug": f.stem, "body": body})
    return sorted(posts, key=lambda p: (p["date"], p["slug"]), reverse=True)

def post_page(p, towns, noindex):
    url = f"{SITE}blog/{p['slug']}/"
    ld = {"@context": "https://schema.org", "@graph": [
        ORG,
        {"@type": "BlogPosting", "headline": p["title"], "description": p["description"], "datePublished": p["date"],
         "mainEntityOfPage": url, "image": f"{SITE}assets/img/og-image.png",
         "author": {"@id": f"{SITE}#org"}, "publisher": {"@id": f"{SITE}#org"}},
        {"@type": "BreadcrumbList", "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "Blog", "item": f"{SITE}blog/"},
          {"@type": "ListItem", "position": 2, "name": p["title"], "item": url}]}]}
    return head("../../", url, f"{p['title']} · Harlem Group", p["description"], p["title"], ld, noindex) + f'''<body class="town-page">
{header("../../", "../", "All posts")}
<main id="main">
<article class="section post">
  <div class="wrap">
    <h1>{p["title"]}</h1>
    <p class="post-date">Harlem Group · <time datetime="{p["date"]}">{nice(p["date"])}</time></p>
{p["body"].replace("{root}", "../../")}
  </div>
</article>
</main>
''' + footer("../../", towns, APPLY, "WhatsApp to apply")

def index_page(posts, towns, noindex):
    url = f"{SITE}blog/"
    ld = {"@context": "https://schema.org", "@graph": [ORG, {"@type": "Blog", "@id": f"{url}#blog", "name": "Harlem Group blog", "url": url, "publisher": {"@id": f"{SITE}#org"}}]}
    items = "".join(f'<li><a href="{p["slug"]}/"><b>{p["title"]}</b><span>{nice(p["date"])}</span>{icon("arrow")}</a></li>' for p in posts)
    return head("../", url, "Delivery Driver Blog · Pay, insurance and routes · Harlem Group",
        "Straight answers for self-employed parcel delivery drivers in Yorkshire: pay, insurance and what the job is like.",
        "Harlem Group blog for delivery drivers", ld, noindex) + f'''<body class="town-page">
{header("../", "../", "Home")}
<main id="main">
<section class="section">
  <div class="wrap">
    <div class="sec-head"><span class="label">Blog</span><h1>Answers for delivery drivers.</h1></div>
    <ul class="post-list">{items}</ul>
  </div>
</section>
</main>
''' + footer("../", towns, APPLY, "WhatsApp to apply")

def build(towns, noindex):
    """Writes the pages and returns (address, date) pairs for the sitemap."""
    posts = load()
    Path("blog").mkdir(exist_ok=True)
    Path("blog/index.html").write_text(index_page(posts, towns, noindex))
    for p in posts:
        d = Path("blog") / p["slug"]; d.mkdir(exist_ok=True)
        (d / "index.html").write_text(post_page(p, towns, noindex))
    return [(f"{SITE}blog/", posts[0]["date"])] + [(f"{SITE}blog/{p['slug']}/", p["date"]) for p in posts]
