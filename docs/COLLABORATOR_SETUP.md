# Collaborator setup

One-time setup for anyone joining this repo (`kpyglobal/kpyglobal.github.io`). Paste the prompt at the bottom into Claude Code or another AI assistant, or follow the steps yourself. Replace `<your-github-username>` with your own account.

Once everyone has finished setup, this file can be deleted in a normal Pull Request. The day-to-day rules live in `README.md` and `docs/HANDOFF.md`, which stay.

## Steps

1. Ask the owner (Kristen) to invite your GitHub account with Write access, then accept the invitation at https://github.com/kpyglobal/kpyglobal.github.io/invitations while logged in as that account.
2. Install git and the GitHub CLI (`gh`). Log in: `gh auth login` (GitHub.com, HTTPS).
3. Clone: `gh repo clone kpyglobal/kpyglobal.github.io`
4. Read `docs/STATUS.md` first, then `README.md` and `docs/HANDOFF.md`.
5. Preview: `python3 -m http.server 8000`, then open http://localhost:8000.

## Every work session

1. `git fetch` and `gh pr list`. Check for new branches, PRs, or updates to `main`. Then `git pull`.
2. Branch: `git checkout -b short-description`.
3. Edit, preview, commit with a short English message.
4. `git push -u origin short-description`, then `gh pr create`. Describe what changed and why.
5. Update `docs/STATUS.md` in the same PR (tick items, add a log line).
6. Someone else reviews and merges. Never push straight to `main`. Never force push.

## Content rules

- Public email: `Kristen.Yang@austin.utexas.edu` only. No phone number anywhere, including `files/CV_Yang.pdf`.
- Taiwan credential: "Registered Dietitian (RD), Taiwan". The U.S. RDN is not yet held.
- Do not invent or guess experience, dates, names or awards. Ask Kristen.
- Never touch DNS or MX records (the mailbox kpy@kristenyang.com depends on them).
- The repo is private and the site is not live. Do not enable GitHub Pages or change visibility without Kristen's approval.

## Prompt for an AI assistant

```text
I am a collaborator on the private GitHub repo kpyglobal/kpyglobal.github.io (Kristen Yang's academic website; plain HTML/CSS/JS). My GitHub username is <your-github-username>.
Help me set it up: check git and gh are installed, log me in with `gh auth login`, clone the repo, read README.md, docs/HANDOFF.md and docs/COLLABORATOR_SETUP.md and summarize them, then start the preview with `python3 -m http.server 8000`.
Follow the work rules in docs/COLLABORATOR_SETUP.md: fetch and check open PRs before each session, always work on a branch and open a Pull Request, never push to main, never force push, and follow the content rules. Explain each step simply and confirm before anything that changes files or pushes.
```
