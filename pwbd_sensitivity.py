"""PwBD sensitivity check (added in v1.0.1, 28 Dec 2026).

Candidates recommended under the Persons with Benchmark Disabilities (PwBD) provision are
selected against separate, lower cut-offs. Most are recorded in the General category.
This script shows how they affect (1) the pooled category gaps and (2) the lowest
written-mark quintile. Standard library only:

    python pwbd_sensitivity.py

Writes outputs/pwbd_sensitivity.csv and outputs/quintile_composition.csv.
Quintiles are global (all six years pooled), exactly as in the notebook.
"""
import csv
import math
import random
import statistics as st
from pathlib import Path

OUT = Path(__file__).parent / "outputs"
CATS = ["General", "OBC", "EWS", "SC", "ST"]
rows = list(csv.DictReader(open(OUT / "cleaned_data.csv", encoding="utf-8")))
for r in rows:
    r["written_total"] = float(r["written_total"])
    r["interview"] = float(r["interview"])
    r["pwbd"] = r["is_pwbd"] == "True"


def gaps(sample, label, seed=42, reps=2000):
    rnd = random.Random(seed)
    g = [r["interview"] for r in sample if r["category"] == "General"]
    out = []
    for c in CATS[1:]:
        x = [r["interview"] for r in sample if r["category"] == c]
        gap = st.mean(g) - st.mean(x)
        sp = math.sqrt(((len(g) - 1) * st.variance(g) + (len(x) - 1) * st.variance(x)) / (len(g) + len(x) - 2))
        boot = sorted(st.mean(rnd.choices(g, k=len(g))) - st.mean(rnd.choices(x, k=len(x))) for _ in range(reps))
        out.append({"sample": label, "comparison": f"General vs {c}", "n_general": len(g), "n_category": len(x),
                    "general_mean": round(st.mean(g), 2), "category_mean": round(st.mean(x), 2),
                    "gap": round(gap, 2), "ci95_lo": round(boot[int(reps * .025)], 2),
                    "ci95_hi": round(boot[int(reps * .975) - 1], 2), "cohens_d": round(gap / sp, 3)})
    return out


res = gaps(rows, "all candidates") + gaps([r for r in rows if not r["pwbd"]], "excluding PwBD")
with open(OUT / "pwbd_sensitivity.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)

# global quintile cut points on written_total, matching pd.qcut(q=5)
w_sorted = sorted(r["written_total"] for r in rows)
n = len(w_sorted)
def qcut_edge(p):
    pos = (n - 1) * p; lo = math.floor(pos)
    return w_sorted[lo] + (w_sorted[min(lo + 1, n - 1)] - w_sorted[lo]) * (pos - lo)
edges = [qcut_edge(k / 5) for k in (1, 2, 3, 4)]
def quint(x):
    return next((i + 1 for i, e in enumerate(edges) if x <= e), 5)

comp = []
for q in range(1, 6):
    for c in CATS:
        grp = [r for r in rows if r["category"] == c and quint(r["written_total"]) == q]
        npw = [r for r in grp if not r["pwbd"]]
        comp.append({"quintile": f"Q{q}", "category": c, "n_all": len(grp),
                     "n_pwbd": len(grp) - len(npw), "n_excluding_pwbd": len(npw),
                     "mean_interview_all": round(st.mean(r["interview"] for r in grp), 1) if grp else "",
                     "mean_interview_excluding_pwbd": round(st.mean(r["interview"] for r in npw), 1) if npw else ""})
with open(OUT / "quintile_composition.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(comp[0])); w.writeheader(); w.writerows(comp)

for r in res:
    print(f"{r['sample']:15} {r['comparison']:16} gap {r['gap']:6} CI [{r['ci95_lo']}, {r['ci95_hi']}] d {r['cohens_d']}")
q1g = next(c for c in comp if c["quintile"] == "Q1" and c["category"] == "General")
print("Q1 General:", q1g)
