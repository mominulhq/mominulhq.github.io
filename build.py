#!/usr/bin/env python3
"""Render the site from content/ and templates/. Standard library only.

    python build.py          write the HTML pages and sitemap.xml
    python build.py --check  exit 1 if the committed pages are out of date
"""
import hashlib
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ME = "M.M. Haque"
STATUS = {"published": "Published", "accepted": "Accepted", "review": "Under review"}
WORDS = "zero one two three four five six seven eight nine ten eleven twelve".split()


def load(name):
    return json.loads((ROOT / "content" / f"{name}.json").read_text(encoding="utf-8"))


SITE, PUBS, CV, PROJECTS = (load(n) for n in ("site", "publications", "background", "projects"))
PERSON_ID = SITE["url"] + "#person"

# page: (title, menu name, description)
PAGES = {
    "index.html": ("Md Mominul Haque | Computer Vision Researcher at UTP", None,
                   "Md Mominul Haque is a Research Scientist at Universiti Teknologi PETRONAS working on person "
                   "re-identification, multi-object tracking, medical imaging and explainable AI."),
    "research.html": ("Computer Vision Research and Code | Md Mominul Haque", "Research",
                      "Research by Md Mominul Haque on person re-identification and tracking, retinal image "
                      "segmentation, low-light vision and efficient deep learning, with open code."),
    "publications.html": ("Publications and BibTeX | Md Mominul Haque", "Publications", None),  # uses the counts
    "cv.html": ("About and Academic Background | Md Mominul Haque", "About",
                "Academic background of Md Mominul Haque, Research Scientist in computer vision at Universiti "
                "Teknologi PETRONAS: positions, education and professional service."),
    "contact.html": ("Contact and Collaboration | Md Mominul Haque", "Contact",
                     "Contact Md Mominul Haque about research collaboration, 2027 PhD, R&D and lecturer "
                     "opportunities, or technical advisory in computer vision and AI."),
    "404.html": ("Page not found | Md Mominul Haque", "Page not found", "This page does not exist."),
}


# ---------- helpers ----------

def fill(template, values):
    """Replace {{key}}; an unknown key is an error, never silent output."""
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values[m.group(1)], template)


def nowrap(text):
    """Keep 're-ID' from splitting at its hyphen."""
    return escape(text).replace("re-ID", '<span class="nb">re-ID</span>')


def count(status=None):
    return sum(status in (None, p["status"]) for p in PUBS)


def word(n):
    return WORDS[n] if n < len(WORDS) else str(n)


def asset(path):
    """Asset URL with a content hash, so browsers refetch only what changed."""
    data = (ROOT / path).read_bytes().replace(b"\r\n", b"\n")
    return f"/{path}?v={hashlib.sha256(data).hexdigest()[:8]}"


def link(url, label, cls=""):
    return f'<a href="{escape(url)}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{escape(label)}</a>'


# ---------- publications ----------

def bibtex(p):
    b = p["bibtex"]
    fields = {"author": b["author"], "title": b.get("title", p["title"])}
    fields.update({k: b[k] for k in ("journal", "booktitle", "volume", "number", "pages") if k in b})
    fields.update(year=str(p["year"]), doi=p["doi"])
    body = ",\n".join(f"  {k:<9} = {{{v}}}" for k, v in fields.items())
    return f"@{b['type']}{{{b['key']},\n{body}\n}}"


def authors(p):
    return ", ".join(f"<strong>{a}</strong>" if a == ME else escape(a) for a in p["authors"])


def venue(p):
    parts = [f"<cite>{escape(p['venue'])}</cite>"]
    parts += [escape(p[k]) for k in ("detail", "rank") if k in p]
    return ", ".join(parts)


def pub_entry(p):
    title = escape(p["title"])
    if "doi" in p:
        title = f'<a href="https://doi.org/{p["doi"]}">{title}</a>'
    tags = "" if p["status"] == "published" else f'<span class="tag">{STATUS[p["status"]]}</span>'
    if "award" in p:
        tags += f'<span class="tag">{escape(p["award"])}</span>'
    extras = [link(p[k], label) for k, label in (("code", "Code"), ("data", "Review data")) if k in p]
    if "doi" in p:
        extras.insert(0, link(f"https://doi.org/{p['doi']}", "DOI"))
    links = f'<p class="links">{"".join(extras)}</p>' if extras else ""
    cite = ""
    if "bibtex" in p:
        cite = (f'<details class="bibtex"><summary>BibTeX</summary><div>'
                f'<button type="button" class="copy" data-copy="bib-{p["id"]}">Copy</button>'
                f'<pre id="bib-{p["id"]}" tabindex="0">{escape(bibtex(p))}</pre></div></details>')
    return (f'<li class="pub" id="{p["id"]}"><h3>{title}</h3>'
            f'<p class="authors">{authors(p)}</p><p class="venue">{venue(p)}</p>'
            f'<div class="pub-actions">{tags}{links}{cite}</div></li>')


