"""Regenerate the 690 values in the two supplementary figure-data spreadsheets with NumPy alone.

The recipe is one seeded NumPy (legacy RandomState) program per file, drawing in column order:

    np.random.seed(42)                      # S1 Fig  (Figure2-Data, 60 rows per group)
    Component1 = normal(-22, 3, 60), normal(0, 3.5, 60), normal(22, 3.5, 60)    # 1-, 10-, 20-year
    Component2 = normal(0, 3, 60),   normal(0, 5, 60),   normal(0, 6, 60)

    np.random.seed(123)                     # S2 Fig  (Figure3-Data, 55 rows per group)
    Component1_OAV = normal(-3.5, 0.7, 55), normal(0, 0.8, 55), normal(3.2, 0.9, 55)
    Component2_OAV = normal(0.1, 0.6, 55),  normal(0, 0.9, 55), normal(0, 1.1, 55)

A published cell counts as reproduced when it equals the generated value as stored in the file:
  * text cells hold the full double repr, so they must equal the generated float exactly;
  * number cells hold 15 significant digits (spreadsheet precision), cut off rather than rounded
    (for example generated -22.414792903513554 is stored as -22.4147929035135), so they must equal
    the generated float truncated to 15 significant digits.
Writes compare.csv (published, generated = exact repr of the float, diff = published - generated)
and exits non-zero unless every cell is reproduced.
"""
import csv
import sys
from decimal import ROUND_DOWN, Context, Decimal
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# (csv file, seed, rows per group, columns, [(mean, sd) per group] for each column)
FILES = [
    ("S1 Fig (pone.0344656.s001.xlsx)", "s1_fig2_data.csv", 42, 60,
     {"Component1": [(-22, 3), (0, 3.5), (22, 3.5)],
      "Component2": [(0, 3), (0, 5), (0, 6)]}),
    ("S2 Fig (pone.0344656.s002.xlsx)", "s2_fig3_data.csv", 123, 55,
     {"Component1_OAV": [(-3.5, 0.7), (0, 0.8), (3.2, 0.9)],
      "Component2_OAV": [(0.1, 0.6), (0, 0.9), (0, 1.1)]}),
]
GROUPS = ["1-year", "10-year", "20-year"]


def trunc15(x):
    """repr(x) cut off (toward zero) after 15 significant digits, as the spreadsheet stored it."""
    return float(Context(prec=15, rounding=ROUND_DOWN).create_decimal(Decimal(repr(x))))


def generate(seed, n, spec):
    """One program, one seed, drawn column by column and group by group."""
    np.random.seed(seed)
    out = {}
    for col, params in spec.items():
        out[col] = np.concatenate([np.random.normal(mu, sd, n) for mu, sd in params])
    return out


def main():
    out_rows = []
    total = ok = 0
    for label, fname, seed, n, spec in FILES:
        with open(HERE / fname, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        gen = generate(seed, n, spec)
        assert len(rows) == 3 * n, (fname, len(rows))
        f_ok = f_tot = 0
        for col in spec:
            for i, r in enumerate(rows):
                assert r["Group"] == GROUPS[i // n], (fname, i, r["Group"])
                pub = float(r[col])
                g = float(gen[col][i])
                kind = r[col + "_cell_type"]
                expected = g if kind == "text" else trunc15(g)
                reproduced = pub == expected
                d = pub - g
                out_rows.append([label.split(" (")[0], r["sheet_row"], r["Group"], col, kind,
                                 r[col], repr(g), "0" if d == 0 else f"{d:.2e}"])
                f_tot += 1
                f_ok += reproduced
        print(f"{label}: {f_ok} of {f_tot} values reproduced (seed {seed}, {n} rows per group)")
        total += f_tot
        ok += f_ok
    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["file", "sheet_row", "Group", "column", "cell_type", "published", "generated", "diff"])
        w.writerows(out_rows)
    print(f"{ok} of {total} values reproduced")
    return 0 if ok == total else 1


if __name__ == "__main__":
    sys.exit(main())
