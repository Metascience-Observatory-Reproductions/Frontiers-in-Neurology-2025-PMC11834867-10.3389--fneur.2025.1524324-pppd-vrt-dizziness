# Reproducing data in "Evaluating the efficacy of vestibular rehabilitation therapy on quality of life in persistent postural-perceptual dizziness: the role of anxiety and depression in treatment outcomes" with a random number generator

**Summary**

- All **1,504** cells of the paper's only supplementary file, `Table_1.xlsx` (188 patient rows x 8 columns), are reproduced by one seeded stream of NumPy's legacy generator: 940 numeric cells (Age, DHI, HADS Anxiety, HADS Depression, EQ-5D) to 16 significant digits, and 564 text cells (Group, Gender, Symptom Duration) exactly.
- The recipe is `np.random.seed(42)` followed by `np.random.normal(mean, sd, 94)` and `np.random.choice(..., 94, p=...)` calls, first for the VRT group, then for the non-VRT group. The means and probabilities are the numbers printed in the paper's Table 1; the EQ-5D standard deviations are printed in Table 2.
- The paper describes the participants as 188 recruited PPPD patients with questionnaire scores. It does not say that any value was simulated.
- The workbook's own group means, percentages and p-values differ from the paper's Table 1, and the correlations printed in Table 5 do not hold in it (VRT rows: anxiety with DHI r = +0.05, printed -0.45).

## Paper

