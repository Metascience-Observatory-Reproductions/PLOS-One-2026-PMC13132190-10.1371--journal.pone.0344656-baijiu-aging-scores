# Reproducing data in "Research on the aging characteristics of base liquor in Sichuan Province's strong Aroma Baijiu at different aging periods using mass spectrometry and 3D fluorescence spectroscopy methods" with a random number generator

**Summary**

- All 690 values in the two supplementary figure-data spreadsheets (S1 Fig, 360 values; S2 Fig, 330 values) are reproduced by short NumPy programs: `np.random.seed(42)` for S1 Fig and `np.random.seed(123)` for S2 Fig, each followed by six `np.random.normal(mean, sd, n)` calls.
- The spreadsheets are captioned as the data of the paper's Fig 2 ("Score plot of OPLS-DA") and Fig 3 ("Odor activity value (OAV) contributions"). The paper presents them as results of GC-MS measurements of liquor samples and does not say they were simulated.
- Each age group (1-, 10-, 20-year) gets its own mean and standard deviation (for example `normal(-22, 3, 60)`, `normal(0, 3.5, 60)`, `normal(22, 3.5, 60)`), and the six draws follow each other in the stream without gaps.
- The paper does not explain the sample counts (60 per group in S1 Fig, 55 in S2 Fig); by eye, the published Fig 2 is not a plot of these files (see Open checks).

## Paper

