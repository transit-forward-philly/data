# Source tracker

What data we have and what we still want, grouped by topic. The [`datasets/`](../datasets/) folders are grouped by geography; this page is the view by topic, so you can see at a glance what exists and where the gaps are.

Use it to find something to work on, to see whether a source is already in the repo, or to point us at a source we're missing.

Our two tracks of work line up with these topics. **Capital project tracking** is [Capital projects](#capital-projects), with [Funding](#funding) and [Politicians and districts](#politicians-and-districts) for the money and the officials. **Rider experience and service quality** is [Rider experience](#rider-experience), with [Accessibility](#accessibility) and [Ridership and access](#ridership-and-access) for context. See [the README](../README.md#what-were-working-toward) for the reasoning.

## How to use it

- **Pick a gap.** Say so in an [issue](../../../issues) so we don't duplicate work. If you aren't sure where to start, ask there.
- **Know a source?** A link is the most useful thing you can give us. Open a [data request](../../../issues/new?template=data-request.md) or comment on an existing issue.
- **Adding a row.** Add it to the right topic below in a pull request, or ask in an issue and a maintainer will. Keep it to one line a source.
- **What goes in a dataset** is covered in [CONTRIBUTING.md](../CONTRIBUTING.md). What never goes in this repo is covered in [SECURITY.md](../SECURITY.md).

**Status words:** *In repo* means the data is here, with a link. *Wanted* means we know it exists or should, and nobody has added it. *Needs a source* means we don't know where it lives. A line marked *in progress* has an open issue.

Topics: [Funding](#funding) · [Capital projects](#capital-projects) · [Accessibility](#accessibility) · [Rider experience](#rider-experience) · [Ridership and access](#ridership-and-access) · [Politicians and districts](#politicians-and-districts)

## Funding

| Source or data | What it gives us | Status |
|---|---|---|
| [Student pass expansion](../datasets/philadelphia/student-pass-expansion/) and [calculator](../site/student-pass-calculator/) | Cost, enrollment and school-trip data behind the School District's expansion estimate | In repo |
| 2026-27 school enrollment | Updates the student pass figures, which use 2025-26 | Wanted, once posted |
| [Key Advantage summary](../datasets/philadelphia/septa-key-advantage-summary/) and [calculator](../site/key-advantage-calculator/) | Employer partners by size, sector and Council district (aggregates only, no partner named) | In repo |
| [Transportation priorities, 2027-28](../datasets/pennsylvania/transportation-priorities-2027-28/) and [transportation votes](../datasets/pennsylvania/transportation-votes/) | The state's transportation concepts and who voted how on transit funding | In repo |
| [Accelerate cost figures](../datasets/septa-region/septa-accelerate-station-service/) | Public dollar figures for plan components, each with its source. Not split by district | In repo |
| Federal totals for SEPTA from the National Transit Database | Operating expenses and fare revenue, as context for our cost figures | Wanted |
| Other fare programs | The calculators cover the student pass and Key Advantage only | Wanted |
| Reliability and trip cancellation data for a vehicle procurement case | Shows where service gaps trace back to vehicles, to argue for funding them. Needs cancellation data, which the delay data does not include | Needs a source |

## Capital projects

| Source or data | What it gives us | Status |
|---|---|---|
| [SEPTA capital and TIP tracker](../analyses/septa-capital-tip-tracker/) | FY27 capital budget, the regional TIP, and the unfunded list, linked to each other and to legislators | In repo |
| [FY27 unfunded projects](../datasets/septa-region/septa-fy27-unfunded-projects/) | 46 deferred or descoped projects. Six that name a station are placed in districts | In repo |
| [DVRPC FFY2027 TIP projects](../datasets/septa-region/dvrpc-pa-tip-ffy2027/) | Draft TIP projects placed in House and Senate districts | In repo |
| [DVRPC long-range plan SEPTA projects](../datasets/septa-region/dvrpc-lrp-septa-projects/) | SEPTA projects in the long-range plan with scope and cost | In repo |
| [Accelerate stations and plan projects](../datasets/septa-region/septa-accelerate-station-service/) | Proposed service by station and district, and the named plan projects | In repo |
| [District pages](../site/district-pages/) | A page per House, Senate and Council district | In repo; its data is a snapshot that nothing rebuilds yet |
| Locations for projects that name no station | Most unfunded projects are programs, fleets or corridors with no stated location | Needs a source |

## Accessibility

| Source or data | What it gives us | Status |
|---|---|---|
| [Station accessibility project costs](../datasets/septa-region/septa-station-accessibility-costs/) | Cost and scope of Regional Rail station accessibility projects | In repo |
| [Regional Rail stations](../datasets/septa-region/septa-regional-rail-stations/) | Which stations are accessible today, plus amenities | In repo |
| Bus stop accessibility survey data | Stop-level accessibility for buses. The repo has nothing for bus stops yet | Wanted |

## Rider experience

| Source or data | What it gives us | Status |
|---|---|---|
| [Bus delay](../datasets/septa-region/septa-bus-delay/) | Delay by route, stop, month and hour from SEPTA's real-time feed | In repo |
| [Bus route changes in the 2026 redesign](../datasets/septa-region/septa-bus-route-redesign-change/) | Trips before and after the redesign, by route | In repo |
| [Schedule history](../datasets/septa-region/septa-schedule-history/) and [bus routes](../datasets/septa-region/septa-bus-routes/) | Scheduled trips and frequency by route over time | In repo |
| Scheduled trips against observed trips | A measure of trips that don't show up. It needs a check that missing observations aren't just gaps in our tracking | Wanted |
| Delay and missed trips by district, at the stop level | Route-level summaries blur together because most routes cross many districts | Wanted |
| Bus stop shelters, benches and signage | The repo has amenities for Regional Rail stations only | Needs a source |
| SEPTA's route performance evaluation | The route measures SEPTA reports itself, so we can track the same ones | Wanted |
| SEPTA's quarterly crime reports | Safety is part of rider experience. Read next to ridership, not as raw counts | Wanted |
| Rider stories, with consent | Puts experience next to the numbers | Wanted |
| Transit Almanac, Philadelphia section | Speed-related data for the city's routes | Wanted |
| A trip planner that compares trips before and after the redesign | Compares current and future trips on distance, wait time and how likely a transfer is. This is a tool to build, not a dataset | Wanted |

## Ridership and access

| Source or data | What it gives us | Status |
|---|---|---|
| Boardings by stop, including the Market-Frankford and Broad Street lines | Lets us weight districts by riders as well as residents | Needs a source |
| Household travel survey results by area | Area-level travel patterns; note the survey year wherever it is used | Wanted |
| Jobs reachable by transit | A measure of benefit beyond who lives near a station | Wanted |
| How other groups tie routes to legislators | A method for routes that cross many districts | Wanted |
| Seasonal boardings before and after the bus network redesign | Compares ridership and service changes across the rollout. Open question: whether SEPTA's public boarding data is detailed enough to show effects of specific changes | Needs a source |

## Politicians and districts

| Source or data | What it gives us | Status |
|---|---|---|
| [PA legislators, 2025-26](../datasets/pennsylvania/legislators-2025-2026/) | House and Senate members | In repo |
| [2026 election results](../datasets/pennsylvania/election-2026-results/) | Winners of all 228 legislative races (unofficial) | In repo |
| [2027-28 leadership](../datasets/pennsylvania/legislature-leadership-2027-28/) | Leadership for the next session | In repo |
| [Philadelphia City Council members](../datasets/philadelphia/council-members/) | The ten district and seven at-large members | In repo |
| More roll calls on transit and housing bills | Votes are the clearest record of positions | Wanted |