def pub_groups():
    keys = ["review"] + sorted({p["year"] for p in PUBS if "year" in p}, reverse=True)
    out = []
    for key in keys:
        items = [p for p in PUBS if p.get("year", "review") == key]
        heading = "In review" if key == "review" else str(key)
        out.append(f'<section class="split year" id="y-{key}"><h2>{heading}</h2>'
                   f'<ol class="pubs">{"".join(map(pub_entry, items))}</ol></section>')
    return "\n".join(out)


def pub_map():
    """Theme by year table: the whole record on one screen."""
    years = sorted({p["year"] for p in PUBS if "year" in p})
    cols = [(y, str(y)) for y in years] + [("review", "In review")]
    head = "".join(f'<th scope="col">{label}</th>' for _, label in cols)
    rows = []
    for t in SITE["themes"]:
        cells = ""
        for key, label in cols:
            marks = "".join(
                f'<a class="mark {p["status"]}" href="publications.html#{p["id"]}" title="{escape(p["title"])}">'
                f'{nowrap(p["short"])}<span class="sr">, {STATUS[p["status"]].lower()}</span></a>'
                for p in PUBS if p["theme"] == t["id"] and p.get("year", "review") == key)
            cells += f'<td data-label="{label}">{marks}</td>' if marks else "<td></td>"
        rows.append(f'<tr><th scope="row"><a href="research.html#{t["id"]}">{t["name"]}</a></th>{cells}</tr>')
    return (f'<table class="map"><caption class="sr">Papers by research theme and year</caption>'
            f'<thead><tr><td></td>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table>')


def theme_papers(theme):
    items = "".join(
        f'<li><a href="publications.html#{p["id"]}">{escape(p["short"])}</a> '
        f'<span>{p["year"] if p["status"] == "published" else STATUS[p["status"]]}</span></li>'
        for p in PUBS if p["theme"] == theme)
    return f'<ul class="papers" aria-label="Papers in this thread">{items}</ul>'


# ---------- background and lists ----------

def record(section):
    rows = []
    for r in CV[section]:
        what = escape(r["what"])
        where = f'<span class="where">{re.sub(r"(\d+–\d+)", r'<span class="nb">\1</span>', escape(r["where"]))}</span>' if "where" in r else ""
        note = f'<span class="note">{r["note"]}</span>' if "note" in r else ""  # notes may hold links
        rows.append(f'<div><dt>{escape(r["when"])}</dt><dd><span class="what">{what}</span>{where}{note}</dd></div>')
    return f'<dl class="record">{"".join(rows)}</dl>'


def projects():
    rows = []
    for p in PROJECTS:
        name = link(p["url"], p["name"]) if "url" in p else escape(p["name"])
        extra = f' <a href="{p["extra"]["url"]}">{p["extra"]["label"]}</a>.' if "extra" in p else ""
        rows.append(f'<li><h3>{name}</h3><p class="tech">{escape(p["tech"])}</p><p>{escape(p["text"])}{extra}</p></li>')
    return f'<ul class="projects">{"".join(rows)}</ul>'


def profiles(notes=False):
    items = "".join(f'<li><a href="{escape(p["url"])}" rel="me">{p["name"]}</a>'
                    + (f'<span>{p["note"]}</span>' if notes else "") + "</li>" for p in SITE["profiles"])
    return f'<ul class="{"profiles" if notes else "inline-links"}">{items}</ul>'


def article_schema(p):
    """schema.org record for a paper that has a DOI."""
    b = p["bibtex"]
    journal = b["type"] == "article"
    venue = {"@type": "Periodical" if journal else "Book", "name": p["venue"]}
    if journal:
        venue = {"@type": "PublicationIssue", "issueNumber": b["number"],
                 "isPartOf": {"@type": "PublicationVolume", "volumeNumber": b["volume"], "isPartOf": venue}}
    return {"@type": "ScholarlyArticle", "@id": f"{SITE['url']}publications.html#{p['id']}",
            "headline": p["title"], "name": p["title"], "datePublished": str(p["year"]),
            "author": [{"@id": PERSON_ID, "@type": "Person", "name": SITE["name"]} if a == ME
                       else {"@type": "Person", "name": a} for a in p["authors"]],
            "isPartOf": venue, "pagination": b["pages"].replace("--", "-"),
            "url": f"https://doi.org/{p['doi']}", "sameAs": f"https://doi.org/{p['doi']}",
            "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": p["doi"]}}


