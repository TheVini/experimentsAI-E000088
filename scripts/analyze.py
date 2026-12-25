"""inputs/units.csv -> results/summary.{json,md}. Unit = a comparison stated in both the v1 and the r2 findings of one experiment; classes first / second / equiv / inconc.
Primary: share of units whose class differs between v1 and r2, with a 95% bootstrap interval over experiments (clusters of units).
H1 supported if the lower limit >= 0.25, refuted if the upper limit < 0.25, otherwise inconclusive.
Exploratory (no correction): transition matrix, share of v1 differences that are not differences in r2, share of v1 equivalences retained, shares by experiment, groups T and D."""
import csv, json
from collections import Counter, defaultdict
from pathlib import Path
import numpy as np
import yaml
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
P = yaml.safe_load(open(ROOT / "configs" / "analysis.yaml", encoding="utf-8"))
rows = list(csv.DictReader(open(ROOT / "inputs" / "units.csv", encoding="utf-8")))
rng = np.random.default_rng(P["seed"])
exps = sorted({r["experiment"] for r in rows})
by = defaultdict(list)
for r in rows:
    by[r["experiment"]].append(r["v1_class"] != r["r2_class"])


def boot(sel_fn):
    """share of changed units and a cluster bootstrap interval; sel_fn(row) selects the units"""
    sel = {e: [r["v1_class"] != r["r2_class"] for r in rows if r["experiment"] == e and sel_fn(r)] for e in exps}
    tot = [x for e in exps for x in sel[e]]
    if not tot:
        return None
    est = float(np.mean(tot)); out = []
    for _ in range(P["n_cluster_boot"]):
        ks = rng.integers(0, len(exps), len(exps)); xs = [x for k in ks for x in sel[exps[k]]]
        if xs:
            out.append(np.mean(xs))
    return est, float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5)), len(tot), int(sum(tot))


res = {}
L = [f"{len(rows)} shared comparisons from {len(exps)} experiments (v1 against its r2 rerun); class = the experiment's own verdict: first / second arm better, equivalent, inconclusive", ""]
est, lo, hi, n, k = boot(lambda r: True)
h1 = "supported" if lo >= P["threshold"] else ("refuted" if hi < P["threshold"] else "inconclusive")
res["primary"] = dict(share=est, ci95=[lo, hi], n=n, changed=k, H1=h1)
L += [f"**Primary:** {k} of {n} comparisons change class ({est:.1%}; 95% bootstrap interval over experiments [{lo:.1%}, {hi:.1%}]); threshold {P['threshold']:.0%}: H1 **{h1}**", ""]
cm = Counter((r["v1_class"], r["r2_class"]) for r in rows)
cls = ["first", "second", "equiv", "inconc"]
L += ["Transitions (rows v1, columns r2)", "", "| v1 \\ r2 | " + " | ".join(cls) + " |", "|---|" + "---|" * 4]
for a in cls:
    L.append(f"| {a} | " + " | ".join(str(cm[(a, b)]) for b in cls) + " |")
res["transitions"] = {f"{a}->{b}": cm[(a, b)] for a in cls for b in cls}
L += ["", "Exploratory (uncorrected)", ""]
for name, fn in [("v1 'difference' (first or second): changed class", lambda r: r["v1_class"] in ("first", "second")),
                 ("v1 'equivalent': changed class", lambda r: r["v1_class"] == "equiv"),
                 ("v1 'inconclusive': changed class", lambda r: r["v1_class"] == "inconc")]:
    b = boot(fn)
    if b:
        res[name] = dict(share=b[0], ci95=[b[1], b[2]], n=b[3], changed=b[4]); L.append(f"- {name}: {b[4]} of {b[3]} ({b[0]:.1%}; interval [{b[1]:.1%}, {b[2]:.1%}])")
dv = sum(1 for r in rows if r["v1_class"] in ("first", "second") and r["r2_class"] not in ("first", "second"))
nd = sum(1 for r in rows if r["v1_class"] in ("first", "second"))
L.append(f"- v1 differences that are not differences in r2 (equivalent or inconclusive): {dv} of {nd}; v1 differences that reverse direction: {sum(1 for r in rows if {r['v1_class'], r['r2_class']} == {'first', 'second'})}")
L += ["", "By experiment", "", "| Experiment | comparisons | changed | share |", "|---|---|---|---|"]
for e in exps:
    L.append(f"| {e} | {len(by[e])} | {sum(by[e])} | {np.mean(by[e]):.0%} |")
res["by_experiment"] = {e: [len(by[e]), int(sum(by[e]))] for e in exps}
for g, key in (("T (r2 tuned hyperparameters that v1 had fixed or sampled per arm)", "group_T"), ("D (r2 generated new data for every final seed)", "group_D")):
    ins = lambda r, key=key: r["experiment"] in P[key]
    a = [r["v1_class"] != r["r2_class"] for r in rows if ins(r)]; b = [r["v1_class"] != r["r2_class"] for r in rows if not ins(r)]
    tab = [[sum(a), len(a) - sum(a)], [sum(b), len(b) - sum(b)]]
    p = stats.fisher_exact(tab)[1]
    res[key] = dict(changed_in=sum(a), n_in=len(a), changed_out=sum(b), n_out=len(b), fisher_p=float(p))
    L.append(f"\nGroup {g}: {sum(a)} of {len(a)} changed inside, {sum(b)} of {len(b)} outside (Fisher exact p = {p:.3f}, descriptive: units of one experiment are not independent, and the changes were made together in r2)")
L += ["", "Changed comparisons", "", "| Experiment | comparison | v1 | r2 |", "|---|---|---|---|"]
for r in rows:
    if r["v1_class"] != r["r2_class"]:
        L.append(f"| {r['experiment']} | {r['unit']} | {r['v1_class']} ({r['v1_effect']}) | {r['r2_class']} ({r['r2_effect']}) |")
(ROOT / "results").mkdir(exist_ok=True)
(ROOT / "results" / "summary.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
(ROOT / "results" / "summary.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
