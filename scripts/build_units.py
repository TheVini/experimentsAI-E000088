"""Writes inputs/units.csv: one row per comparison that is stated in BOTH the version-1 and the r2 findings of the same experiment,
coded by hand (by the author of this experiment) from the registered findings' own verdict wording and numbers.
Classes (first = the first-named arm of 'comparison' has the lower error / higher accuracy, the verdict of the experiment's own rule):
first | second | equiv (equivalent within the stated margin) | inconc (no difference and no equivalence shown).
The coding was done after reading all 24 findings sets; it is therefore a record of the author's reading, not a blind coding (see README 3.4)."""
import csv
from pathlib import Path
R = []
def add(e, unit, v1, v1e, v1id, r2, r2e, r2id):
    R.append([e, unit, v1id, v1, v1e, r2id, r2, r2e])
# E000006 Poincare head, CIFAR-100
add("E000006","clipped Poincare MLR head vs Euclidean head","second","-3.59 pp","F-016","equiv","-0.44 pp, TOST +-1 pp","F-101")
add("E000006","unclipped hyperbolic head vs Euclidean head","second","-9.17 pp","F-017","second","-1.11 pp, not equivalent","F-102")
add("E000006","wider Euclidean head vs Euclidean baseline","equiv","+0.07 pp","F-018","equiv","-0.23 pp","F-103")
# E000008 norm-free
add("E000008","Dynamic Tanh vs LayerNorm","second","+0.916 nats/char loss","F-021","second","+0.229 nats/char","F-090")
add("E000008","ReZero vs LayerNorm","second","+0.112 nats/char, Holm 5e-5","F-022","inconc","+0.056 nats/char, Holm 0.27","F-092")
add("E000008","fixed scaled residual vs LayerNorm","inconc","+0.004 nats/char","F-023","inconc","+0.037 nats/char","F-091")
# E000011 Muon x KAN x ternary
add("E000011","Muon vs AdamW, Wav-KAN head CNN","first","+1.18 pp","F-029","equiv","+0.42 pp, equivalent within 1 pp","F-081")
add("E000011","Muon vs AdamW, dense head CNN","equiv","+0.51 pp","F-030","equiv","+0.21 pp","F-081 conclusion")
add("E000011","Muon vs AdamW, ternary CNN","equiv","-0.59 pp","F-031","first","+0.89 pp, not equivalent, sign reversed","F-082")
# E000012 Wav-KAN regression (first = Wav-KAN)
add("E000012","Wav-KAN vs MLP, gauss","first","ratio 0.21","F-032","first","ratio 0.25","F-104")
add("E000012","Wav-KAN vs MLP, relmom","first","ratio 0.36","F-032","first","ratio 0.47","F-104")
add("E000012","Wav-KAN vs MLP, planck","first","ratio 0.70","F-032","first","ratio 0.45","F-104")
add("E000012","Wav-KAN vs MLP, coulomb 4.5k","second","ratio 1.31","F-033","second","ratio 1.69","F-105")
add("E000012","Wav-KAN vs MLP, coulomb 18k","second","ratio 1.74","F-033","inconc","ratio 0.95 [0.80, 1.13]","F-105")
add("E000012","Wav-KAN vs MLP, california 4.8k","equiv","ratio 0.94","F-034","equiv","ratio 0.95","F-106")
add("E000012","Wav-KAN vs MLP, california 18k","equiv","ratio 0.97","F-034","equiv","ratio 0.97","F-106")
add("E000012","Wav-KAN vs MLP, diabetes 5k","inconc","ratio 1.06 [1.00, 1.13]","F-034","equiv","ratio 0.99 [0.94, 1.06]","F-106")
add("E000012","Wav-KAN vs MLP, diabetes 18k","first","ratio 0.88","F-034","first","ratio 0.86","F-106")
# E000013 ternary WHT head
add("E000013","ternary vs fp diagonals, one transform","equiv","-0.48 pp","F-035","equiv","-0.68 pp","F-098")
add("E000013","ternary vs fp diagonals, two transforms","equiv","-0.35 pp","F-035","equiv","-0.09 pp","F-098")
add("E000013","ternary WHT head vs ternary dense head","equiv","-0.73 pp","F-036","equiv","-0.54 pp","F-099")
add("E000013","ternary WHT (one transform) vs fp dense head","second","-1.41 pp, beyond margin","F-037","second","-1.49 pp","F-100")
add("E000013","ternary WHT (two transforms) vs fp dense head","second","-1.21 pp","F-037","second","-1.25 pp","F-100")
# E000014 max-plus branch
add("E000014","max-plus branch vs dense head","equiv","-0.16 pp","F-038","equiv","-0.06 pp","F-107")
add("E000014","max-plus branch vs dense+dense head","equiv","-0.13 pp","F-038","equiv","+0.54 pp, equivalent within 1 pp","F-107")
add("E000014","second dense branch vs dense head","equiv","-0.03 pp","F-039","equiv","-0.60 pp, equivalent within 1 pp","F-108")
# E000018 deep reservoir vs GRU
add("E000018","deep ESN vs GRU, Mackey-Glass","first","ratio 0.60","F-046","inconc","ratio 0.87 [0.53, 1.43]","F-085")
add("E000018","deep ESN vs GRU, NARMA-10","second","ratio 3.63","F-046","second","ratio 4.10","F-084")
add("E000018","deep ESN vs GRU, Lorenz","second","ratio 2.74","F-046","second","ratio 3.58","F-084")
add("E000018","deep vs single reservoir, Mackey-Glass","first","ratio 0.37","F-047","first","ratio 0.39","F-086")
add("E000018","deep vs single reservoir, Lorenz","first","ratio 0.82","F-047","inconc","ratio 0.93, Holm 0.076","F-086")
add("E000018","deep vs single reservoir, NARMA-10","second","ratio 1.14, Holm 0.043","F-047","inconc","ratio 0.98 [0.75, 1.29]","F-086")
add("E000018","deep vs single reservoir, memory-30","equiv","same","F-047","equiv","equivalent","F-086")
# E000019 log-domain first layer vs MLP
for t,a,b in (("gauss","0.46","0.62"),("relmom","0.62","0.52"),("coulomb","0.64","0.78"),("planck","0.68","0.63")):
    add("E000019",f"log-domain layer vs MLP, {t}","first",f"ratio {a}","F-048","first",f"ratio {b}","F-087")
