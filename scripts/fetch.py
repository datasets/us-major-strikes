"""Download the BLS Work Stoppages tables into archive/: the annual table (HTML) and the list of each
stoppage since 1993 (XLSX). BLS refuses requests without a User-Agent that gives a contact.

    python3 scripts/fetch.py
"""
import pathlib, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = {
    "annual-listing.htm": "https://www.bls.gov/web/wkstp/annual-listing.htm",
    "monthly-listing.xlsx": "https://www.bls.gov/web/wkstp/monthly-listing.xlsx",
}
UA = "datahub.io data bot (data@datahub.io)"


def main():
    for name, url in FILES.items():
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
        ok = b"Annual work stoppages involving 1,000 or more workers" in body if name.endswith(".htm") else body[:2] == b"PK"
        if not ok or len(body) < 50_000:
            raise SystemExit(f"{name}: unexpected response")
        (ROOT / "archive" / name).write_bytes(body)
        print("fetched", name)


if __name__ == "__main__":
    main()