Alahmari K. A., Alshehri S. "Evaluating the efficacy of vestibular rehabilitation therapy on quality of life in persistent postural-perceptual dizziness: the role of anxiety and depression in treatment outcomes." *Frontiers in Neurology* 2025; 16: 1524324, published 4 February 2025. [doi:10.3389/fneur.2025.1524324](https://doi.org/10.3389/fneur.2025.1524324) · [Europe PMC](https://europepmc.org/article/PMC/PMC11834867).

## Dataset

The data file is **`Table_1.xlsx`** (sheet `Sheet1`, transcribed in `table_1.csv`), listed under "Supplementary material" with no caption. One row per patient: 94 `VRT` rows, then 94 `Non-VRT` rows; columns Group, Age, Gender, Symptom Duration, DHI Score, HADS Anxiety Score, HADS Depression Score, EQ-5D Score. Numeric cells have 14 to 16 significant digits; none of the Age, DHI and HADS values is an integer.

What the paper says about the data:
- Abstract, Methods: "This cross-sectional study assessed the effect of VRT on the QoL in 188 PPPD patients".
- Methods 2.6: "All data were collected via standardized questionnaires, patient interviews, and clinical assessments conducted by trained healthcare professionals."
- Results: "The demographic and clinical characteristics of the VRT and retrospective non-VRT observational groups are presented in Table 1." Table 1 ("Demographic and clinical characteristics.") prints group means and percentages, not patient rows.
- Data availability statement: "The original contributions presented in the study are included in the article/supplementary material, further inquiries can be directed to the corresponding author."

## Finding

The workbook equals the output of this program (Python, NumPy legacy `RandomState`):

```python
import numpy as np
np.random.seed(42)
age   = np.concatenate([np.random.normal(45.32, 5, 94), np.random.normal(46.12, 5, 94)])
sex   = np.concatenate([np.random.choice(["Male", "Female"], 94, p=[0.6064, 0.3936]),
                        np.random.choice(["Male", "Female"], 94, p=[0.5851, 0.4149])])
dur   = np.concatenate([np.random.choice(["<1 year", ">1 year"], 94, p=[0.5426, 0.4574]),
                        np.random.choice(["<1 year", ">1 year"], 94, p=[0.4894, 0.5106])])
dhi   = np.concatenate([np.random.normal(38.42, 5, 94),  np.random.normal(45.61, 5, 94)])
anx   = np.concatenate([np.random.normal(10.25, 2, 94),  np.random.normal(13.58, 2, 94)])
dep   = np.concatenate([np.random.normal(8.73, 2, 94),   np.random.normal(10.21, 2, 94)])
eq5d  = np.concatenate([np.random.normal(0.72, 0.12, 94), np.random.normal(0.61, 0.10, 94)])
```

- **Order.** Age, Gender, Symptom Duration, DHI, HADS Anxiety, HADS Depression, EQ-5D; in each, the VRT block (sheet rows 2-95) before the non-VRT block (rows 96-189).
- **Means.** The ten means (45.32, 46.12, 38.42, 45.61, 10.25, 13.58, 8.73, 10.21, 0.72, 0.61) are Table 1's VRT and non-VRT values. The standard deviations 0.12 and 0.10 are Table 2's EQ-5D SDs; the SDs 5, 5, 2 and 2 for the other columns are not printed in the paper.
- **Categories.** The probabilities are Table 1's "Male (%)" and "Symptom Duration < 1 year (%)" rows. The labels fix each probability only inside an interval; each Table 1 percentage lies inside its interval (`replay.py` prints them).
- **No clipping.** The normal draws are used as drawn (ages 32.2 to 59.7; one EQ-5D value is 1.008).
- **Disclosure.** The paper does not say the workbook, or any value in it, was simulated or randomly generated.

`python replay.py` regenerates all cells, writes `compare.csv` and exits non-zero on any mismatch. It prints:

`1504 of 1504 cells reproduced (940 numeric cells at 16 significant digits, 376 category labels, 188 group labels; 188 rows x 8 columns).`

A numeric cell counts as reproduced when the published number equals the generated number rounded to 16 significant digits (largest difference from the unrounded output: 7.1e-15).

## Published vs generated values

Built from `compare.csv`: first five and last rows of each group (generated values rounded to 16 significant digits). `compare.csv` holds all 188 rows, the exact generated values and the differences.

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">Age</th><th colspan="2">DHI Score</th><th colspan="2">HADS Anxiety Score</th><th colspan="2">HADS Depression Score</th><th colspan="2">EQ-5D Score</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>VRT</td><td>47.80357076505616</td><td>47.80357076505616</td><td>30.84404468900724</td><td>30.84404468900724</td><td>9.102675986239527</td><td>9.102675986239527</td><td>7.454520031497369</td><td>7.454520031497369</td><td>0.5729081204397191</td><td>0.5729081204397191</td></tr>
<tr><td>3</td><td>VRT</td><td>44.62867849414408</td><td>44.62867849414408</td><td>45.25437133722262</td><td>45.25437133722262</td><td>9.156282117519215</td><td>9.156282117519215</td><td>7.668006089996365</td><td>7.668006089996365</td><td>0.5442750143748216</td><td>0.5442750143748216</td></tr>
<tr><td>4</td><td>VRT</td><td>48.55844269050346</td><td>48.55844269050346</td><td>46.64483856750642</td><td>46.64483856750642</td><td>10.184493459568</td><td>10.184493459568</td><td>7.483718947150471</td><td>7.483718947150471</td><td>0.7469342182271966</td><td>0.7469342182271966</td></tr>
<tr><td>5</td><td>VRT</td><td>52.93514928204013</td><td>52.93514928204013</td><td>37.17481980221811</td><td>37.17481980221811</td><td>9.16315045773247</td><td>9.16315045773247</td><td>7.619045761679491</td><td>7.619045761679491</td><td>0.8456517963134585</td><td>0.8456517963134585</td></tr>
<tr><td>6</td><td>VRT</td><td>44.14923312638332</td><td>44.14923312638332</td><td>41.30278481527883</td><td>41.30278481527883</td><td>8.82430843464567</td><td>8.82430843464567</td><td>7.455225745386965</td><td>7.455225745386965</td><td>0.9220713229749442</td><td>0.9220713229749442</td></tr>
<tr><td>95</td><td>VRT</td><td>43.68168926701116</td><td>43.68168926701116</td><td>36.37962313489224</td><td>36.37962313489224</td><td>12.35728359321568</td><td>12.35728359321568</td><td>10.47491465656029</td><td>10.47491465656029</td><td>0.7594514892364176</td><td>0.7594514892364176</td></tr>
<tr><td>96</td><td>Non-VRT</td><td>44.15945923433921</td><td>44.15945923433921</td><td>35.41937732411073</td><td>35.41937732411073</td><td>11.68120222233611</td><td>11.68120222233611</td><td>11.51040235591732</td><td>11.51040235591732</td><td>0.6421357215450273</td><td>0.6421357215450273</td></tr>
<tr><td>97</td><td>Non-VRT</td><td>38.8024252593394</td><td>38.8024252593394</td><td>40.56956844541298</td><td>40.56956844541298</td><td>18.84476412967478</td><td>18.84476412967478</td><td>10.01164827244124</td><td>10.01164827244124</td><td>0.6521920754235284</td><td>0.6521920754235284</td></tr>
<tr><td>98</td><td>Non-VRT</td><td>47.60060138532288</td><td>47.60060138532288</td><td>36.25604039487072</td><td>36.25604039487072</td><td>14.56663580176178</td><td>14.56663580176178</td><td>13.90327399209533</td><td>13.90327399209533</td><td>0.7713711269058647</td><td>0.7713711269058647</td></tr>
<tr><td>189</td><td>Non-VRT</td><td>45.75585543671563</td><td>45.75585543671563</td><td>44.88819794038029</td><td>44.88819794038029</td><td>18.49060027982179</td><td>18.49060027982179</td><td>13.35797352658007</td><td>13.35797352658007</td><td>0.6513799097451498</td><td>0.6513799097451498</td></tr>
</table>

<table>
<tr><th rowspan="2">sheet row</th><th rowspan="2">Group</th><th colspan="2">Gender</th><th colspan="2">Symptom Duration</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>VRT</td><td>Female</td><td>Female</td><td><1 year</td><td><1 year</td></tr>
<tr><td>3</td><td>VRT</td><td>Female</td><td>Female</td><td>>1 year</td><td>>1 year</td></tr>
<tr><td>4</td><td>VRT</td><td>Male</td><td>Male</td><td>>1 year</td><td>>1 year</td></tr>
<tr><td>5</td><td>VRT</td><td>Male</td><td>Male</td><td><1 year</td><td><1 year</td></tr>
<tr><td>6</td><td>VRT</td><td>Female</td><td>Female</td><td><1 year</td><td><1 year</td></tr>
<tr><td>95</td><td>VRT</td><td>Male</td><td>Male</td><td>>1 year</td><td>>1 year</td></tr>
<tr><td>96</td><td>Non-VRT</td><td>Male</td><td>Male</td><td>>1 year</td><td>>1 year</td></tr>
<tr><td>97</td><td>Non-VRT</td><td>Male</td><td>Male</td><td>>1 year</td><td>>1 year</td></tr>
<tr><td>98</td><td>Non-VRT</td><td>Male</td><td>Male</td><td>>1 year</td><td>>1 year</td></tr>
<tr><td>189</td><td>Non-VRT</td><td>Female</td><td>Female</td><td><1 year</td><td><1 year</td></tr>
</table>

## Supporting observations (`python checks.py`)

These need no generator. They compare the workbook with the paper's printed tables.

1. **Table 1 means.** 9 of the 10 printed means differ from the workbook's group means by more than 0.005 (VRT age 45.32 printed, 44.85 in the workbook; VRT HADS anxiety 10.25 vs 9.97).
2. **Table 1 percentages.** Printed male 60.64% (57 of 94) and 58.51% (55 of 94); the workbook has 56 and 51. Printed "< 1 year" 54.26% (51 of 94) and 48.94% (46 of 94); the workbook has 45 and 49.
3. **Table 1 p-values.** From the workbook: age p = 0.026 (printed 0.235), DHI 6.2e-20 (0.001), HADS anxiety 1.5e-31 (0.007), HADS depression 3.2e-06 (0.009), EQ-5D 4.9e-12 (0.032). Chi-square for symptom duration: 0.466 from the printed percentages, 0.560 from the workbook (printed 0.023); for gender 0.766 and 0.461 (printed 0.412).
4. **Kind of numbers.** The Methods give the DHI as a total "ranging from 0 (no handicap) to 100 (severe handicap)" and each HADS subscale "total subscale scores ranging from 0 to 21". None of the 752 Age, DHI and HADS cells is an integer. The EQ-5D index, "ranging from 0 (worst imaginable health state) to 1 (perfect health)", is 1.008410 in sheet row 82.
5. **Table 2.** From the printed means and SDs (0.72, 0.12; 0.61, 0.10) and n = 94 each, t = 6.83; the printed t is 2.17 (which matches the printed p = 0.032). The workbook gives t = 7.39.
6. **Table 3.** Printed n = 85 and 103, under the caption "in VRT patients" (n = 94). Table 1's percentages imply 97 and 91 patients; the workbook has 94 and 94 (VRT rows: 45 and 49). The printed n, means and SDs give F = 147.0 (printed 15.67). The workbook's DHI means by duration are 42.24 and 41.58 (F = 0.49), not 30.42 and 45.62.
7. **Table 4.** Workbook VRT DHI means by HADS anxiety band: 36.39 (n = 6), 38.19 (n = 58), 38.08 (n = 30); printed 28.45, 38.52, 48.23.
8. **Table 5.** In the 94 VRT rows the correlations are anxiety-DHI +0.05, anxiety-EQ-5D +0.08, depression-DHI -0.08, depression-EQ-5D -0.18; printed -0.45, -0.40, -0.51, -0.38. Across all 188 rows anxiety-DHI is +0.44. The Results read the negative DHI correlations as showing "that higher anxiety and depression were associated with worse dizziness-related handicap"; Methods 2.4.2 says higher DHI means greater handicap.
9. **Design.** The workbook has one value per patient and measure, although Methods 2.5 describes baseline, post-therapy and 12-week measurements.

## Technical notes

- The generator is NumPy's legacy `RandomState` (Mersenne Twister, seed 42). `normal()` uses the polar method; `choice(..., p=)` takes one uniform per label and compares it with the cumulative probabilities.
- The screen counts stream positions in normal outputs: Age at 0-187, then DHI, HADS Anxiety, HADS Depression and EQ-5D at 472-1223 in 94-value blocks. The gap 188-471 is where the four `choice` calls (376 uniform draws) sit.

## Not explained

- How the values entered the workbook, and why they equal draws whose means and probabilities are Table 1's printed numbers.
- The SDs 5, 5, 2 and 2 of Age, DHI, HADS Anxiety and HADS Depression are not printed in the paper; the replay takes them from the match.
- The `choice` probabilities are fixed only within the printed intervals; the Table 1 percentages are consistent with them but not the only possible values.
- Whether Tables 2-5 were computed from any dataset: they do not follow from the workbook (observations 5-8), and the paper provides no other data file.
- The `Group` column is a plain label (94 `VRT` rows, then 94 `Non-VRT` rows); it has no random component to test.

## Open checks

- Whether the publisher's copy of the workbook equals the Europe PMC copy used here.
- Whether an earlier version of this work (thesis, preprint, conference paper) exists; none was searched for.
- Whether Figures 1-3 are plotted from the workbook; they were not examined.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Related reproductions

The first author, Khalid A. Alahmari (King Khalid University), is an author of four other papers in the same screen.

- Related flagged paper (no reproduction repo yet): Alkhamis B. A., Elrefaey B. H., Alahmari K. A., Koura G. M., Alfaya F. F., Reddy R. S. "Cervical proprioception, postural control, and pain: unraveling the interconnected challenges in rheumatoid arthritis." *Journal of Orthopaedic Surgery and Research* 2025; 20. [doi:10.1186/s13018-025-05572-y](https://doi.org/10.1186/s13018-025-05572-y); shared author K. A. Alahmari. Also flagged: supplementary workbook equal to seeded NumPy normal draws.
- Related flagged paper (no reproduction repo yet): Alkhamis B. A., Reddy R. S., Alahmari K. A., et al. "Balancing act: Unraveling the link between muscle strength, proprioception, and stability in unilateral hip osteoarthritis." *PLOS ONE* 2024; 19(2): e0298625. [doi:10.1371/journal.pone.0298625](https://doi.org/10.1371/journal.pone.0298625); shared author K. A. Alahmari. Also flagged: raw-data file equal to seeded NumPy normal draws.
- Related flagged paper (no reproduction repo yet): Reddy R. S., Alahmari K. A., Alshahrani M. S., et al. "Exploring the impact of physiotherapy on health outcomes in older adults with chronic diseases: a cross-sectional analysis." *Frontiers in Public Health* 2024; 12. [doi:10.3389/fpubh.2024.1415882](https://doi.org/10.3389/fpubh.2024.1415882); shared author K. A. Alahmari. Also flagged: supplementary table equal to seeded NumPy normal draws.
- Related flagged paper (no reproduction repo yet): Alkhamis B. A., Elrefaey B. H., Almohiza M. A., Alahmari K. A., et al. "Cognition, fear, and falls: psychological predictors of balance impairment in community-dwelling older adults." *Frontiers in Psychiatry* 2025; 16. [doi:10.3389/fpsyt.2025.1610894](https://doi.org/10.3389/fpsyt.2025.1610894); shared author K. A. Alahmari. Also flagged: supplementary table equal to seeded NumPy normal draws, seed 42 as here.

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
| F1B1 | Table_1.xlsx [Sheet1], column 'Age' | `np.random.seed(42)`, then `np.random.normal(45.32, 5, 94)` | — | 0–93 | 94 of 94 |
| F1B2 | Table_1.xlsx [Sheet1], column 'Age' | `np.random.seed(42)`, then `np.random.normal(46.12, 5, 188)` | — | 94–187 | 94 of 94 |
| F1B3 | Table_1.xlsx [Sheet1], column 'DHI Score' | `np.random.seed(42)`, then `np.random.normal(38.42, 5, 566)` | — | 472–565 | 94 of 94 |
| F1B4 | Table_1.xlsx [Sheet1], column 'DHI Score' | `np.random.seed(42)`, then `np.random.normal(45.61, 5, 660)` | — | 566–659 | 94 of 94 |
| F1B5 | Table_1.xlsx [Sheet1], column 'HADS Anxiety Score' | `np.random.seed(42)`, then `np.random.normal(10.25, 2, 754)` | — | 660–753 | 94 of 94 |
| F1B6 | Table_1.xlsx [Sheet1], column 'HADS Anxiety Score' | `np.random.seed(42)`, then `np.random.normal(13.58, 2, 848)` | — | 754–847 | 94 of 94 |
| F1B7 | Table_1.xlsx [Sheet1], column 'HADS Depression Score' | `np.random.seed(42)`, then `np.random.normal(8.73, 2, 942)` | — | 848–941 | 94 of 94 |
| F1B8 | Table_1.xlsx [Sheet1], column 'HADS Depression Score' | `np.random.seed(42)`, then `np.random.normal(10.21, 2, 1036)` | — | 942–1035 | 94 of 94 |
| F1B9 | Table_1.xlsx [Sheet1], column 'EQ-5D Score' | `np.random.seed(42)`, then `np.random.normal(0.72, 0.12, 1130)` | — | 1036–1129 | 94 of 94 |
| F1B10 | Table_1.xlsx [Sheet1], column 'EQ-5D Score' | `np.random.seed(42)`, then `np.random.normal(0.61, 0.1, 1224)` | — | 1130–1223 | 94 of 94 |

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
| `table_1.csv` | the published workbook `Table_1.xlsx`, transcribed with the paper's column names |
| `replay.py` | regenerates every cell with NumPy only, writes `compare.csv`, exits non-zero on any mismatch |
| `compare.csv` | published, generated and difference for every cell |
| `checks.py` | comparison of the workbook with the printed Tables 1-5 (needs SciPy) |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | local copies of the workbook, article XML and PDF (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (funding statement). "The authors extend their appreciation to the Deanship of Research and Graduate Studies at King Khalid University, Kingdom of Saudi Arabia for funding this work through a Small Research Group under grant number RGP: 1/117/45."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
