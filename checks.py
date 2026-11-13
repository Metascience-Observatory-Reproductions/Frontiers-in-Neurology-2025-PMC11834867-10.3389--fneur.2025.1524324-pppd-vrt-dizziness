"""Consistency checks between the supplementary Table_1.xlsx (table_1.csv) and the paper's own
tables and text. No generator is used.

1. Table 1 means vs the workbook's group means and SDs.
2. Table 1 percentages (sex, symptom duration) vs the workbook's counts.
3. Table 1 p-values recomputed from the workbook, and from the printed percentages.
4. What kind of numbers the cells are (HADS 0-21 sums, DHI 0-100, EQ-5D index, ages).
5. Table 2 (EQ-5D) recomputed from the workbook and from its own printed summary.
6. Table 3 (DHI by symptom duration): n, means and F from the workbook and from the printed summary.
7. Table 4 (DHI and EQ-5D by HADS band): workbook vs printed means.
8. Table 5 (correlations of HADS with DHI and EQ-5D): workbook vs printed.
9. What the workbook contains compared with the study design in Methods 2.5.

Run:  python checks.py      (needs numpy and scipy)
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table_1.csv", encoding="utf-8")))


def col(name, mask=None):
    x = np.array([float(r[name]) for r in rows])
    return x if mask is None else x[mask]


def txt(name):
    return np.array([r[name] for r in rows])


grp, sex, dur = txt("Group"), txt("Gender"), txt("Symptom Duration")
V, NV = grp == "VRT", grp == "Non-VRT"
ALL = np.ones(len(rows), bool)
AGE, DHI, ANX, DEP, EQ = (col(c) for c in
                          ["Age", "DHI Score", "HADS Anxiety Score", "HADS Depression Score", "EQ-5D Score"])
VARS = [("Age", AGE), ("DHI Score", DHI), ("HADS Anxiety Score", ANX),
        ("HADS Depression Score", DEP), ("EQ-5D Score", EQ)]

print(f"Workbook: {len(rows)} rows, VRT {V.sum()}, Non-VRT {NV.sum()}\n")

# 1 ------------------------------------------------------------------------------------------
T1 = {"Age": (45.32, 46.12, 0.235), "DHI Score": (38.42, 45.61, 0.001),
      "HADS Anxiety Score": (10.25, 13.58, 0.007), "HADS Depression Score": (8.73, 10.21, 0.009),
      "EQ-5D Score": (0.72, 0.61, 0.032)}
print("1. Table 1 means vs the workbook (mean, SD) by group")
print(f"{'':<24}{'VRT: Table 1':>13}{'workbook':>10}{'SD':>7} | {'non-VRT: Table 1':>17}{'workbook':>10}{'SD':>7}")
for name, x in VARS:
    a, b, _ = T1[name]
    print(f"{name:<24}{a:>13}{x[V].mean():>10.3f}{x[V].std(ddof=1):>7.3f} | {b:>17}{x[NV].mean():>10.3f}{x[NV].std(ddof=1):>7.3f}")
far = sum(abs(x[m].mean() - t) > 0.005 for name, x in VARS for m, t in [(V, T1[name][0]), (NV, T1[name][1])])
print(f"   {far} of the 10 printed means differ from the workbook's group mean by more than half "
      "the last printed digit (0.005).\n")

# 2 ------------------------------------------------------------------------------------------
print("2. Table 1 percentages vs the workbook's counts (n = 94 per group)")
T1P = [("Male (%)", sex == "Male", 60.64, 58.51), ("Female (%)", sex == "Female", 39.36, 41.49),
       ("Symptom duration < 1 year (%)", dur == "<1 year", 54.26, 48.94),
       ("Symptom duration > 1 year (%)", dur == ">1 year", 45.74, 51.06)]
for lab, m, pv, pn in T1P:
    kv, kn = (m & V).sum(), (m & NV).sum()
    print(f"   {lab:<31} VRT: printed {pv:>5} = {pv*0.94:.2f}/94, workbook {kv}/94 = {kv/0.94:.2f}"
          f" | non-VRT: printed {pn:>5} = {pn*0.94:.2f}/94, workbook {kn}/94 = {kn/0.94:.2f}")
print()

# 3 ------------------------------------------------------------------------------------------
print("3. Table 1 p-values: printed, recomputed from the workbook (Student t / chi-square)")
for name, x in VARS:
    t = stats.ttest_ind(x[V], x[NV])
    print(f"   {name:<24} printed p = {T1[name][2]:<6} workbook t = {t.statistic:>7.2f}, p = {t.pvalue:.2g}")
for lab, m, pp in [("Gender", sex == "Male", 0.412), ("Symptom duration", dur == "<1 year", 0.023)]:
    tab = [[(m & V).sum(), (~m & V).sum()], [(m & NV).sum(), (~m & NV).sum()]]
    p_wb = stats.chi2_contingency(tab, correction=False)[1]
    pct = {"Gender": (60.64, 58.51), "Symptom duration": (54.26, 48.94)}[lab]
    tab2 = [[round(pct[0] * .94), 94 - round(pct[0] * .94)], [round(pct[1] * .94), 94 - round(pct[1] * .94)]]
    p_pr = stats.chi2_contingency(tab2, correction=False)[1]
    print(f"   {lab:<24} printed p = {pp:<6} chi-square p: workbook {p_wb:.3f}, from the printed percentages {p_pr:.3f}")
print()

# 4 ------------------------------------------------------------------------------------------
print("4. What kind of numbers the cells are")
print(f"   integer-valued cells: Age {int((AGE == AGE.round()).sum())}, DHI {int((DHI == DHI.round()).sum())}, "
      f"HADS Anxiety {int((ANX == ANX.round()).sum())}, HADS Depression {int((DEP == DEP.round()).sum())} (of 188 each)")
print("   Methods 2.4.2: the DHI is 25 items scored 0-4, 'ranging from 0 (no handicap) to 100 (severe handicap)'; "
      "2.4.3: each HADS subscale is seven items scored 0-3, 'total subscale scores ranging from 0 to 21'.")
print(f"   ranges: Age {AGE.min():.1f}-{AGE.max():.1f}; DHI {DHI.min():.1f}-{DHI.max():.1f}; "
      f"HADS Anxiety {ANX.min():.1f}-{ANX.max():.1f}; HADS Depression {DEP.min():.1f}-{DEP.max():.1f}; "
      f"EQ-5D {EQ.min():.3f}-{EQ.max():.3f}")
print(f"   EQ-5D cells above 1: {int((EQ > 1).sum())} (Methods 2.4.1: 'a single index score ranging from 0 (worst imaginable health state) to 1 (perfect health)'), "
      f"value {EQ.max():.6f} in sheet row {int(EQ.argmax()) + 2}")
sig = [len(r[c].replace(".", "").lstrip("0")) for r in rows for c in
       ["Age", "DHI Score", "HADS Anxiety Score", "HADS Depression Score", "EQ-5D Score"]]
print(f"   significant digits per Age/DHI/HADS/EQ-5D cell: {min(sig)} to {max(sig)}")
print()

# 5 ------------------------------------------------------------------------------------------
print("5. Table 2 (EQ-5D, VRT n = 94 vs non-VRT n = 94; printed t = 2.17, df = 186, p = 0.032)")
t = stats.ttest_ind(EQ[V], EQ[NV])
print(f"   workbook: means {EQ[V].mean():.3f} / {EQ[NV].mean():.3f}, SDs {EQ[V].std(ddof=1):.3f} / {EQ[NV].std(ddof=1):.3f}, "
      f"t = {t.statistic:.2f}, p = {t.pvalue:.1e}")
tp = (0.72 - 0.61) / np.sqrt(0.12 ** 2 / 94 + 0.10 ** 2 / 94)
print(f"   from the printed means and SDs (0.72, 0.12; 0.61, 0.10): t = {tp:.2f}, p = {2 * stats.t.sf(tp, 186):.1e}")
print(f"   t = 2.17 on 186 df corresponds to p = {2 * stats.t.sf(2.17, 186):.3f} (the printed p)")
print(f"   printed SEMs 0.012 and 0.010 vs SD/sqrt(94): {0.12 / np.sqrt(94):.4f}, {0.10 / np.sqrt(94):.4f}")
print()

# 6 ------------------------------------------------------------------------------------------
print("6. Table 3 (DHI by symptom duration, 'in VRT patients'; printed n = 85 and 103, "
      "means 30.42 and 45.62, SDs 7.54 and 9.31, F = 15.67)")
for lab, m in [("VRT rows only", V), ("all 188 rows", ALL)]:
    a, b = DHI[m & (dur == "<1 year")], DHI[m & (dur == ">1 year")]
    f = stats.f_oneway(a, b)
    print(f"   workbook, {lab}: < 1 year n = {len(a)}, mean {a.mean():.2f}, SD {a.std(ddof=1):.2f}; "
          f"> 1 year n = {len(b)}, mean {b.mean():.2f}, SD {b.std(ddof=1):.2f}; F = {f.statistic:.2f}, p = {f.pvalue:.2f}")
n1, m1, s1, n2, m2, s2 = 85, 30.42, 7.54, 103, 45.62, 9.31
sp2 = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (n1 + n2 - 2)
F = (m1 - m2) ** 2 / (sp2 * (1 / n1 + 1 / n2))
print(f"   F from the printed n, means and SDs: {F:.1f} (printed 15.67)")
for lab, n, m, s, lo, hi in [("< 1 year", n1, m1, s1, 28.12, 32.72), (">1 year", n2, m2, s2, 43.0, 48.24)]:
    h = stats.t.ppf(0.975, n - 1) * s / np.sqrt(n)
    print(f"   95% CI for {lab}: printed {lo}-{hi} (half-width {(hi - lo) / 2:.2f}); "
          f"from the printed n, mean, SD: {m - h:.2f}-{m + h:.2f} (half-width {h:.2f})")
print(f"   Table 1 gives {round(.5426 * 94) + round(.4894 * 94)} patients with < 1 year and "
      f"{188 - round(.5426 * 94) - round(.4894 * 94)} with > 1 year across the two groups (printed n = 85, 103).")
print()

# 7 ------------------------------------------------------------------------------------------
print("7. Table 4: mean DHI (SD), mean EQ-5D (SD) by HADS band, VRT rows (all rows in brackets)")
T4 = {("anxiety", "low 0-7"): ("28.45 (6.75)", "0.85 (0.11)"), ("anxiety", "moderate 8-10"): ("38.52 (8.13)", "0.72 (0.14)"),
      ("anxiety", "high 11-21"): ("48.23 (10.34)", "0.62 (0.15)"), ("depression", "low 0-7"): ("29.34 (6.85)", "0.84 (0.10)"),
      ("depression", "moderate 8-10"): ("40.12 (7.89)", "0.71 (0.13)"), ("depression", "high 11-21"): ("49.78 (9.45)", "0.60 (0.14)")}


def band(x, lab):
    return x <= 7 if lab.startswith("low") else ((x > 7) & (x < 11) if lab.startswith("mod") else x >= 11)


def ms(x):
    return f"{x.mean():.2f} ({x.std(ddof=1):.2f})" if len(x) > 1 else "n/a"


for (var, lab), (pd_, pe) in T4.items():
    x = ANX if var == "anxiety" else DEP
    b = band(x, lab)
    print(f"   {var:<11}{lab:<14} printed DHI {pd_:<14} EQ-5D {pe:<12} | workbook VRT n = {(b & V).sum():>2}: "
          f"DHI {ms(DHI[b & V])}, EQ-5D {ms(EQ[b & V])}  [all n = {b.sum():>3}: DHI {ms(DHI[b])}, EQ-5D {ms(EQ[b])}]")
print()

# 8 ------------------------------------------------------------------------------------------
print("8. Table 5: Pearson correlations (printed: anxiety/DHI -0.45, anxiety/EQ-5D -0.40, "
      "depression/DHI -0.51, depression/EQ-5D -0.38)")
for lab, m in [("VRT rows (n = 94)", V), ("all rows (n = 188)", ALL)]:
    s = []
    for vn, x in [("anxiety", ANX), ("depression", DEP)]:
        for yn, y in [("DHI", DHI), ("EQ-5D", EQ)]:
            r = stats.pearsonr(x[m], y[m])
            s.append(f"{vn}/{yn} r = {r.statistic:+.2f} (p = {r.pvalue:.2g})")
    print(f"   workbook, {lab}: " + "; ".join(s))
print("   Direction: the Results report 'moderate negative correlations with DHI scores' and add "
      "'indicating that higher anxiety and depression were associated with worse dizziness-related "
      "handicap'; Methods 2.4.2 says higher DHI scores mean a greater handicap.")
print()

# 9 ------------------------------------------------------------------------------------------
print("9. Workbook structure vs Methods 2.5")
print(f"   header: {', '.join(rows[0].keys())}")
print("   One value per patient and measure; no baseline/post-therapy/12-week columns, although "
      "Methods 2.5 says the DHI, HADS and EQ-5D were measured at baseline, after 8 weeks and at "
      "12 weeks, and Results give a 12-week mean DHI of 39.12 and EQ-5D of 0.71.")
print(f"   Sheet columns hold no patient identifiers; rows are ordered VRT x {V.sum()} then Non-VRT x {NV.sum()}.")
