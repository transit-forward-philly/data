"""Write site/schedule-history/data.js, the numbers behind the schedule history page, from the dataset.

Usage: python site_data.py [NETWORK_CSV] [OUTPUT_JS]
Defaults: datasets/septa-region/septa-schedule-history/septa-schedule-network-history.csv and
          site/schedule-history/data.js.
Standard library only. Run after build.py; .github/workflows/septa-gtfs-update.yml does, and
pipelines/checks/check_derived.sh checks that the committed file matches the dataset.

The output is the network file's columns the page uses, as column arrays (blank values become null),
plus `as_of`, the start date of the newest version. Nothing is computed here that the page could not
show from the CSV itself, so the page and the dataset cannot disagree.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NETWORK = ROOT / "datasets/septa-region/septa-schedule-history/septa-schedule-network-history.csv"
OUT = ROOT / "site/schedule-history/data.js"
TEXT = ["tag", "schedule_start", "next_schedule_start", "measured_rule", "wed_date", "sat_date", "sun_date"]
NUMBERS = ["days_in_force", "bus_routes_wed", "school_routes_wed", "bus_trips_wed", "bus_trips_sat",
           "bus_trips_sun", "bus_routes_15min_wed", "bus_routes_15min_all_days", "bus_routes_frequent_red",
           "metro_trolley_trips_wed", "regional_rail_trips_wed"]


def main(network=NETWORK, out=OUT):
    with open(network, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    data = {"as_of": rows[-1]["schedule_start"], "versions": len(rows)}
    for c in TEXT:
        data[c] = [r[c] or None for r in rows]
    for c in NUMBERS:
        data[c] = [int(r[c]) if r[c] != "" else None for r in rows]
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    body = json.dumps(data, separators=(",", ":"))
    out.write_text(
        "// Built by pipelines/septa_schedule_history/site_data.py from\n"
        "// datasets/septa-region/septa-schedule-history/septa-schedule-network-history.csv. Do not edit by hand.\n"
        f"window.TFP_SCHEDULE_HISTORY = {body};\n",
        encoding="utf-8",
    )
    print(f"{len(rows)} versions, newest starting {data['as_of']} -> {out}", file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:3])