add("E000019","log-domain layer vs MLP, california","equiv","ratio 0.99","F-049","equiv","ratio 1.00","F-088")
add("E000019","log-domain layer vs MLP, diabetes","second","ratio 1.24","F-049","second","ratio 1.35","F-088")
# E000020 init
add("E000020","orthogonal vs He init, with BatchNorm","equiv","+0.56 pp","F-050","equiv","+0.23 pp","F-096")
add("E000020","Hadamard vs He init, with BatchNorm","equiv","+0.50 pp","F-050","equiv","+0.24 pp","F-096")
add("E000020","orthogonal vs He init, no BatchNorm","equiv","-0.35 pp","F-051","equiv","-0.29 pp","F-097")
add("E000020","Hadamard vs He init, no BatchNorm","equiv","-0.19 pp","F-051","equiv","+0.08 pp","F-097")
# E000025 delta context (original 24-constant design)
add("E000025","diff layout vs full re-reads, answer accuracy","first","+2.5 pp, 90% CI [0.0, 5.8]","F-062","first","+3.1 pp, positive in all four groups","F-110")
add("E000025","diff layout vs latest-only, answer accuracy (24 constants)","inconc","-0.8 to +1.7 pp","F-063","inconc","+1.0 pp [0.0, 2.3] and +0.4 pp","F-111")
add("E000025","'unchanged' marker vs full re-reads, accuracy","inconc","no gain","F-064","inconc","-0.8 to +0.4 pp","F-112")
# E000026 Muon x Wav-KAN regression
for t,a,b in (("gauss","ratio 1.20-1.43","ratio 1.47-2.55"),("relmom","ratio 1.20-1.43","ratio 1.47-2.55"),("coulomb","ratio 1.20-1.43","ratio 1.47-2.55"),("planck","ratio 1.20-1.43","ratio 1.47-2.55")):
    add("E000026",f"Muon vs AdamW, Wav-KAN, {t}","second",a,"F-065","second",b,"F-078")
add("E000026","Muon vs AdamW, Wav-KAN, california","equiv","ratio 1.01","F-065","equiv","ratio 1.00","F-078")
add("E000026","Muon vs AdamW, Wav-KAN, diabetes","inconc","ratio 0.93, Holm 0.072","F-065","equiv","ratio 0.99","F-078")
add("E000026","Muon vs AdamW, MLP, diabetes","first","-32% error","F-066","first","-26% error","F-079")
add("E000026","Muon vs AdamW, MLP, gauss","first","-72% error","F-066","first","-35% error","F-079")
add("E000026","Muon vs AdamW, MLP, relmom","first","-47% error","F-066","inconc","ratio 0.89","F-079")
add("E000026","Muon vs AdamW, MLP, planck","first","-77% error","F-066","inconc","ratio 0.89","F-079")
add("E000026","Muon vs AdamW, MLP, coulomb","second","+28% error","F-066","second","AdamW 2.6x better","F-079")
add("E000026","Muon vs AdamW, MLP, california","equiv","equivalent","F-066","equiv","equivalent","F-079")
for t in ("diabetes","gauss","coulomb","planck"):
    add("E000026",f"Wav-KAN vs MLP with Muon on both, {t}","second","MLP 1.19-3.73x lower error","F-067","second","MLP better (exploratory)","F-080")
# E000027 additive vs multiplicative (first = Wav-KAN for additive; first = log-domain for multiplicative and mixed)
add("E000027","Wav-KAN vs log-domain, additive formula (r2: ratio 0.70)","first","0.24-0.53x","F-068","first","ratio 0.70","F-093")
add("E000027","Wav-KAN vs log-domain, additive formula (r2: ratio 0.23)","first","0.24-0.53x","F-068","first","ratio 0.23","F-093")
add("E000027","Wav-KAN vs log-domain, additive formula (r2: ratio 0.85)","first","0.24-0.53x","F-068","inconc","ratio 0.85 [0.69, 1.04], Holm 0.097","F-093")
for i in (1,2,3):
    add("E000027",f"log-domain vs Wav-KAN, multiplicative formula {i}","first","0.36-0.72x","F-069","first","Wav-KAN/log ratio 2.60, 1.88, 2.62","F-094")
for i in (1,2,3):
    add("E000027",f"log-domain vs Wav-KAN, mixed formula {i}","first","0.43-0.83x","F-070","first","1.55, 1.37, 2.43 times lower","F-095")
out = Path(__file__).resolve().parents[1] / "inputs" / "units.csv"
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh); w.writerow(["experiment","unit","v1_finding","v1_class","v1_effect","r2_finding","r2_class","r2_effect"]); w.writerows(R)
print(len(R), "units,", sum(1 for r in R if r[3] != r[6]), "with a different class")
