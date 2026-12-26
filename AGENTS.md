# Portfolio Maintenance Rules — mominulhq.github.io

This is a static three-page academic portfolio hosted on GitHub Pages. Apply
every relevant update across the site in one pass so the pages remain consistent.

## Hard Rules
- The only public email allowed is `md_24004641@utp.edu.my`. Never add personal
  email addresses or co-author emails to any file.
- Never add `Co-authored-by` commit trailers.
- Keep `assets/style.css` design tokens, classes, and alignment rules intact.
- Always bold `<strong>M.M. Haque</strong>` in publication author lists on `research.html`.
- Keep labels consistent (`Research Interests`, `Accepted`, `Under review`).
- Never invent DOIs, page numbers, volume/issue numbers, rankings, or dates. Ask
  the user if publication metadata is missing.
- Preserve any future Google Search Console or analytics snippets during edits.
- Remind the user when `cv.pdf` needs re-exporting.

## Three-Page Update Cascade

### Publication submitted, accepted, or published
- `research.html`: Update the entry in `#publications`, status/year attributes,
  verified metadata, links, year grouping, filter counts, page summary, and
  social description. Keep BibTeX metadata verified.
- `index.html`: Update metrics, About, Highlights, News, and featured research
  cards as appropriate.
- `cv.html`: Update the Publications summary and `Last updated:` date.
- For a publication update, verify exact counts: 7 published, 2 accepted, and
  2 under review (11 total), unless the user provides new status information.

### Award, recognition, service, or reviewer role
- `cv.html`: Add the new item at the top of Awards & Service and update
  `Last updated:`.
- `index.html`: Update News, Highlights, and metrics if applicable.

### Position, affiliation, degree, or PhD status
- `index.html`: Update the status pill, About, News, Highlights, and description.
- `cv.html`: Update Experience or Education and `Last updated:`.
- `research.html`: Update affiliation wording where present.
- Remind the user to confirm whether the institutional email or footer location
  should change.

### Mentorship, consulting, or volunteering availability
- Update the advisory, CS/AI project mentoring, collaboration, and volunteering
  services in `cv.html#mentorship` and the corresponding availability line on
  `index.html`.

### Project, skill, or certification
- Add it to the appropriate CV section in `cv.html`, with a non-empty category
  label, and update `Last updated:`.

## Final Checks
1. Verify publication statuses, totals, year headings, and all matching counts
   across `research.html`, `index.html`, and `cv.html`.
2. Confirm only the institutional email is present and no personal or co-author
   email has been added.
3. Confirm no rejected manuscript is described as active.
4. Update `<lastmod>` in `sitemap.xml` after major edits.
5. Summarize changed files and remind the user if `cv.pdf` needs re-exporting.
