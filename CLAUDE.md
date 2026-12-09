# Working in this repo

Open data, analysis and tools about public transit in the Philadelphia region, published under CC BY 4.0 (data) and MIT (code). Everything here is public. Start with [README.md](README.md), [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## What we're trying to do

This repo is the public hub for Transit Forward Philly's data committee. Its data and tools exist to support TFP's advocacy campaigns, not to collect data for its own sake. Before building something, ask what campaign or decision it would help, and prefer work that serves one of the tracks below.

Committee priorities are still being settled. Treat this section as current direction, not a final plan, and check open [issues](../../issues) before starting something large. If your task doesn't fit a track, say so and ask a maintainer.

### Two tracks for our own work

1. **Capital project tracking.** Follow SEPTA's capital projects from plan to funding: what the Accelerate plan proposes, what is on the TIP, what is funded or unfunded, and which district and officials each project falls under. Roadmaps that show progress toward getting projects onto the TIP, with a named political owner for each, are the goal. Builds on `analyses/septa-capital-tip-tracker/`, the Accelerate and DVRPC datasets, and the district pages.
2. **Rider experience and service quality.** Measure what riders actually get: bus reliability and arrival times, delay and late-trip patterns by route, stop and hour, trips that don't run, service before and after the bus network redesign, and the amenities and safety conditions riders face. Builds on the bus delay, schedule history and redesign datasets. Results should reach districts, especially City Council districts.

### Campaign priorities the tracks serve

- **State transit funding.** Prioritization documents for legislative leaders and the administration that map bills, co-sponsors and costs to show where support already exists. Uses the legislators, roll call, bill and cost data.
- **SEPTA Accelerate project tracking.** Break the plan's projects into a roadmap (track 1).
- **City Council district profiles** for the 2027 races, with district-specific transit data such as bus service quality and reliability (track 2, with track 1 for projects).
- **Transit Access Fund.** Zero fare and SEPTA Key Advantage, including the student pass work.

### Open questions

- Whether SEPTA's public boarding data is detailed enough to measure the effect of specific street treatments or network changes.
- Which kinds of data (financial, usage, economic return) move state legislators most.

## Layout

- `datasets/`: cleaned datasets, one folder each, grouped by geography (`septa-region/`, `philadelphia/`, `pennsylvania/`). Each has a README based on [`docs/dataset-template.md`](docs/dataset-template.md).
- `pipelines/`: scripts that build or refresh datasets. A dataset's README links to its script.
- `analyses/`: research projects, one folder each, with methods and outputs.
- `site/`: interactive tools published with GitHub Pages. Use relative links only.
- `docs/`: templates and guides, including the [source tracker](docs/source-tracker.md), which lists what data we have and want by topic.

## Rules

- **Source everything.** Every dataset README says where the data came from, the date it was pulled, what was done to it, and what each column means. Known gaps and caveats go in the README.
- **Public only.** Never add secrets, personal information about private individuals, or anything internal or not approved for release. The Key Advantage data is aggregates only; the partner-level list is not republished.
- **No changes straight to `main`.** Changes go through a pull request that a person reviews. Commits Claude helps write end with a `Co-Authored-By: Claude` line.
- **Keep large raw files out.** Write down how to download them, or add a script to `pipelines/`.
- **Plain formats.** CSV for tables, GeoJSON for maps. Small human-reviewed record sets use [gitsheets](docs/gitsheets.md).

## Before you open a pull request

- If you changed an input to a derived dataset or a build script, rerun the build and commit its outputs. Run `bash pipelines/checks/check_derived.sh` (see [`pipelines/checks/README.md`](pipelines/checks/README.md)); CI runs the same check and fails when outputs are stale.
- Update the README of every dataset you touched, and the datasets index in [`datasets/README.md`](datasets/README.md) when you add or change one.
- If a figure is an allocation, estimate or model output, say so in the README and name the method. Don't present it as a measured or spent amount.
