# site/

Interactive tools, published with GitHub Pages at <https://transit-forward-philly.github.io/data/>.

Everything in this folder is served as-is. A workflow (`.github/workflows/pages.yml`) republishes it whenever a change under `site/` lands on `main`.

## What's here

| Folder | What it is |
|---|---|
| [`student-pass-calculator/`](student-pass-calculator/) | Models costs of different SEPTA student pass designs. Data behind it: [`datasets/philadelphia/student-pass-expansion/`](../datasets/philadelphia/student-pass-expansion/) |
| [`key-advantage-calculator/`](key-advantage-calculator/) | Models the cost of covering a small employer's workers on SEPTA Key Advantage and who pays. Data behind it: [`datasets/philadelphia/septa-key-advantage-summary/`](../datasets/philadelphia/septa-key-advantage-summary/) |
| [`schedule-history/`](schedule-history/) | Charts of SEPTA's scheduled weekday service in every schedule since July 2015, and an October-by-October table. Data behind it: [`datasets/septa-region/septa-schedule-history/`](../datasets/septa-region/septa-schedule-history/); see [`schedule-history/README.md`](schedule-history/README.md) |
| [`district-pages/`](district-pages/) | A page per PA House, PA Senate and Philadelphia Council district with what SEPTA's Accelerate plan would bring, what is on hold, and a one-page PDF. Data behind it: see [`district-pages/README.md`](district-pages/README.md) |

## Adding a tool

1. Make a folder here with an `index.html` in it. A single self-contained file is fine.
2. Use relative links only (`../something`, not `/something`). The site lives under `/data/`, so a link starting with `/` will break.
3. Add the tool to `index.html` in this folder so it shows up on the landing page.
4. Only publish what is already public. Nothing in this repo or on this site is private.

## Previewing a change

When a change under `site/` merges to `main`, a workflow (`.github/workflows/staging.yml`) copies it to the staging site at <https://transit-forward-philly.github.io/data-staging/>. Committee members can check it there before it goes live. Staging pages carry a "Staging preview" banner and are marked noindex, but they are not password protected, so only put public material in this repo.

Going live is a separate step: the production deploy (`pages.yml`) waits for a reviewer to approve it.

## One-time setup

An organization owner has to turn this on once: **Settings → Pages → Build and deployment → Source: GitHub Actions**.

Staging needs its own one-time setup, described at the top of `.github/workflows/staging.yml`: a `data-staging` repo with Pages turned on, and a token saved as the `STAGING_DEPLOY_TOKEN` secret.
