"""Transcribe the two supplementary spreadsheets into CSV with the Python standard library only.

    python extract_xlsx.py          # reads sources/pone.0344656.s001.xlsx and s002.xlsx

Writes s1_fig2_data.csv and s2_fig3_data.csv. Each cell is copied exactly as stored: the CSV holds
the raw text of the cell (a number's digits as written in the file, or the text of a text cell) and
a *_cell_type column saying which of the two the cell was ("number" or "text"). Column names are the
spreadsheet's own. The CSVs are committed, so replay.py does not need the spreadsheets.
"""
import csv
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
HERE = Path(__file__).resolve().parent


def read_sheet(path):
    """Return {(row, col_letter): (cell_type, raw_text)} for the first sheet of an .xlsx."""
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            shared = ["".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")) for si in root.findall("m:si", NS)]
        root = ET.fromstring(z.read("xl/worksheets/sheet1.xml"))
    cells = {}
    for c in root.iter(f"{{{NS['m']}}}c"):
        ref = c.get("r")
        col, row = re.match(r"([A-Z]+)(\d+)", ref).groups()
        v = c.find("m:v", NS)
        if v is None:
            continue
        if c.get("t") == "s":
            cells[(int(row), col)] = ("text", shared[int(v.text)])
        else:
            cells[(int(row), col)] = ("number", v.text)
    return cells


def to_csv(xlsx, out):
    cells = read_sheet(xlsx)
    n = max(r for r, _ in cells)
    head = [cells[(1, c)][1] for c in "ABC"]
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["sheet_row", head[0], head[1], head[1] + "_cell_type", head[2], head[2] + "_cell_type"])
        for r in range(2, n + 1):
            w.writerow([r, cells[(r, "A")][1], cells[(r, "B")][1], cells[(r, "B")][0],
                        cells[(r, "C")][1], cells[(r, "C")][0]])
    return n - 1


if __name__ == "__main__":
    src = HERE / "sources"
    for stem, out in (("pone.0344656.s001.xlsx", "s1_fig2_data.csv"), ("pone.0344656.s002.xlsx", "s2_fig3_data.csv")):
        if not (src / stem).exists():
            sys.exit(f"missing {src / stem}: download it from the PMC Open Access bucket "
                     f"(https://pmc-oa-opendata.s3.amazonaws.com/PMC13132190.1/{stem})")
        print(out, to_csv(src / stem, HERE / out), "rows")
