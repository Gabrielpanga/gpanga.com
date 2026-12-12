"""Regenerate site/ with Python 3 and Pandoc."""

import re
import subprocess
from html import escape
from pathlib import Path

root = Path("site")
base = "https://www.gpanga.com"
name = "Gabriel Pan Gantes"
bio = "Co-founder and CTO at Pluggy (YC S21). I build financial tools for Brazil and Argentina."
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
<meta property="og:image" content="{base}/assets/dusk.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/gabriel.png">
<link rel="stylesheet" href="/style.css">
<script defer src="/clock.js"></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><nav class="wrap">
<a class="brand" aria-label="Gabriel Pan Gantes home" href="/"><img src="/assets/gabriel.png" alt="" width="36" height="36">gpanga</a>
<a href="/#projects">Projects</a><a href="/#writing">Writing</a><a href="/snippets/">Snippets</a>
</nav></header>
<main id="main">{body}</main>
<footer class="wrap"><span>© Gabriel Pan Gantes</span><a href="https://www.linkedin.com/in/gabrielpangantes">Get in touch ↗</a></footer>
</body></html>
"""
    )


hero = """<div class="hero">
<div class="wrap">
<div class="where"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 10Q20 15 12 22Q4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.6"/></svg>Buenos Aires, AR <span id="clock"></span></div>
<h1>Gabriel Pan Gantes<span>.</span></h1>
<p>Co-founder &amp; CTO at <a href="https://www.pluggy.ai/">Pluggy</a> <a class="yc" href="https://www.ycombinator.com/companies/pluggy">(YC S21)</a>.<br>I build financial tools for Brazil and Argentina.</p>
<div class="social">
<a href="https://github.com/Gabrielpanga" aria-label="GitHub"><svg viewBox="0 0 24 24"><path d="M12 .5a11.8 11.8 0 0 0-3.7 23c.6.1.8-.2.8-.6v-2.2c-3.3.7-4-1.4-4-1.4-.5-1.4-1.3-1.8-1.3-1.8-1.1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.9 2.8 1.4 3.5 1 .1-.7.4-1.2.8-1.5-2.7-.3-5.5-1.3-5.5-5.9 0-1.3.5-2.4 1.3-3.2-.1-.3-.6-1.6.1-3.2 0 0 1-.3 3.3 1.2a11 11 0 0 1 6 0C17.5 4.9 18.5 5.2 18.5 5.2c.7 1.6.2 2.9.1 3.2.8.8 1.3 1.9 1.3 3.2 0 4.6-2.8 5.6-5.5 5.9.5.4.8 1.1.8 2.2v3.2c0 .4.2.7.8.6A11.8 11.8 0 0 0 12 .5"/></svg></a>
<a href="https://www.linkedin.com/in/gabrielpangantes" aria-label="LinkedIn"><svg viewBox="0 0 24 24"><path fill-rule="evenodd" d="M2 1H22Q23 1 23 2V22Q23 23 22 23H2Q1 23 1 22V2Q1 1 2 1M4 9H7.3V20H4ZM3.8 5.6a1.9 1.9 0 1 0 3.8 0 1.9 1.9 0 1 0-3.8 0M10 9V20H13.3V14Q13.3 11.7 15.2 11.7T17 14V20H20.4V13Q20.4 8.7 16.6 8.7Q14.3 8.7 13.2 10.5V9Z"/></svg></a>
<a href="https://x.com/gpangantes" aria-label="X"><svg viewBox="0 0 24 24"><path fill-rule="evenodd" d="M1 2H7.8L13.5 9.6L20 2H22.6L14.7 11.1L23 22H16.3L10.3 14.1L3.4 22H.9L9.1 12.5ZM4.7 3.8L17.2 20.3H19.3L6.9 3.8Z"/></svg></a>
</div></div></div>"""

projects = [
    (
        "Pluggy",
        "One API to connect apps to Brazilian banks and brokerages.",
        "https://www.pluggy.ai/",
    ),
    (
        "Peakly",
        "I built Peakly to bring invoicing and accounting together for Argentine businesses.",
        "https://peakly.ar/",
    ),
    (
        "Cuidarnos",
        "A marketplace where families in Argentina can find caregivers.",
        "https://cuidarnos.com.ar/",
    ),
    (
        "Supaprode",
        "A World Cup prediction pool I built with Supabase.",
        "https://github.com/Gabrielpanga/supaprode",
    ),
]
work = '<section id="projects"><h2>Projects</h2>'
for project, summary, href in projects:
    icon = (
        f'<img alt="" src="/assets/{project.lower()}.svg">'
        if project != "Supaprode"
        else "⚽"
    )
    work += f'<a class="row" href="{href}"><span class="logo {project}">{icon}</span><span><strong>{project}</strong><small>{summary}</small></span><span class="arrow" aria-hidden="true">↗</span></a>'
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
        intro = f'<a href="/{folder}/">← {label}</a><h1>{escape(title)}</h1><aside>Archive · {date or "Code snippet"} · Examples reflect the tools available when written.</aside>'
        page(path, title, f"<article>{intro}{html}</article>", summary)
        detail = (
            f"<time>{date[:4]}</time>" if date else f"<small>{escape(summary)}</small>"
        )
        rows.append(
            f'<a class="row" href="{path}"><span>{escape(title)}{detail if not date else ""}</span>{detail if date else ""}<span aria-hidden="true">→</span></a>'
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
    + f'<div class="wrap">{work}<section id="writing"><h2>Writing</h2>{lists["blog"]}<a class="more" href="/snippets/">Browse code snippets →</a></section></div>',
    home=True,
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
