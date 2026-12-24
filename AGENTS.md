# Portfolio Maintenance Rules — mominulhq.github.io

This is a static HTML academic portfolio hosted on GitHub Pages.
Whenever the user gives an update (paper submitted/accepted/published, award,
new role, project, skill, certification, link, or availability change), apply
ALL matching updates across the repository in one pass so no page goes out of sync.

## Hard Rules
- Public website email is strictly `md_24004641@utp.edu.my`. NEVER add
  `mdmominulhq@outlook.com`, `mdmominulhq@gmail.com`, or co-author emails to any file.
- Keep `assets/style.css` design tokens, classes, and alignment rules intact.
- Always bold `<strong>M.M. Haque</strong>` in author lists on `publications.html`.
- Keep consistent labels (`Research Interests`, `Accepted`, `Under review`).
- Never invent DOIs, page numbers, volume/issue numbers, rankings, or dates.
  If a field is missing, ask the user before adding it.
- Always remind the user if `cv.pdf` needs re-exporting.

## Update Cascade Rules

### Availability for mentorship, consulting, or volunteering
- If availability for paid mentorship, consulting, or volunteering changes, update both
  `contact.html#mentorship` and the corresponding link or line on `index.html`.

### 1. New paper submitted (Under review)
- `publications.html`: Add `<div class="pub" data-status="review">` under `#accepted`
  with `<span class="status-chip review">Under review</span>` (plus code link if given).
  Update `.tagline`, `.filter-bar` counts, and `og:description`.
- `index.html`: Update `.metrics-grid`, `About`, and `Highlights` counts.
- `cv.html`: Update `Publications` summary paragraph and `Last updated:` date.

### 2. Paper accepted
- `publications.html`: Update/add entry with `data-status="accepted"` and
  `<span class="status-chip accepted">Accepted</span>` (note `(to be presented)`
  for conferences awaiting presentation). Update `.tagline`, `.filter-bar`, and `og:description`.
- `index.html`: Update `.metrics-grid`, `About`, `Highlights`, prepend to `.news-list`
  (keep latest 4–5 items), and update matching `.grid-2` card metadata if featured.
- `research.html`: Update the matching `#id` thread (or add a new thread + `.jump-nav` link).
- `cv.html`: Update `Publications` summary paragraph and `Last updated:` date.

### 3. Paper published (DOI / volume / pages available)
- `publications.html`: Move entry into `#published` under the exact
  `<p class="pub-year" data-year="YYYY">YYYY</p>` heading (newest year on top).
  Set `data-status="published" data-year="YYYY"`, remove status chip, add DOI/code links,
  and add a `<details class="bibtex">` block with copy button using only verified metadata.
  Update `.tagline`, `.filter-bar`, and `og:description`.
- `index.html`: Update `.metrics-grid`, prepend to `.news-list`, update `About`,
  `Highlights`, and matching `.grid-2` card tag/venue.
- `research.html`: Update matching thread and add DOI link.
- `cv.html`: Update `Publications` summary paragraph and `Last updated:` date.

### 4. New award, recognition, or service/reviewer role
- `cv.html`: Add row at the top of `#awards` (newest first) and update `Last updated:`.
- `index.html`: Prepend to `.news-list`, update `Highlights`, and update `.metrics-grid` if applicable.

### 5. New position, affiliation, degree, or PhD status change
- `index.html`: Update `.status-pill`, `About`, `.news-list`, `Highlights`, and `<meta name="description">`.
- `cv.html`: Update `Experience` or `Education` and `Last updated:`.
- `research.html`: Update affiliation wording if mentioned.
- `contact.html`: Update hero `.tagline`, `<meta name="description">`, and `og:description`.
- Remind the user if `md_24004641@utp.edu.my` or the footer location should change.

### 6. New project, skill, or certification
- `cv.html`: Add under `Selected Projects`, `Technical Skills`, or `Certifications`
  with a short category label in `<th>` (never leave `<th></th>` empty). Update `Last updated:`.

## Final Checks Before Finishing
1. Count every `.pub` by `data-status` in `publications.html` and verify exact matches in
   `.filter-bar`, `.tagline`, `og:description`, `index.html` (`.metrics-grid`, `About`,
   `Highlights`), and `cv.html` (`Publications` summary).
2. Confirm every `.pub` sits under the right `.pub-year` heading.
3. Confirm neither `mdmominulhq@outlook.com` nor `mdmominulhq@gmail.com` appears in any file.
4. Summarize every file changed and note if `cv.pdf` should be re-exported.
