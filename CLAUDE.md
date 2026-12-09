# Working in this repo

Open data, analysis and tools about public transit in the Philadelphia region, published under CC BY 4.0 (data) and MIT (code). Everything here is public. Start with [README.md](README.md), [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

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
