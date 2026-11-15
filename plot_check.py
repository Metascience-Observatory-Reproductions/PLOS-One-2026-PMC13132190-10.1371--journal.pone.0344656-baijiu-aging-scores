"""Optional: scatter-plot the two spreadsheets the way Figs 2 and 3 are described, for a visual
comparison with the published figures (needs matplotlib, which requirements.txt does not install).

    python plot_check.py        # writes sources/replot_fig2_fig3.png (gitignored)

The published figures are in sources/pmc_oa/pone.0344656.g002.jpg and g003.jpg if you downloaded them
(https://pmc-oa-opendata.s3.amazonaws.com/PMC13132190.1/pone.0344656.g002.jpg and .g003.jpg).
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
fig, axs = plt.subplots(1, 2, figsize=(16, 5))
for ax, (fname, c1, c2, title) in zip(axs, [("s1_fig2_data.csv", "Component1", "Component2", "S1 Fig (Fig 2 data)"),
                                            ("s2_fig3_data.csv", "Component1_OAV", "Component2_OAV", "S2 Fig (Fig 3 data)")]):
    rows = list(csv.DictReader(open(HERE / fname, newline="", encoding="utf-8")))
    for grp, colour in zip(["1-year", "10-year", "20-year"], "rbg"):
        pts = [(float(r[c1]), float(r[c2])) for r in rows if r["Group"] == grp]
        ax.scatter(*zip(*pts), c=colour, s=12, label=grp)
    ax.set_xlabel(c1); ax.set_ylabel(c2); ax.set_title(title); ax.legend()
(HERE / "sources").mkdir(exist_ok=True)
fig.savefig(HERE / "sources" / "replot_fig2_fig3.png", dpi=70)
print("wrote sources/replot_fig2_fig3.png")
