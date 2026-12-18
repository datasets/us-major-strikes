"""Build data/*.csv from the BLS Work Stoppages files in archive/.

- major-strikes-annual.csv: BLS's annual table of work stoppages involving 1,000 or more workers, 1947 on.
  "(4)" (not available) and "(6)" (no longer updated) become blank; "(5)" (less than 0.005%) becomes 0.
- major-strikes.csv: one row per stoppage since 1993 from the monthly listing.

Needs openpyxl (pip install openpyxl):

    python3 scripts/build.py
"""
import csv, datetime, hashlib, html, pathlib, re
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
ANNUAL = ["year", "stoppages_beginning", "stoppages_in_effect", "workers_beginning_thousands",
          "workers_in_effect_thousands", "days_idle_thousands", "pct_working_time_idle"]
LISTING = ["Organizations involved", "States", "Areas", "Ownership", "Industry code[1]", "Union", "Union acronym",
           "Union Local", "Bargaining unit", "Work stoppage beginning date", "Work stoppage ending date",
           "Number of workers[2]", "Days idle, cumulative for this work stoppage[3]", "Note"]


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def annual():
    text = (ROOT / "archive" / "annual-listing.htm").read_text(encoding="utf-8", errors="replace")
    assert "Annual work stoppages involving 1,000 or more workers, 1947 - Present" in text
    out = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", text, re.S):
        cells = [clean(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)]
        if len(cells) != 7 or not re.fullmatch(r"\d{4}", cells[0]):
            continue
        row = {"year": int(cells[0])}
        for name, c in zip(ANNUAL[1:], cells[1:]):
            c = c.replace(",", "")
            row[name] = "" if c in ("(4)", "(6)") else ("0" if c == "(5)" else c)
            if row[name]:
                float(row[name])
        out.append(row)
    years = [r["year"] for r in out]
    assert years == list(range(1947, years[-1] + 1)), years
    return out


def listing():
    wb = openpyxl.load_workbook(ROOT / "archive" / "monthly-listing.xlsx", read_only=True, data_only=True)
    rows = list(wb.worksheets[0].iter_rows(values_only=True))
    assert [str(c).strip() if c else c for c in rows[1][:14]] == LISTING, rows[1]
    out = []
    for r in rows[2:]:
        if not isinstance(r[9], datetime.datetime):
            continue  # footnotes and blank rows
        ongoing = r[10] == "[4]"
        dash = lambda v: "" if v in (None, "-") else str(v).strip()
        out.append({
            "employer": dash(r[0]), "states": dash(r[1]), "areas": dash(r[2]),
            "ownership": dash(r[3]).capitalize() if r[3] else "", "naics_code": dash(r[4]),
            "union": dash(r[5]), "union_acronym": dash(r[6]), "union_local": dash(r[7]), "bargaining_unit": dash(r[8]),
            "start_date": r[9].date().isoformat(),
            "end_date": "" if ongoing or r[10] is None else r[10].date().isoformat(),
            "ongoing": "true" if ongoing else "false",
            "workers": int(r[11]), "days_idle": int(r[12]) if r[12] is not None else "", "note": dash(r[13]),
        })
    for o in out:  # a stable id: start date plus a short hash of who and where
        who = "|".join(o[k] for k in ("employer", "union", "union_local", "bargaining_unit", "states", "areas"))
        o["stoppage_id"] = o["start_date"] + "-" + hashlib.sha1(who.encode()).hexdigest()[:6]
    out = [{"stoppage_id": o.pop("stoppage_id"), **o} for o in out]
    assert len({o["stoppage_id"] for o in out}) == len(out), "stoppage_id not unique"
    out.sort(key=lambda o: (o["start_date"], o["employer"]))
    return out


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(name, len(rows))


def main():
    (ROOT / "data").mkdir(exist_ok=True)
    write("major-strikes-annual.csv", annual())
    write("major-strikes.csv", listing())


if __name__ == "__main__":
    main()
