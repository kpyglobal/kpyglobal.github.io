# Status and change log

Shared progress record for Kristen, Larry and any assistant. Read this first to catch up. Update it in every Pull Request: tick items that are done, add new ones, and add one line to the log. Stable rules (content rules, hosting) live in `HANDOFF.md`, not here.

## To do

- [ ] Larry: review wording and tone on Home and Research pages
- [ ] Add field photos (Bengaluru, Lanyu, etc.) (waiting on Kristen)
- [ ] Research map: labels too small on phones
- [ ] CV page: short; decide whether the PDF should be the main item
- [ ] Remove `<meta name="robots" content="noindex, nofollow">` from all pages at go-live
- [ ] Go live: make repo public, enable Pages from `main`, add DNS in Squarespace (never touch MX). Needs Kristen's approval.
- [ ] Delete `docs/COLLABORATOR_SETUP.md` once all collaborators are set up

## Done

- [x] Move v3 site into the repo and make it `main` (2026-11-26)
- [x] Rename repo to `kpyglobal.github.io` (2026-11-26)
- [x] Add LinkedIn, GitHub, ORCID and Google Scholar links to all pages (2026-11-26)
- [x] Remove unused Chinese fonts and dead CSS (2026-11-26)
- [x] Add favicon and Open Graph image (2026-11-26)
- [x] Taiwan credential set to "Registered Dietitian (RD), Taiwan" per Kristen (2026-11-26)
- [x] Confirm CV PDF has no phone number (2026-11-26)
- [x] Invite Larry (GeoLarryLai) with Write access; accepted (2026-11-26)
- [x] README, handoff notes, collaborator setup guide (2026-11-26)
- [x] Confirmed with Kristen: site stays English, no Chinese name (2026-11-26)
- [x] Full review: mobile width, links, contrast, metadata (2026-11-26)

## Log (newest first)

Format: date, who, what.

- 2026-11-29, Claude: pulled Larry's redesign (PRs #1, #2); pre-publish audit found no phone number, secrets or EXIF in tree or history; fixed README credential wording; removed the kpy@ address from docs. Pages still carry `noindex`.
- 2026-11-26, Claude: added Google Scholar link to all pages.
- 2026-11-26, Claude: added `docs/STATUS.md`; collaborator setup guide; handoff rewrite; ORCID link.
- 2026-11-26, Claude: replaced Eleventy version with v3 static site on `main` (old version stays in git history before `ce3d411`).
