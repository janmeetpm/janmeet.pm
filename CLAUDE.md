# janmeet.pm: personal portfolio site

Single-file static site. Personal project, not work-related. Do not add a build step,
a framework, or a package.json. `index.html` is the entire site by design.

## Owner

Janmeet Singh Makkar. Founding PM at a stealth startup since November 2026, building a proactive AI agent for
personal finance that can use a computer. He positions himself as an AI PM for agents broadly
(the harness, evals, cost, testing), not only voice and chat. Before that, founding PM, AI at Nugget (nugget.com, Dec 2025 to Oct 2026),
an enterprise voice-first AI agent platform inside Eternal Ltd. (Zomato / Blinkit). Blinkit,
Zomato and Nugget were internal moves inside Eternal: the page tells them as one tenure. Lives
in Bengaluru. Target audience: hiring managers and founders at AI-native companies.

Copy rules: refer to the current company only as "stealth"; his title is founding PM (never
"founder"); don't name Zomato's internal products or features. No em dashes in prose, no
"not X but Y" lines, no one-line aphorism closers.

Contact on site: hello@janmeet.pm (Cloudflare Email Routing → personal Gmail).

## Stack

- One file: `index.html`. Vanilla HTML/CSS/JS and inline SVG, no dependencies, no bundler.
- Fonts from Google Fonts: EB Garamond (titles, long reads) and Albert Sans (navigation,
  introduction, measurements), with local fallbacks.
- Domain: janmeet.pm, DNS on Cloudflare. `www` 301-redirects to apex.

## Design: Editions (since 2026-12-25)

`DESIGN.md` is the contract; read it before any visual change. Summary: six clothbound
volumes (navy, wine, pine bookcloth, pale gold lettering, original line engravings) beside a
short introduction, on a warm near-black ground (dark only since 2026-12-25). Premium and restrained (owner call, 2026-12-25: "premium, not
cartoonish"). Opening a volume is the one theatrical motion on the page; everything else stays
quiet. No mascots, bubbly type, candy colours or toy bevels.

## Structure

One page. The first screen is the introduction plus the shelf. Each volume opens a chapter
(`#systems`, `#voice`, `#listening`, `#people`, `#breakfast`, `#reading`); the Contents menu
also reaches experience, stack, offline and contact. Chapters are hash routes with real
history; `?tab=` links from the old site still resolve (`artifacts` goes to notes). Without
JavaScript every chapter is visible and the spines are plain links.

The turn-budget meter lives in Volume II. Its numbers are **illustrative, not benchmarks**,
and the caption says so. Do not relabel them as measured results.

LinkedIn field notes sit in the reading volume, unlinked until each post is live; link them
as they publish.

The previous terminal design is in git history (last commit before Editions on
`content/dec-2026-refresh`). `/legacy/index.html` is an older frozen snapshot; don't maintain
it.

## Outstanding work

- `resume.pdf` still describes the Nugget role.
- `favicon.ico` (16/32/48) and `apple-touch-icon.png` (180) are the masthead Bitmoji, cropped to the head for the tab: `python3 tools/make-favicon.py`.
- Not yet measured on a physical mid-range Android phone.

`og.png` is a 1200x630 screenshot of the first screen, with Volume III staged in its hover pose: `sh tools/make-og.sh`. Bump the `?v=` on `og:image` when it changes, so unfurl caches refetch it.

## Deployment

Cloudflare Workers static assets (not Pages), Worker `janmeet-pm`, connected to the GitHub repo
`janmeetpm/janmeet.pm`. Pushes to `main` run `npx wrangler deploy`; other branches run
`npx wrangler versions upload` as previews. Both read `wrangler.jsonc`, which serves the repo
root as static assets. `_headers` sets baseline security headers (Workers assets config, not a
build step).

**The repo is public and the repo root is the assets directory**, so anything not listed in
`.assetsignore` is served at janmeet.pm. Repo docs (`CLAUDE.md`, `DESIGN.md`, `CHANGELOG.md`),
`tools/`, `experiments/` and the wrangler files are ignored there; a new non-site file must be
added to it. Nothing private belongs in any file in this repo.

Files served: `index.html`, `og.png`, `avatar.webp`, `avatar-wave.webp`, `favicon.ico`, `apple-touch-icon.png`, `resume.pdf`, `legacy/index.html`,
`bg-grey.jpg` (only the terminal design used it; see Structure).

## Git identity

This repo uses the personal GitHub account (`janmeetpm`), separate from the work account.
The remote is HTTPS; a repo-local credential helper hands git `janmeetpm`'s token from `gh`,
so pushes go out as the personal account whichever `gh` account is active.

Before any commit, verify the author is not a work address:

```
git log -1 --format='%an <%ae>'
```

## Conventions

- Verb precision in all copy: "Built" is reserved for work done hands-on; "Led",
  "Designed", "Owned", "Shipped" are distinct and deliberate. Do not upgrade a verb.
- **Reading level is layered** (owner call, 2026-08-20). The first screen and the
  `<title>`/`meta`/`og` strings are written for a reader with no deep AI background: a
  recruiter or a non-AI founder. Inside the volumes the technical vocabulary is correct and
  expected. The first screen sells, the volumes prove.
- Never invent a metric, race time, grade, or date. Placeholder over plausible guess.
- **Availability is framed as curiosity, not as a job hunt** (owner call, 2026-08-18).
  No "open to work", "available for hire", or "seeking opportunities" anywhere. Keep the door
  open, keep the tone level.
  **Refined 2026-08-19:** the point of the site is still to produce an email, so the contact
  section must carry a *promise* — what the reader gets for writing — not a list of what the
  owner enjoys receiving. Full-time ownership is named there as a possible outcome, but
  conditional and reader-initiated ("if what you're building needs…"). Do not revert that to
  the older "one of three things worth an email" phrasing as though it were drift, and do not
  push it the other way into an ask.
- Keep it one file. If a change seems to need a build step, say so and stop.
- **Log every change in `CHANGELOG.md`.** Reverse-chronological, `YYYY-MM-DD HH:MM IST`.
  Record the *reason*, not just what moved — the commit log already has the diff. Add the
  entry under **Unreleased** while the work is in the working tree; move it under a dated
  heading when it lands on `main`. It is a repo doc, not a deploy asset.
