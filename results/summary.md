71 shared comparisons from 12 experiments (v1 against its r2 rerun); class = the experiment's own verdict: first / second arm better, equivalent, inconclusive

**Primary:** 13 of 71 comparisons change class (18.3%; 95% bootstrap interval over experiments [9.7%, 27.8%]); threshold 25%: H1 **inconclusive**

Transitions (rows v1, columns r2)

| v1 \ r2 | first | second | equiv | inconc |
|---|---|---|---|---|
| first | 20 | 0 | 1 | 5 |
| second | 0 | 17 | 1 | 3 |
| equiv | 1 | 0 | 18 | 0 |
| inconc | 0 | 0 | 2 | 3 |

Exploratory (uncorrected)

- v1 'difference' (first or second): changed class: 10 of 47 (21.3%; interval [11.9%, 36.8%])
- v1 'equivalent': changed class: 1 of 19 (5.3%; interval [0.0%, 18.2%])
- v1 'inconclusive': changed class: 2 of 5 (40.0%; interval [0.0%, 100.0%])
- v1 differences that are not differences in r2 (equivalent or inconclusive): 10 of 47; v1 differences that reverse direction: 0

By experiment

| Experiment | comparisons | changed | share |
|---|---|---|---|
| E000006 | 3 | 1 | 33% |
| E000008 | 3 | 1 | 33% |
| E000011 | 3 | 2 | 67% |
| E000012 | 9 | 2 | 22% |
| E000013 | 5 | 0 | 0% |
| E000014 | 3 | 0 | 0% |
| E000018 | 7 | 3 | 43% |
| E000019 | 6 | 0 | 0% |
| E000020 | 4 | 0 | 0% |
| E000025 | 3 | 0 | 0% |
| E000026 | 16 | 3 | 19% |
| E000027 | 9 | 1 | 11% |

Group T (r2 tuned hyperparameters that v1 had fixed or sampled per arm): 7 of 25 changed inside, 6 of 46 outside (Fisher exact p = 0.197, descriptive: units of one experiment are not independent, and the changes were made together in r2)

Group D (r2 generated new data for every final seed): 9 of 47 changed inside, 4 of 24 outside (Fisher exact p = 1.000, descriptive: units of one experiment are not independent, and the changes were made together in r2)

Changed comparisons

| Experiment | comparison | v1 | r2 |
|---|---|---|---|
| E000006 | clipped Poincare MLR head vs Euclidean head | second (-3.59 pp) | equiv (-0.44 pp, TOST +-1 pp) |
| E000008 | ReZero vs LayerNorm | second (+0.112 nats/char, Holm 5e-5) | inconc (+0.056 nats/char, Holm 0.27) |
| E000011 | Muon vs AdamW, Wav-KAN head CNN | first (+1.18 pp) | equiv (+0.42 pp, equivalent within 1 pp) |
| E000011 | Muon vs AdamW, ternary CNN | equiv (-0.59 pp) | first (+0.89 pp, not equivalent, sign reversed) |
| E000012 | Wav-KAN vs MLP, coulomb 18k | second (ratio 1.74) | inconc (ratio 0.95 [0.80, 1.13]) |
| E000012 | Wav-KAN vs MLP, diabetes 5k | inconc (ratio 1.06 [1.00, 1.13]) | equiv (ratio 0.99 [0.94, 1.06]) |
| E000018 | deep ESN vs GRU, Mackey-Glass | first (ratio 0.60) | inconc (ratio 0.87 [0.53, 1.43]) |
| E000018 | deep vs single reservoir, Lorenz | first (ratio 0.82) | inconc (ratio 0.93, Holm 0.076) |
| E000018 | deep vs single reservoir, NARMA-10 | second (ratio 1.14, Holm 0.043) | inconc (ratio 0.98 [0.75, 1.29]) |
| E000026 | Muon vs AdamW, Wav-KAN, diabetes | inconc (ratio 0.93, Holm 0.072) | equiv (ratio 0.99) |
| E000026 | Muon vs AdamW, MLP, relmom | first (-47% error) | inconc (ratio 0.89) |
| E000026 | Muon vs AdamW, MLP, planck | first (-77% error) | inconc (ratio 0.89) |
| E000027 | Wav-KAN vs log-domain, additive formula (r2: ratio 0.85) | first (0.24-0.53x) | inconc (ratio 0.85 [0.69, 1.04], Holm 0.097) |