He Q, Han G, Yao H, Wang J, Geng D, Han Q, Wang X, Tang K. "Research on the aging characteristics of base liquor in Sichuan Province's strong Aroma Baijiu at different aging periods using mass spectrometry and 3D fluorescence spectroscopy methods". *PLOS One* 21(4): e0344656 (2026). DOI: [10.1371/journal.pone.0344656](https://doi.org/10.1371/journal.pone.0344656). Europe PMC: [PMC13132190](https://europepmc.org/article/PMC/PMC13132190).

## Dataset

Two supplementary spreadsheets from the PMC Open Access copy of the article (`pone.0344656.s001.xlsx`, `pone.0344656.s002.xlsx`), each with one sheet (`Sheet1`) holding a `Group` column and two component columns:

| file | caption (Supporting information) | columns | rows |
|---|---|---|---|
| S1 Fig | "Figure2-Data.Score plot of OPLS-DA for different aging periods (1 year, 10 years, 20 years) of Baijiu base liquors." | `Component1`, `Component2` | 180 (60 each for 1-year, 10-year, 20-year) |
| S2 Fig | "Figure3-Data.Odor activity value (OAV) contributions of key compounds for different aging periods (1 year, 10 years, 20 years) of Baijiu base liquors." | `Component1_OAV`, `Component2_OAV` | 165 (55 each) |

What the paper says about them (section 3.3, "OPLS-DA and OAV analysis of flavor components across aging periods"): "Fig 2 presents the score plot derived from the OPLS-DA model analysis, where samples from different aging periods show distinct separations in the principal component space." and "Fig 3 further validates the significant differences in chemical composition characteristics among samples from different aging periods". Section 2.4 says OPLS-DA "was performed using SIMCA software". Section 2.3: "Each Baijiu base liquor sample was independently measured three times during GC-MS analysis". Data availability: "All relevant data are within the manuscript and its Supporting Information files." The text does not say that any values were simulated, generated or illustrative. The only use of "simulate" is about laboratory blending ("to simulate the blending process of base liquors in actual Baijiu production", section 2.1).

The CSVs `s1_fig2_data.csv` and `s2_fig3_data.csv` transcribe the sheets cell by cell (`extract_xlsx.py`); each cell is kept exactly as stored, with a `_cell_type` column (`number` or `text`).

## Finding

```python
import numpy as np

np.random.seed(42)                                   # S1 Fig, 60 rows per group
Component1 = np.concatenate([np.random.normal(-22, 3, 60), np.random.normal(0, 3.5, 60), np.random.normal(22, 3.5, 60)])
Component2 = np.concatenate([np.random.normal(0, 3, 60),   np.random.normal(0, 5, 60),   np.random.normal(0, 6, 60)])

np.random.seed(123)                                  # S2 Fig, 55 rows per group
Component1_OAV = np.concatenate([np.random.normal(-3.5, 0.7, 55), np.random.normal(0, 0.8, 55), np.random.normal(3.2, 0.9, 55)])
Component2_OAV = np.concatenate([np.random.normal(0.1, 0.6, 55),  np.random.normal(0, 0.9, 55), np.random.normal(0, 1.1, 55)])
```

The three blocks of each column are the 1-year, 10-year and 20-year rows in sheet order.

- **Distributions.** Normal with round means and standard deviations per group: S1 Component1 means -22, 0, 22; S1 Component2 means 0 with sds 3, 5, 6; S2 Component1_OAV means -3.5, 0, 3.2; S2 Component2_OAV means 0.1, 0, 0.
- **Stream positions.** In each file the first column uses positions 0 to 3n-1 of the seeded stream (n = 60 or 55 per group) and the second column continues directly at 3n; the file ends at position 359 (S1) or 329 (S2). The two files use different seeds (42, 123).
- **Derived columns.** None: the two component columns are separate draws and nothing in the files is computed from them.
- **How cells are stored.** The generated floats are stored in two ways (`checks.py`, observation 1): every positive value is a text cell holding the full 17-digit repr, and every negative value is a number cell holding at most 15 significant digits, cut off rather than rounded (generated `-22.414792903513554` is stored as `-22.4147929035135`). `replay.py` applies exactly these rules.
- **Not disclosed.** The paper does not state that these values were simulated or generated.

Replay (NumPy only; takes about a second):

```
S1 Fig (pone.0344656.s001.xlsx): 360 of 360 values reproduced (seed 42, 60 rows per group)
S2 Fig (pone.0344656.s002.xlsx): 330 of 330 values reproduced (seed 123, 55 rows per group)
690 of 690 values reproduced
```

## Published vs generated values

First two and last row of each group; all 690 cells are in `compare.csv` (columns `published`, `generated` as the exact float repr, `diff` = published - generated). The `diff` is 0 for the text cells and about 1e-14 or smaller for the 15-digit number cells, because those store the generated value cut off after 15 digits.

S1 Fig (`Component1`, `Component2`):

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">Component1</th><th colspan="2">Component2</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>1-year</td><td>-20.5098575409663</td><td>-20.5098575409663</td><td>1.8770020432950187</td><td>1.8770020432950187</td></tr>
<tr><td>3</td><td>1-year</td><td>-22.4147929035135</td><td>-22.414792903513554</td><td>-2.57147266924884</td><td>-2.5714726692488474</td></tr>
<tr><td>61</td><td>1-year</td><td>-19.0733646186329</td><td>-19.073364618632922</td><td>2.5573000043886718</td><td>2.5573000043886718</td></tr>
<tr><td>62</td><td>10-year</td><td>-1.67710983245851</td><td>-1.6771098324585147</td><td>-3.9626036921635</td><td>-3.962603692163503</td></tr>
<tr><td>63</td><td>10-year</td><td>-0.64980641832336</td><td>-0.64980641832336</td><td>-0.573682207334495</td><td>-0.573682207334495</td></tr>
<tr><td>121</td><td>10-year</td><td>2.6317656144037094</td><td>2.6317656144037094</td><td>3.148144209618061</td><td>3.148144209618061</td></tr>
<tr><td>122</td><td>20-year</td><td>24.768611814650665</td><td>24.768611814650665</td><td>-4.97397006553243</td><td>-4.973970065532434</td></tr>
<tr><td>123</td><td>20-year</td><td>18.817143908218412</td><td>18.817143908218412</td><td>-3.36108624118181</td><td>-3.3610862411818174</td></tr>
<tr><td>181</td><td>20-year</td><td>31.520592083063665</td><td>31.520592083063665</td><td>-4.96338566131393</td><td>-4.9633856613139375</td></tr>
</table>

S2 Fig (`Component1_OAV`, `Component2_OAV`):

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">Component1_OAV</th><th colspan="2">Component2_OAV</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>1-year</td><td>-4.25994142231039</td><td>-4.259941422310392</td><td>-0.439053764365754</td><td>-0.43905376436575405</td></tr>
<tr><td>3</td><td>1-year</td><td>-2.80185818739149</td><td>-2.80185818739149</td><td>1.0141982658871165</td><td>1.0141982658871165</td></tr>
<tr><td>56</td><td>1-year</td><td>-3.47922173878766</td><td>-3.4792217387876687</td><td>0.10218709298426679</td><td>0.10218709298426679</td></tr>
<tr><td>57</td><td>10-year</td><td>0.855452775539479</td><td>0.855452775539479</td><td>-1.13010181709623</td><td>-1.1301018170962338</td></tr>
<tr><td>58</td><td>10-year</td><td>0.7125651130345366</td><td>0.7125651130345366</td><td>-0.496743188126466</td><td>-0.4967431881264663</td></tr>
<tr><td>111</td><td>10-year</td><td>-1.28432779521277</td><td>-1.2843277952127718</td><td>-1.18854232181068</td><td>-1.188542321810687</td></tr>
<tr><td>112</td><td>20-year</td><td>2.8150883616885762</td><td>2.8150883616885762</td><td>-0.736580459856734</td><td>-0.7365804598567343</td></tr>
<tr><td>113</td><td>20-year</td><td>4.318582594643363</td><td>4.318582594643363</td><td>1.391087815664808</td><td>1.391087815664808</td></tr>
<tr><td>166</td><td>20-year</td><td>3.7990880941210983</td><td>3.7990880941210983</td><td>0.49404917469568865</td><td>0.49404917469568865</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Storage by sign.** All 347 positive cells are text and all 343 negative cells are numbers, across both files. Text cells carry 14 to 17 significant digits, number cells 12 to 15.
2. **Group summaries against the recipe.** Group means in S1 Component1 are -22.46, -0.01, 22.32 (recipe -22, 0, 22); sds 2.73, 3.30, 3.49 (recipe 3, 3.5, 3.5). S1 Component2 sds are 3.11, 5.22, 4.57 (recipe 3, 5, 6). The full list is printed by the script.
3. **No relation between the two components.** Within-group correlations between the two columns are +0.13, -0.004, -0.28 (S1 Fig) and +0.02, -0.25, +0.03 (S2 Fig); two standard errors for independent draws are 0.26 and 0.27.
4. **Text versus data.** Section 3.3 describes Component 2 for the 1-year group as having "a smaller range", the 10-year group an "expanded range" and the 20-year group "an even greater range". In S1 Fig the Component2 ranges are 17.6, 26.9 and 21.2 (sds 3.11, 5.22, 4.57), so the 20-year group is not the widest in the file, although the recipe's sds increase 3, 5, 6.
5. **Group sizes.** 60 rows per group in S1 Fig and 55 in S2 Fig. The Results (section 3.3) present both figures as showing the same 1-, 10- and 20-year samples; the paper does not give the sample number behind either figure. `pone.0344656.s005.xlsx` lists 15 sample columns (three producers named Qionglai, Yibin and Mianzhu, each at 1, 5, 10, 15 and 20 years).

## Not explained

- **How the values entered the files.** A reproduced column shows equality with a generator's output, nothing more. The paper describes OPLS-DA scores from SIMCA, which are not produced by a normal random generator; why the files hold generator output is not explained.
- **Different group sizes** (60 and 55) for what Section 3.3 presents as the same sample groups.
- **The mixed storage** (positive values as text, negative as numbers) is unexplained; it might come from how the cells were pasted or exported, and it does not change the values.
- **Other supplementary files** (`s003.xlsx`, `s004.xlsx`, `s005.xlsx`, `s007.xlsx`, `s006.docx`) were not searched for this stream. They hold fluorescence scans, peak areas and concentrations; they were not among the files screened.

## Open checks

- Compare the published figures with the spreadsheets. `python plot_check.py` (needs matplotlib) draws the files; the published Fig 2 (`pone.0344656.g002.jpg` in the Open Access bucket) shows tilted confidence ellipses and, by eye, a lowest Group 3 point near Component 2 = -14 and a highest Group 1 point near 13; S1 Fig has within-group correlations near zero, a lowest 20-year Component 2 value of -8.69 and a highest 1-year value of 11.56. This was read by eye and not measured; it suggests the published plot was not drawn from exactly these values.
- Ask what the sample numbers (60 and 55 per group) refer to.

## Technical notes

- The legacy `RandomState` draws standard normals in pairs (polar method) and keeps the spare value of a pair for the next call, so the six `normal(...)` calls of a file continue one stream of standard normals even when `n` is odd (55). Each call returns `mean + sd * z`. The detector's name for both streams is `numpy_legacy:normal:even` (no extra draw before the first value).
- Equality: text cells equal the generated float exactly; number cells equal the repr of the generated float truncated to 15 significant digits.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, supplementary spreadsheets, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0344656.s001.xlsx [Sheet1], column 'Component1' | `np.random.seed(42)`, then `np.random.normal(-22, 3, 60)` | — | 0–59 | 60 of 60 |
| F1B2 | pone.0344656.s001.xlsx [Sheet1], column 'Component1' | `np.random.seed(42)`, then `np.random.normal(0, 3.5, 120)` | — | 60–119 | 60 of 60 |
| F1B3 | pone.0344656.s001.xlsx [Sheet1], column 'Component1' | `np.random.seed(42)`, then `np.random.normal(22, 3.5, 180)` | — | 120–179 | 60 of 60 |
| F1B4 | pone.0344656.s001.xlsx [Sheet1], column 'Component2' | `np.random.seed(42)`, then `np.random.normal(0, 3, 240)` | — | 180–239 | 60 of 60 |
| F1B5 | pone.0344656.s001.xlsx [Sheet1], column 'Component2' | `np.random.seed(42)`, then `np.random.normal(0, 5, 300)` | — | 240–299 | 60 of 60 |
| F1B6 | pone.0344656.s001.xlsx [Sheet1], column 'Component2' | `np.random.seed(42)`, then `np.random.normal(0, 6, 360)` | — | 300–359 | 60 of 60 |
| F2B1 | pone.0344656.s002.xlsx [Sheet1], column 'Component1_OAV' | `np.random.seed(123)`, then `np.random.normal(-3.5, 0.7, 55)` | — | 0–54 | 55 of 55 |
| F2B2 | pone.0344656.s002.xlsx [Sheet1], column 'Component1_OAV' | `np.random.seed(123)`, then `np.random.normal(0, 0.8, 110)` | — | 55–109 | 55 of 55 |
| F2B3 | pone.0344656.s002.xlsx [Sheet1], column 'Component1_OAV' | `np.random.seed(123)`, then `np.random.normal(3.2, 0.9, 165)` | — | 110–164 | 55 of 55 |
| F2B4 | pone.0344656.s002.xlsx [Sheet1], column 'Component2_OAV' | `np.random.seed(123)`, then `np.random.normal(0.1, 0.6, 220)` | — | 165–219 | 55 of 55 |
| F2B5 | pone.0344656.s002.xlsx [Sheet1], column 'Component2_OAV' | `np.random.seed(123)`, then `np.random.normal(0, 0.9, 275)` | — | 220–274 | 55 of 55 |
| F2B6 | pone.0344656.s002.xlsx [Sheet1], column 'Component2_OAV' | `np.random.seed(123)`, then `np.random.normal(0, 1.1, 330)` | — | 275–329 | 55 of 55 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `s1_fig2_data.csv`, `s2_fig3_data.csv` | the published values (S1 Fig, S2 Fig) transcribed cell by cell with the spreadsheets' own column names and cell types |
| `extract_xlsx.py` | rebuilds the two CSVs from the spreadsheets in `sources/` (standard library only) |
| `replay.py` | regenerates all 690 values with NumPy, writes `compare.csv`, exits non-zero on any mismatch |
| `compare.csv` | published, generated and diff for every cell |
| `checks.py` | the supporting observations above |
| `plot_check.py` | optional scatter plots of the two files (needs matplotlib) |
| `requirements.txt` | `numpy` |
| `sources/` | downloaded Open Access material (gitignored, not pushed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "This study was supported by the following grants: ① Research on Artificial Intelligence Sample enhancement modeling technology and device for online rapid detection of liquor fermentation parameters (Item No: 2024YFFK0426); ② Based on ultra high resolution mass spectrometry and three dimensional fluorescence spectroscopy Aging changes of Sichuan Luzhou flavor liquor base liquor at different aging stages Research on Characteristics (Item No: SCSJS2024002). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
