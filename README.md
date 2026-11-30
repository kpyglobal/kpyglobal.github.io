# kristenyang.com

Personal academic site of Kristen Pin-Chun Yang. Plain HTML, CSS and JavaScript. No build step, no dependencies.

## Preview locally

```bash
cd ~/Documents/"github projects"/kristenyang-site
python3 -m http.server 8000
```

Open http://localhost:8000. Press Ctrl+C in the terminal to stop.

## Files

| File | What it is |
| --- | --- |
| `index.html`, `about.html`, `research.html`, `teaching.html`, `publications.html`, `cv.html` | One page each. Edit the text between `<main id="main">` and `</main>`. |
| `site.css` | All styling. Colors are variables at the top (`:root`). |
| `site.js`, `map.js` | Small interactions and the research map. |
| `images/` | Photos. |
| `files/CV_Yang.pdf` | Downloadable CV. Must not contain a phone number. |
| `CNAME`, `.nojekyll` | Needed for GitHub Pages and the custom domain. Do not delete. |
| `docs/` | `STATUS.md` (progress and change log, read first), handoff notes, collaborator setup, archived old files. |

The header and footer are repeated in every page. If you change navigation or contact links, change it in all six pages.

## Content rules

- Public email: `Kristen.Yang@austin.utexas.edu` only. No phone number anywhere, including the CV PDF.
- Write "Registered Dietitian (RD), Taiwan". The U.S. RDN is not yet held.
- Do not add facts that are not in the CV. Ask Kristen first.

## Working together

1. `main` is the published version. Do not commit to it directly.
2. Make a branch: `git checkout -b short-description`.
3. Edit, preview, commit: `git add -A && git commit -m "Short message in English"`.
4. Push and open a Pull Request: `git push -u origin short-description`.
5. The other person reviews and merges. Never force push.

## Deploying

The site is not public yet. When ready: make the repo public, enable GitHub Pages from `main`, point DNS for kristenyang.com to GitHub. Never change MX records, because the email at kristenyang.com depends on them.
