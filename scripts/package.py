"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
pkg = {
    "name": "us-major-strikes",
    "title": "US Major Strikes since 1947",
    "description": "Major US strikes and lockouts fell from 470 in 1952 to 5 in 2009; in 2023-2025 there were about 30 a year, the most since 2000. Every year since 1947 of work stoppages involving 1,000 or more workers, with workers involved and days idle, plus each stoppage since 1993 (employer, union, dates, workers), from the US Bureau of Labor Statistics. Updated annually.",
    "status": "monitored",
    "version": "2026.12.0",
    "keywords": [
        "US strikes by year", "major work stoppages", "strikes since 1947", "BLS work stoppages",
        "union strikes data", "number of strikes United States", "workers on strike by year", "lockouts",
        "UAW strike 2023", "SAG-AFTRA strike", "days idle strikes", "labor unrest data",
    ],
    "licenses": [{
        "name": "US-PD",
        "title": "Public domain in the United States: a work of the US federal government (Bureau of Labor Statistics), not subject to copyright under 17 U.S.C. 105; BLS asks for credit",
        "path": "https://www.bls.gov/opub/copyright-information.htm",
    }],
    "sources": [
        {"title": "US Bureau of Labor Statistics, Work Stoppages: annual work stoppages involving 1,000 or more workers, 1947-present",
         "path": "https://www.bls.gov/web/wkstp/annual-listing.htm"},
        {"title": "US Bureau of Labor Statistics, Work Stoppages: monthly listing of stoppages since 1993 (XLSX)",
         "path": "https://www.bls.gov/web/wkstp/monthly-listing.xlsx"},
        {"title": "BLS Work Stoppages program", "path": "https://www.bls.gov/wsp/"},
    ],
    "upkeep": {
        "mode": "living", "refresh": "monthly", "workflow": ".github/workflows/update.yml", "maxLagDays": 400,
        "gate": {"resources": {
            "major-strikes-annual": {"key": "year", "dateField": "year", "maxKeyLoss": 0, "minRows": 79},
            "major-strikes": {"minRows": 700, "key": "stoppage_id"},
        }},
    },
    "resources": [
        {"path": "data/major-strikes-annual.csv", "name": "major-strikes-annual",
         "title": "Work stoppages involving 1,000 or more workers per year, 1947 on", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("year", "integer", "Calendar year."),
             F("stoppages_beginning", "integer", "Major work stoppages (strikes and lockouts of 1,000 or more workers lasting at least one full shift) that began in the year."),
             F("stoppages_in_effect", "integer", "Major work stoppages in effect at any time in the year, including those that began earlier (from 1981)."),
             F("workers_beginning_thousands", "number", "Workers involved in stoppages that began in the year, thousands (a worker in two stoppages counts twice)."),
             F("workers_in_effect_thousands", "number", "Workers involved in stoppages in effect in the year, thousands (from 1981)."),
             F("days_idle_thousands", "number", "Days of idleness in the year from all stoppages in effect, thousands of workdays."),
             F("pct_working_time_idle", "number", "Days idle as a percent of estimated total working time (to 2023; BLS stopped updating it in 2024). 0 means under 0.005%."),
         ], "primaryKey": ["year"]}},
        {"path": "data/major-strikes.csv", "name": "major-strikes",
         "title": "Each work stoppage involving 1,000 or more workers since 1993", "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("stoppage_id", "string", "Identifier made here: start date plus a short hash of employer, union, local, bargaining unit, states and areas."),
             F("employer", "string", "Organizations involved (the employer or employers' association)."),
             F("states", "string", "State or states, as BLS gives them (for example 'CA, NY', 'Interstate' or 'Nationwide')."),
             F("areas", "string", "City or area, as BLS gives it."),
             F("ownership", "string", "Private industry, State government, Local government, or State and local government."),
             F("naics_code", "string", "Industry code (NAICS 2017), as BLS gives it; often only to sector level padded with zeros (for example 620000)."),
             F("union", "string", "Union."),
             F("union_acronym", "string", "Union acronym."),
             F("union_local", "string", "Union local, where given."),
             F("bargaining_unit", "string", "Bargaining unit, where given."),
             F("start_date", "date", "Date the stoppage began."),
             F("end_date", "date", "Date it ended; blank if ongoing."),
             F("ongoing", "boolean", "True if BLS listed the stoppage as ongoing when the listing was last updated."),
             F("workers", "integer", "Workers involved (BLS rounds to the nearest hundred)."),
             F("days_idle", "integer", "Cumulative days idle for this stoppage (workers x weekdays, excluding federal holidays)."),
             F("note", "string", "BLS note, where given."),
         ], "primaryKey": ["stoppage_id"]}},
    ],
    "views": [
        {
            "name": "major-strikes-per-year",
            "title": "Major US strikes fell from 470 a year in 1952 to 5 in 2009; in 2023-2025 there were about 30 a year",
            "description": "Work stoppages involving 1,000 or more workers that began each year, 1947 to 2025. In the 1950s there were about 350 a year; in the 2010s about 15. 2023 had 33, the most since 2000.",
            "resourceName": "major-strikes-annual",
            "specType": "plot",
            "spec": {
                "height": 360, "marginLeft": 50,
                "x": {"tickFormat": "d", "label": None},
                "y": {"grid": True, "label": "Major strikes and lockouts beginning in the year"},
                "marks": [{"type": "areaY", "x": "year", "y": "stoppages_beginning", "fill": "#111827"}],
            },
        },
    ],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
