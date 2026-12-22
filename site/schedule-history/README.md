# SEPTA scheduled service since 2015

One page of charts: weekday bus trips (with Saturday and Sunday), bus routes every 15 minutes or better, Metro and trolley trips, and Regional Rail trips, in each of SEPTA's schedules since July 2015. Then a table of one October weekday per year, and every schedule as a table.

## Files

| File | What it is |
|---|---|
| `index.html` | The page. No build step; charts are drawn in the browser from `data.js`. |
| `data.js` | The numbers. Built by [`pipelines/septa_schedule_history/site_data.py`](../../pipelines/septa_schedule_history/site_data.py) from [`septa-schedule-network-history.csv`](../../datasets/septa-region/septa-schedule-history/septa-schedule-network-history.csv). Not edited by hand. |

## How it stays current

When SEPTA publishes a new schedule, the daily [SEPTA GTFS update](../../.github/workflows/septa-gtfs-update.yml) workflow adds it to the schedule history and rebuilds `data.js` in the same pull request. After that is merged, the site is republished like any change under `site/`. The [derived data check](../../pipelines/checks/) fails a pull request whose `data.js` does not match the dataset.

## What the page shows, and does not

- Scheduled trips, not trips that ran. The page says so at the top.
- 2020 is shaded: SEPTA's schedule files that year do not match the service run. The dashed line marks the first schedule of the 2026 bus network redesign, after which route numbers changed.
- Only totals that come straight from the dataset. No rankings, no causes. For per-route numbers, method and caveats, see the [dataset README](../../datasets/septa-region/septa-schedule-history/README.md).