def schema(page, title, description):
    """Structured data that tells search engines who this is and what each page holds."""
    url = SITE["url"] + ("" if page == "index.html" else page)
    person = {"@type": "Person", "@id": PERSON_ID, "name": SITE["name"],
              "alternateName": ["Mominul Haque", "M. M. Haque"], "url": SITE["url"],
              "image": SITE["url"] + "assets/img/portrait-1240.jpg", "jobTitle": SITE["role"],
              "email": "mailto:" + SITE["email"],
              "worksFor": {"@type": "CollegeOrUniversity", "name": SITE["affiliation"], "url": "https://www.utp.edu.my/"},
              "alumniOf": [{"@type": "CollegeOrUniversity", "name": n}
                           for n in ("Universiti Teknologi PETRONAS", "Stamford University Bangladesh")],
              "award": CV["awards"],
              "knowsAbout": ["Computer vision", "Deep learning", "Explainable AI", "Medical image segmentation",
                             "Person re-identification", "Multi-object tracking"],
              "sameAs": [p["url"] for p in SITE["profiles"]]}
    website = {"@type": "WebSite", "@id": SITE["url"] + "#website", "url": SITE["url"], "name": SITE["name"],
               "inLanguage": "en", "publisher": {"@id": PERSON_ID}}
    kind = {"index.html": "ProfilePage", "publications.html": "CollectionPage", "cv.html": "ProfilePage",
            "contact.html": "ContactPage"}.get(page, "WebPage")
    this = {"@type": kind, "@id": url + "#page", "url": url, "name": title, "description": description,
            "isPartOf": {"@id": website["@id"]}, "inLanguage": "en", "dateModified": SITE["updated"],
            "mainEntity" if kind == "ProfilePage" else "about": {"@id": PERSON_ID}}
    graph = [person, website, this]
    if page != "index.html":
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE["url"]},
            {"@type": "ListItem", "position": 2, "name": PAGES[page][1], "item": url}]})
    if page == "publications.html":
        papers = [article_schema(p) for p in PUBS if "doi" in p]
        this["mainEntity"] = {"@type": "ItemList", "numberOfItems": len(papers), "itemListElement": [
            {"@type": "ListItem", "position": i, "item": a} for i, a in enumerate(papers, 1)]}
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return f'<script type="application/ld+json">{data.replace("</", "<\\/")}</script>'


# ---------- output ----------

def render():
    published, accepted, review = (count(s) for s in STATUS)
    tally = f"{word(published)} published, {word(accepted)} accepted and {word(review)} under review"
    year, month, _ = SITE["updated"].split("-")
    months = "January February March April May June July August September October November December".split()
    values = {
        **{k: escape(SITE[k]) for k in ("name", "role", "affiliation", "location", "email", "booking")},
        "total_word": word(count()).capitalize(), "tally": tally, "tally_cap": tally.capitalize(),
        "n_published": str(published), "n_accepted": str(accepted), "n_review": str(review),
        "scholar": escape(SITE["profiles"][0]["url"]),
        "updated": f"{months[int(month) - 1]} {year}", "copyright_year": year,
        "pub_map": pub_map(), "pub_groups": pub_groups(), "projects": projects(),
        "profiles": profiles(), "profiles_full": profiles(notes=True),
        "css": asset("assets/css/site.css"), "js": asset("assets/js/site.js"),
        **{f"papers_{t['id'].replace('-', '_')}": theme_papers(t["id"]) for t in SITE["themes"]},
        **{f"cv_{s}": record(s) for s in CV if s != "awards"},
    }
    base = (ROOT / "templates/base.html").read_text(encoding="utf-8")
    out = {}
    for page, (title, _, description) in PAGES.items():
        nav = "".join(f'<li><a href="/{n["href"]}"{" aria-current=page" if n["href"] == page else ""}>{n["label"]}</a></li>'
                      for n in SITE["nav"])
        description = description or f"{word(count()).capitalize()} papers by {SITE['name']} in computer vision and deep learning: {tally}. With DOIs, code and BibTeX."
        hidden = page == "404.html"

        def compose(template):
            main = fill((ROOT / "templates" / template).read_text(encoding="utf-8"), values)
            return fill(base, {
                **values, "nav": nav, "main": main, "page": page.removesuffix(".html"),
                "title": escape(title), "description": escape(description),
                "canonical": SITE["url"] + ("" if page == "index.html" else page),
                "robots": "noindex" if hidden else "index, follow, max-image-preview:large, max-snippet:-1",
                "og_type": "profile" if page == "index.html" else "website",
                "schema": "" if hidden else schema(page, title, description)})

        out[page] = compose(page)
    urls = ["" if p == "index.html" else p for p in PAGES if p != "404.html"]
    out["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
                          ' xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
                          + "".join(f"  <url><loc>{SITE['url']}{u}</loc><lastmod>{SITE['updated']}</lastmod>"
                                    + (f"<image:image><image:loc>{SITE['url']}assets/img/portrait-1240.jpg</image:loc></image:image>" if not u else "")
                                    + "</url>\n" for u in urls)
                          + "</urlset>\n")
    return out


def main():
    pages = render()
    if "--check" in sys.argv:
        stale = [n for n, t in pages.items()
                 if not (ROOT / n).exists() or (ROOT / n).read_text(encoding="utf-8") != t]
        sys.exit(f"Out of date, run build.py: {', '.join(stale)}" if stale else 0)
    for name, text in pages.items():
        (ROOT / name).write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {len(pages)} files; {count()} papers ({', '.join(f'{count(s)} {s}' for s in STATUS)})")


if __name__ == "__main__":
    main()
