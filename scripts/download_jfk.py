#!/usr/bin/env python3
"""Download declassified JFK-records PDFs listed in jfk-2025/index.csv from the US National Archives.

Examples:
  python3 scripts/download_jfk.py --agency CIA --limit 20
  python3 scripts/download_jfk.py --agency FBI --limit 5 --out downloads/fbi
  python3 scripts/download_jfk.py --record 104-10130-10026

Every file comes from archives.gov (public domain US government records).
Already-downloaded files are skipped, and there is a short pause between files to be polite to the server.
"""
import argparse
import csv
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(HERE, "..", "jfk-2025", "index.csv")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--agency", help="CIA, FBI, 'Senate Church Committee (SSCIA)', 'House Select Committee on Assassinations (HSCA)' or Other")
    p.add_argument("--record", help="download one record number, e.g. 104-10130-10026")
    p.add_argument("--limit", type=int, default=10, help="max files to download (default 10)")
    p.add_argument("--out", default="downloads", help="output folder (default ./downloads)")
    a = p.parse_args()

    rows = list(csv.DictReader(open(INDEX, newline="")))
    if a.record:
        rows = [r for r in rows if r["record_number"] == a.record]
    elif a.agency:
        rows = [r for r in rows if r["agency"].lower() == a.agency.lower()]
    rows = rows[: a.limit]
    if not rows:
        sys.exit("No matching records in the index.")

    os.makedirs(a.out, exist_ok=True)
    for i, r in enumerate(rows, 1):
        dest = os.path.join(a.out, r["record_number"] + ".pdf")
        if os.path.exists(dest):
            print(f"[{i}/{len(rows)}] skip {dest} (already there)")
            continue
        req = urllib.request.Request(r["pdf_url"], headers={"User-Agent": "declassified-intel-archive/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=120) as resp, open(dest + ".part", "wb") as f:
                f.write(resp.read())
            os.replace(dest + ".part", dest)
            print(f"[{i}/{len(rows)}] {r['agency']:<4} {r['record_number']} -> {dest}")
        except Exception as e:
            print(f"[{i}/{len(rows)}] failed {r['record_number']}: {e}")
        time.sleep(1)


if __name__ == "__main__":
    main()
