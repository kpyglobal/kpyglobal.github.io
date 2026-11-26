# Handoff: kristenyang.com

Status as of 2026-11-26. This replaces the earlier handoff notes, which described an older bilingual version.

## What this is

Personal academic site for Kristen Pin-Chun Yang, Ph.D., CDM, CFPP. English only. Plain HTML/CSS/JS, no build step. Pages: Home, About, Research, Teaching, Publications and talks, CV. See `README.md` for preview and editing.

## Repo and hosting

- GitHub: `kpyglobal/kpyglobal.github.io` (private). Intended to be Kristen's main GitHub personal page and to serve kristenyang.com.
- Not live. Free GitHub accounts cannot use Pages on private repos. Going live later means: make repo public, enable Pages from `main`, add DNS at Squarespace.
- **Never touch MX records.** The mailbox kpy@kristenyang.com depends on them.
- Collaborators: Kristen (owner), GeoLarryLai (write, can review and merge PRs). `main` has no branch protection.
- Workflow: branch, PR, review, merge. No force pushes. Check the remote for new branches or PRs before starting work.

## Rules about content

- Public email: `Kristen.Yang@austin.utexas.edu` only. No phone number anywhere, including the CV PDF.
- Taiwan credential is written "Registered Dietitian (RD), Taiwan" (Kristen's decision). The U.S. RDN is not yet held (expected spring 2027); keep that distinction.
- Do not invent or inflate experience. The publication list follows the CV; asterisks mark corresponding authors.
- Talk dates are years only.
- The 2016 thesis award rank was never confirmed; it is not on the site.

## Current state

- Links in the sidebar: email, LinkedIn, GitHub, ORCID. Google Scholar to be added when Kristen provides it.
- Preview artifact (owner only) is a snapshot; republish after changes.
- Header and footer are copied into each page, so navigation changes must be made in all six files.

## Open items

- Larry to review wording on Home and Research pages.
- Field photos (Bengaluru, Lanyu, etc.) to come from Kristen.
- Google Scholar URL.
- Research map labels are small on phones.
- CV page is short; decide whether to make the PDF the main item.
- Eventual go-live (see above).
- Old Eleventy version is in git history before commit `ce3d411`.
