"""Regenerate every cell of the supplementary Table_1.xlsx (188 rows x 7 columns) with NumPy's
legacy generator and compare it with the published values in table_1.csv.

One seeded stream, drawn in this order (np.random.seed(42)):

    Age                      normal(45.32, 5, 94), normal(46.12, 5, 94)        VRT, then non-VRT
    Gender                   choice(['Male','Female'], 94, p=[.6064,.3936]), then p=[.5851,.4149]
    Symptom Duration         choice(['<1 year','>1 year'], 94, p=[.5426,.4574]), then p=[.4894,.5106]
    DHI Score                normal(38.42, 5, 94), normal(45.61, 5, 94)
    HADS Anxiety Score       normal(10.25, 2, 94), normal(13.58, 2, 94)
    HADS Depression Score    normal(8.73, 2, 94), normal(10.21, 2, 94)
    EQ-5D Score              normal(0.72, 0.12, 94), normal(0.61, 0.10, 94)

A numeric cell counts as reproduced when the published number is exactly the generated number
rounded to 16 significant digits (the workbook holds 16 significant digits; the largest
difference from the unrounded double is about one unit in the last place). Text cells must be
identical. Writes compare.csv; exits non-zero unless every cell is reproduced.
Needs only NumPy.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 94

rows = list(csv.DictReader(open(HERE / "table_1.csv", encoding="utf-8")))

np.random.seed(42)
draw = np.random.normal
choice = np.random.choice

GEN = {}
GEN["Age"] = np.concatenate([draw(45.32, 5, N), draw(46.12, 5, N)])
GEN["Gender"] = np.concatenate([
    choice(["Male", "Female"], N, p=[0.6064, 0.3936]),
    choice(["Male", "Female"], N, p=[0.5851, 0.4149])])
GEN["Symptom Duration"] = np.concatenate([
    choice(["<1 year", ">1 year"], N, p=[0.5426, 0.4574]),
    choice(["<1 year", ">1 year"], N, p=[0.4894, 0.5106])])
GEN["DHI Score"] = np.concatenate([draw(38.42, 5, N), draw(45.61, 5, N)])
GEN["HADS Anxiety Score"] = np.concatenate([draw(10.25, 2, N), draw(13.58, 2, N)])
GEN["HADS Depression Score"] = np.concatenate([draw(8.73, 2, N), draw(10.21, 2, N)])
GEN["EQ-5D Score"] = np.concatenate([draw(0.72, 0.12, N), draw(0.61, 0.10, N)])
GEN["Group"] = np.array(["VRT"] * N + ["Non-VRT"] * N)

TEXT = {"Group", "Gender", "Symptom Duration"}
ORDER = ["Group", "Age", "Gender", "Symptom Duration", "DHI Score", "HADS Anxiety Score",
         "HADS Depression Score", "EQ-5D Score"]
assert len(rows) == 2 * N

out, tally, worst = [], {c: [0, 0] for c in ORDER}, {c: 0.0 for c in ORDER}
for i, r in enumerate(rows):
    o = {"sheet_row": i + 2}
    for c in ORDER:
        g = GEN[c][i]
        if c in TEXT:
            ok = r[c] == str(g)
            o[f"{c}_published"], o[f"{c}_generated"], o[f"{c}_diff"] = r[c], str(g), ""
        else:
            pub, gen = float(r[c]), float(g)
            d = pub - gen
            ok = pub == float(f"{gen:.16g}")
            worst[c] = max(worst[c], abs(d))
            o[f"{c}_published"], o[f"{c}_generated"] = r[c], repr(gen)
            o[f"{c}_diff"] = "0" if d == 0 else f"{d:.2e}"
        tally[c][0] += ok
        tally[c][1] += 1
    out.append(o)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for c in ORDER:
    k, n = tally[c]
    extra = "" if c in TEXT else f" (largest difference {worst[c]:.1e})"
    print(f"{c}: {k} of {n} cells reproduced{extra}")

# How tightly the 376 category labels fix the choice() probabilities: each label is
# 'first category' when the underlying uniform draw is below p, so p lies between the largest
# uniform of the first category and the smallest uniform of the second.
rs = np.random.RandomState(42)
rs.normal(45.32, 5, N); rs.normal(46.12, 5, N)
print("\nInterval for p (first category) implied by the labels, and the Table 1 percentage:")
for lab, col, first, pct in [("Gender, VRT", "Gender", "Male", 60.64),
                             ("Gender, non-VRT", "Gender", "Male", 58.51),
                             ("Symptom duration, VRT", "Symptom Duration", "<1 year", 54.26),
                             ("Symptom duration, non-VRT", "Symptom Duration", "<1 year", 48.94)]:
    u = rs.random_sample(N)
    i0 = 0 if "non" not in lab else N
    f = np.array([r[col] == first for r in rows[i0:i0 + N]])
    lo, hi = u[f].max(), u[~f].min()
    print(f"  {lab}: p in ({lo:.4f}, {hi:.4f}); Table 1 gives {pct}% -> {'inside' if lo < pct / 100 < hi else 'OUTSIDE'}")

ok = sum(v[0] for v in tally.values())
n = sum(v[1] for v in tally.values())
print(f"\n{ok} of {n} cells reproduced (940 numeric cells at 16 significant digits, "
      f"376 category labels, 188 group labels; {len(rows)} rows x 8 columns).")
sys.exit(0 if ok == n else 1)
