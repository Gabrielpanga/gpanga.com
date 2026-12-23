"""Regenerate site/ with Python 3 and Pandoc."""

import re
import subprocess
from html import escape
from pathlib import Path

root = Path("site")
base = "https://www.gpanga.com"
name = "Gabriel Pan Gantes"
bio = "Gabriel Pan Gantes, tech entrepreneur & angel investor. Tech Cofounder at Pluggy.ai (YC S21). Projects, writing and code."
urls = []


def page(path, title, body, description=bio, home=False):
    title = escape(title + " · " + name if title else name)
    url = base + path
    if path != "/404":
        urls.append(url)
    file = root / (
        "index.html"
        if home
        else path[1:] + "/index.html" if path != "/404" else "404.html"
    )
    file.parent.mkdir(exist_ok=True, parents=True)
    ask_link = '<a href="/ask/">Ask this site</a>' if home else ""
    coast = '<img class="coast" src="/assets/coast.svg" alt="Vicente López and El Masnou">' if home else ""
    file.write_text(
        f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{base}/assets/gabriel-color.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/gabriel-color.png">
<link rel="stylesheet" href="/style.css">
<script defer src="/clock.js"></script>
</head>
<body{' class="home"' if home else ''}>
<a class="skip" href="#main">Skip to content</a>
<header><a class="identity" href="/" aria-label="Home">gpanga<span>✳</span></a>
<nav aria-label="Social links"><a href="https://github.com/Gabrielpanga">GitHub</a><a href="https://www.linkedin.com/in/gabrielpangantes">LinkedIn</a><a href="https://x.com/gpangantes">X ↗</a></nav></header>
<main id="main">{body}</main>
<footer><span>Buenos Aires · <span id="clock"></span> ART</span>{ask_link}<a href="https://www.linkedin.com/in/gabrielpangantes">Get in touch ↗</a></footer>{coast}
</body></html>
"""
    )


hero = """<script defer src="/motion.js"></script>
<div class="intro">
<div class="copy"><h1>Gabriel<br>Pan <i>Gantes</i></h1>
<p>Tech entrepreneur &amp; angel investor.<br> Tech Cofounder at <a href="https://www.pluggy.ai/">Pluggy.ai</a> (<a href="https://www.ycombinator.com/companies/pluggy">YC&nbsp;S21</a>).</p></div>
<figure>
<img class="portrait" alt="Illustrated portrait of Gabriel Pan Gantes" src="/assets/gabriel-color.png" width="1254" height="1254">
<canvas aria-hidden="true"></canvas>
</figure></div>
<div class="tabs" hidden><button aria-pressed="true" aria-controls="about">About me</button><button aria-pressed="false" aria-controls="projects">Projects</button><button aria-pressed="false" aria-controls="writing">Writing</button><button aria-pressed="false" aria-controls="snippets">Snippets</button></div>
<section class="panel" id="about">
<h2>About me</h2>
<p>¡Hola! I’m Gabriel, from Buenos Aires. I cofounded <a href="https://www.pluggy.ai/">Pluggy</a> in Brazil, where I lead product and engineering. I also work on <a href="https://peakly.ar/">Peakly</a>, invoicing and accounting software for businesses in Argentina.</p>
<p>If you scroll down, that’s Vicente López on the left and El Masnou on the right. I skipped a bit of the Atlantic :)</p>
<div class="stories">
<button id="shuffle" hidden aria-controls="story" aria-label="Show another story"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="4" fill="none" stroke="currentColor" stroke-width="1.7"/><circle cx="8" cy="8" r="1.6"/><circle cx="16" cy="16" r="1.6"/><circle cx="12" cy="12" r="1.6"/></svg>Another story</button>
<div id="story" aria-live="polite" aria-atomic="true">
<p>🏆 In 2023 I entered a Supabase hackathon with <a href="https://github.com/Gabrielpanga/supa0sql">Supa0SQL</a>. You’d ask something like “How much did we sell each month?” and get a chart back. I won <a href="https://supabase.com/blog/launch-week-7-hackathon-winners#most-technically-impressive">Most technically impressive</a>.</p>
<p hidden><span class="era">PRE AI · 2022</span> I made a <a href="https://github.com/Gabrielpanga/supaprode">prode</a> for the office. We’d each guess the score of every World Cup match. Anyone get that final right? 🇦🇷</p>
<p hidden><span class="era">PRE AI · 2021</span> At Pluggy we <a href="/blog/semantic-release-dotnet/">automated .NET releases</a>. If we merged a commit starting with <code>fix:</code>, GitHub Actions published a patch to NuGet.</p>
</div></div>
</section>
"""

projects = [
    ("Pluggy", "Open Finance APIs for Brazil", "https://www.pluggy.ai/"),
    (
        "Peakly",
        "Invoicing and accounting for Argentine businesses",
        "https://peakly.ar/",
    ),
    (
        "Supa0SQL",
        "Supabase Hackathon winner · Most technically impressive",
        "https://supabase.com/blog/launch-week-7-hackathon-winners#most-technically-impressive",
    ),
    ("Cuidarnos", "Helping families find caregivers", "https://cuidarnos.com.ar/"),
    (
        "Supaprode",
        "A prediction pool for the 2022 World Cup",
        "https://github.com/Gabrielpanga/supaprode",
    ),
]
work = '<section class="panel" id="projects"><h2>Projects</h2>'
for project, summary, href in projects:
    icon = {"Supaprode": "⚽", "Supa0SQL": "🏆"}.get(
        project, f'<img alt="" src="/assets/{project.lower()}.svg">'
    )
    badge = '<span class="era">PRE AI</span> ' if project == "Supaprode" else ""
    work += f'<a class="row" href="{href}"><span class="logo {project}">{icon}</span><b>{project}</b><small>{badge}{summary}</small><span class="arrow" aria-hidden="true">↗</span></a>'
work += "</section>"
lists = {}
for folder, label in [("blog", "Writing"), ("snippets", "Snippets")]:
    rows = []
    for source in sorted(Path("data", folder).glob("*.mdx"), reverse=True):
        _, meta, body = source.read_text().split("---", 2)
        info = dict(re.findall(r'^([a-zA-Z]+): "(.*)"', meta, re.M))
        title = info["title"]
        summary = info.get("description") or info["summary"]
        date = info.get("publishedAt", "")
        year = info.get("exampleYear", date[:4])
        archive_date = (
            f"Code example from {year}"
            if "exampleYear" in info
            else date or "Code snippet"
        )
        path = "/" + folder + "/" + source.stem + "/"
        body = re.sub(
            r"<Image\s+alt=\{.(.*?).\}\s+src=\{`(.*?)`\}[^>]+/>", r"![\1](\2)", body
        )
        body = re.sub(r'<Step number=\{(\d+)\} title="(.*?)" />', r"### \1. \2", body)
        html = subprocess.check_output(
            ["pandoc", "-f", "gfm", "-t", "html5", "--syntax-highlighting=none"],
            input=body,
            text=True,
        )
        html = "\n".join(line.rstrip() for line in html.splitlines())
        badge = (
            f'<span class="era">{escape(info["era"])}</span> ' if "era" in info else ""
        )
        intro = f'<a href="/{folder}/">← {label}</a><h1>{escape(title)}</h1><aside>{badge}Archive · {archive_date} · Examples reflect the tools available when written.</aside>'
        page(path, title, f"<article>{intro}{html}</article>", summary)
        detail = f"<time>{year}</time>" if date else f"<small>{escape(summary)}</small>"
        rows.append(
            f'<a class="row" href="{path}"><span>{badge}{escape(title)}{detail if not date else ""}</span>{detail if date else ""}<span aria-hidden="true">→</span></a>'
        )
    lists[folder] = "".join(rows)
    page(
        "/" + folder + "/",
        label,
        f'<div class="wrap inner"><h1>{label}</h1>{lists[folder]}</div>',
        label + " by " + name,
    )
page(
    "/",
    "",
    hero
    + f'{work}<section class="panel" id="writing"><h2>Writing</h2>{lists["blog"]}</section><section class="panel" id="snippets"><h2>Snippets</h2>{lists["snippets"]}</section>',
    home=True,
)
page(
    "/ask/",
    "Ask this site",
    Path("data/ask.html").read_text(),
    "Find answers about Gabriel’s projects, articles and code snippets, with links to the sources.",
)
page(
    "/404",
    "Page not found",
    '<div class="wrap inner"><h1>Page not found</h1><a href="/">← Back home</a></div>',
)
(root / "sitemap.xml").write_text(
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    + "".join(f"<url><loc>{url}</loc></url>" for url in urls)
    + "</urlset>"
)
