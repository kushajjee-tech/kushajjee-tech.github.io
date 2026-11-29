# kushajjee-tech.github.io

Personal portfolio, served as static files by GitHub Pages (`main`, root). Plain HTML, CSS and a little vanilla JS: nothing runs on deploy.

## Layout
- `index.html`, `work/<slug>/index.html`, `404.html`, `sitemap.xml`, `robots.txt`: generated, committed.
- `content-drafts/`: the copy. `home.md` plus one Markdown file per case study. Edit these.
- `tools/build.py`: renders the copy to HTML. `tools/diagrams.py`, `tools/casediagrams.py` and `tools/visuals.py`: generate the inline SVG diagrams.
- `assets/`: CSS, JS, self-hosted fonts (Newsreader, Inter, JetBrains Mono), images.

## Change something
```bash
pip install markdown        # once
python3 tools/diagrams.py && python3 tools/casediagrams.py && python3 tools/visuals.py   # only if a diagram changed (each draws a wide and a phone version)
python3 tools/build.py
python3 -m http.server 8000 # preview at http://localhost:8000
```
Commit the generated files with the copy.

## Rules
- Old v1 links (`/#axiamatic-aim`, `/#ai-onboarding`, `/#rest-connectors`) are redirected by a small inline script in `index.html`.
- Other repos own these paths: `/hireloop-prototype/`, `/mystic-trinity-retreat/`, `/TaskForDT/`. Don't create folders with those names here.
- The previous site is tagged `v1-final`.
