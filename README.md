# mominulhq.github.io

Academic website of Md Mominul Haque: <https://mominulhq.github.io/>

Plain HTML, CSS and a few lines of JavaScript, served by GitHub Pages. The pages are generated from
data by `build.py`, which needs only Python 3.9+ and no packages.

## Update the site

1. Edit the data in `content/`, or the prose in `templates/`.
2. Run `python build.py`. This rewrites the HTML and `sitemap.xml`.
3. Preview with `python -m http.server`, then open <http://localhost:8000>.
4. Commit the sources together with the generated files.

| To change | Edit |
|---|---|
| A paper, its status, DOI or BibTeX | `content/publications.json` |
| Positions, education, service | `content/background.json` |
| Software and projects | `content/projects.json` |
| Email, profiles, menu, "updated" date | `content/site.json` |
| Wording of a page | `templates/<page>.html` |
| Colours, type, layout, print style | `assets/css/site.css` |

When a paper changes status, edit `status` (`review`, `accepted` or `published`) and add its `year`,
`doi` and `bibtex`. Every count, the home page chart, the publication list and the search data follow from that.

Do not edit the root `.html` files or `sitemap.xml` by hand: the next build overwrites them.
`python build.py --check` reports whether the pages match their sources.

Fonts are STIX Two Text and Hanken Grotesk, both under the SIL Open Font License (`assets/fonts/OFL.txt`).

## Privacy

This repository and its history are public. Keep only research information here: no CV file, registration
or student numbers, grades, exact employment dates, certificate links, home town or personal email.
