"""Consistency checks on the transcribed values; none of them needs the generator.

    python checks.py
"""
import csv
import math
import statistics as st
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
GROUPS = ["1-year", "10-year", "20-year"]
FILES = [("S1 Fig", "s1_fig2_data.csv", 60, ["Component1", "Component2"]),
         ("S2 Fig", "s2_fig3_data.csv", 55, ["Component1_OAV", "Component2_OAV"])]
# nominal parameters read off the generating recipe in replay.py (mean, sd per group)
NOMINAL = {
    "Component1": [(-22, 3), (0, 3.5), (22, 3.5)], "Component2": [(0, 3), (0, 5), (0, 6)],
    "Component1_OAV": [(-3.5, 0.7), (0, 0.8), (3.2, 0.9)], "Component2_OAV": [(0.1, 0.6), (0, 0.9), (0, 1.1)],
}


def load(fname):
    with open(HERE / fname, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def corr(x, y):
    mx, my = st.fmean(x), st.fmean(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return sxy / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))


def sig_digits(text):
    digits = text.lstrip("-").replace(".", "").lstrip("0")
    return len(digits)


def main():
    data = {f: load(f) for _, f, _, _ in FILES}

    print("1. How each cell is stored (sign vs cell type)")
    for label, fname, n, cols in FILES:
        for col in cols:
            cnt = {}
            for r in data[fname]:
                key = ("negative" if r[col].startswith("-") else "positive", r[col + "_cell_type"])
                cnt[key] = cnt.get(key, 0) + 1
            print(f"   {label} {col}: " + ", ".join(f"{k[0]} {k[1]}={v}" for k, v in sorted(cnt.items())))
    allc = [(r[c], r[c + "_cell_type"]) for _, f, _, cols in FILES for c in cols for r in data[f]]
    pos_text = sum(1 for v, t in allc if not v.startswith("-") and t == "text")
    neg_num = sum(1 for v, t in allc if v.startswith("-") and t == "number")
    print(f"   all positive cells are text: {pos_text} of {sum(1 for v, _ in allc if not v.startswith('-'))}; "
          f"all negative cells are numbers: {neg_num} of {sum(1 for v, _ in allc if v.startswith('-'))}")
    num_digits = [sig_digits(v) for v, t in allc if t == "number"]
    txt_digits = [sig_digits(v) for v, t in allc if t == "text"]
    print(f"   number cells: significant digits min {min(num_digits)}, max {max(num_digits)}; "
          f"text cells: min {min(txt_digits)}, max {max(txt_digits)}")

    print("2. Group summaries (sample mean and sd per group and column) against the recipe's mean and sd")
    for label, fname, n, cols in FILES:
        for col in cols:
            for gi, g in enumerate(GROUPS):
                v = [float(r[col]) for r in data[fname] if r["Group"] == g]
                mu, sd = NOMINAL[col][gi]
                print(f"   {label} {col:15s} {g:8s} n={len(v)} mean {st.fmean(v):8.3f} (recipe {mu:5}) "
                      f"sd {st.stdev(v):6.3f} (recipe {sd:4}) min {min(v):8.3f} max {max(v):8.3f}")

    print("3. Correlation between the two components within each group")
    for label, fname, n, cols in FILES:
        rs = []
        for g in GROUPS:
            x = [float(r[cols[0]]) for r in data[fname] if r["Group"] == g]
            y = [float(r[cols[1]]) for r in data[fname] if r["Group"] == g]
            rs.append(corr(x, y))
        print(f"   {label}: r = " + ", ".join(f"{g} {r:+.3f}" for g, r in zip(GROUPS, rs))
              + f"  (two standard errors of r for independent draws at n={n}: {2 / math.sqrt(n):.2f})")

    print("4. Component 2 spread by group against the Results text")
    print('   text (3.3): 1-year "a smaller range along Component 2", 10-year "an expanded range", '
          '20-year "an even greater range"')
    for label, fname, n, cols in FILES:
        parts = []
        for g in GROUPS:
            y = [float(r[cols[1]]) for r in data[fname] if r["Group"] == g]
            parts.append(f"{g} sd {st.stdev(y):.2f} range {max(y) - min(y):.2f}")
        print(f"   {label} {cols[1]}: " + "; ".join(parts))
    print("   recipe sds for S1 Component2 are 3, 5, 6 (increasing); the sample sds above are what the file holds")

    print("5. Group sizes")
    for label, fname, n, cols in FILES:
        sizes = {g: sum(1 for r in data[fname] if r["Group"] == g) for g in GROUPS}
        print(f"   {label}: {sizes}")
    s5 = HERE / "sources" / "pmc_oa" / "pone.0344656.s005.xlsx"
    if s5.exists():
        sys.path.insert(0, str(HERE))
        from extract_xlsx import read_sheet
        cells = read_sheet(s5)
        header = [v for (r, c), (t, v) in sorted(cells.items(), key=lambda kv: (kv[0][0], len(kv[0][1]), kv[0][1])) if r == 1]
        samples = [h for h in header if h.endswith(("year", "years"))]
        print(f"   pone.0344656.s005.xlsx header lists {len(samples)} sample columns: {samples[0]} ... {samples[-1]}")
    else:
        print("   (sources/pmc_oa/pone.0344656.s005.xlsx not present; its sample-column count is not re-checked)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
