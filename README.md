# gpanga.com

[Live site](https://www.gpanga.com/) · [Source](https://github.com/Gabrielpanga/gpanga.com)

## Local preview

Run `python3 -m http.server 4891 --bind 127.0.0.1 --directory site` and visit
[localhost](http://127.0.0.1:4891/). Only `site/` is public.

Edit the profile and project list in [build.py](build.py), articles under
[data/blog](data/blog), snippets under [data/snippets](data/snippets), and
styles in [site/style.css](site/style.css). Run `python3 build.py` with
Pandoc 3.8+ and commit the resulting HTML and sitemap alongside the sources.
Remove obsolete output directories manually if renaming a slug.
The renderer supports trusted Markdown and the legacy Image and Step blocks.
It does not execute MDX. Hosting requires no application runtime or secrets.

## 2026-12-12 · Redesign

Local draft based on [the previous site](https://github.com/Gabrielpanga/gpanga.com/tree/1c7251f),
[GitHub](https://github.com/Gabrielpanga), [YC](https://www.ycombinator.com/companies/pluggy),
[Pluggy](https://www.pluggy.ai/), [Peakly](https://peakly.ar/),
[Cuidarnos](https://cuidarnos.com.ar/) and [Supaprode](https://github.com/Gabrielpanga/supaprode).
The navigation borrows the short bio and chronological writing index approach from
[Lee Robinson](https://leerob.com/) and [Guillermo Rauch](https://rauchg.com/).
The project selection draws on [Pieter Levels](https://levels.io/).

Preserved the two posts and four snippets. The former startup-engineer link
returned 404 and had no article in main. Vercel routes that path and the retired
newsletter to the writing index. The old APIs and subscription form are retired.

Before release, review copy and preview on Vercel with the static settings in
[vercel.json](vercel.json). Check for project-level build overrides, verify redirects
and confirm that no other service needs the old APIs. Production remains unchanged
until explicitly approved. Review obsolete service credentials separately.
