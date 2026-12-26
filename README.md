# E000088 — How often did the version-1 protocol give a different verdict class than the stricter r2 protocol

<!-- BEGIN:index-row (copied from the index of the experimentsAI project) -->
This repository is one experiment of the [experimentsAI](https://github.com/TheVini/experimentsAI-core-public) project; its entry in the project index:

| Field | Value |
|---|---|
| Experiment | E000088 |
| Techniques | replication, verdict classes, cluster bootstrap, meta-analysis of own experiments, tuning protocol |
| References | [1], [2], [3] |
| Pros / cons | + Counts for the first time how many verdicts of the repository's own twelve reruns changed class (13 of 71, 18.3%), and shows that the change is mostly a weakening: 10 of 47 v1 differences are no longer differences in r2, none reverses direction, and 18 of 19 v1 equivalences persist; Every unit is listed row by row with its v1 and r2 finding ids and effects (inputs/units.csv), the rule and script were committed before they were run, and the interval is a bootstrap over experiments, so the dependence between units of one experiment is respected; Gives a usable reading rule for the earlier experiments: an equivalence verdict is far more stable (1 of 19 changed) than a difference verdict (10 of 47) / − The coding is by the author, after reading all registered findings and with the share already visible, so the primary hypothesis test is not blind; the split of multi-task findings into units is a choice that changes the share; Twelve experiments give a wide interval ([9.7%, 27.8%] contains the 25% threshold), the selection is of reruns that looked fragile, and all protocol weaknesses were changed together in r2, so no cause can be attributed; Verdict classes are coarse and thresholded by the source experiments' own margins and Holm corrections; a small change in a p-value can change the class, and r2 has no second rerun to estimate sampling noise |
| Potential benefits | Gives a quantitative basis for reading the repository's version-1 verdicts: equivalences can be trusted more than differences, and about one verdict in five should be expected to weaken under a stricter protocol |
| Processing time | 00:00:00 |
| Conclusion | H1 is inconclusive: 13 of 71 comparisons stated in both the version-1 and the r2 findings of 12 experiments change verdict class (18.3%; 95% bootstrap interval over experiments [9.7%, 27.8%]), so the expected share of at least one in four is neither supported nor refuted. The changes are one-directional in an important sense: of the 47 v1 differences, 10 (21.3%, interval [11.9%, 36.8%]) are not differences in r2 (5 became inconclusive-from-first, 3 inconclusive-from-second, 1 equivalent-from-first and 1 equivalent-from-second), none reverses direction, and only 1 of 19 v1 equivalences changes class (5.3%, [0.0%, 18.2%]); the single sign reversal is the Muon effect on the ternary CNN (equivalent at -0.59 pp in v1, +0.89 pp not equivalent in r2). Experiments with most changes: E000011 (2 of 3), E000018 (3 of 7), E000006 and E000008 (1 of 3 each). Descriptive groups: 7 of 25 comparisons changed in experiments where r2 tuned previously fixed constants against 6 of 46 elsewhere (Fisher p = 0.197), and 9 of 47 in experiments with new data per seed against 4 of 24 (p = 1.0); since all weaknesses changed together, attribution is not identifiable. Caveat: the classes are my own reading of registered findings, coded before this plan was committed and with the share already visible to me, so the primary test is not blind. |
| Concluded on | 2026-12-25 |
| Fields that may benefit | methodology, replication |
| Relevance at conclusion | 1.73 |
| Relevance at last commit | 1.73 |
| DOI (Zenodo) | [10.5281/zenodo.25644030](https://doi.org/10.5281/zenodo.25644030) (all versions); v1.0.0: [10.5281/zenodo.25644031](https://doi.org/10.5281/zenodo.25644031) |
| Hugging Face dataset | [Vigomba/experimentsAI-E000088](https://huggingface.co/datasets/Vigomba/experimentsAI-E000088) |
<!-- END:index-row -->

Author: Vinicius Gomes de Barros ([ORCID 0009-0008-5124-9603](https://orcid.org/0009-0008-5124-9603), [LinkedIn](https://www.linkedin.com/in/vinicius-g-9364885a/)).

Browse all published experiments on the Hugging Face Space: [Vigomba/experimentsAI](https://huggingface.co/spaces/Vigomba/experimentsAI).

Status: **concluded** · Concluded on: 2026-12-25 · ERS at conclusion: 1.73 · ERS at last commit: 1.73 · Total processing time: 00:00:18 (wall time of the analysis; no training) · New experiment (queue of 2026-12-25) · CPU-only tabulation of registered findings · Plan pre-registered by commit `77be72f` (pushed to `origin/exp/E000088` before the analysis script was run).

## 1. Intention and hypothesis

Twelve version-1 experiments (E000006, 008, 011, 012, 013, 014, 018, 019, 020, 025, 026, 027) were rerun as r2 with a stricter protocol (independent tuning draws per arm, three tuning seeds, arm-specific constants tuned, and for the regression and forecasting tasks new data for every final seed). Several headline results changed (Muon on ternary reversed sign, the deep-reservoir win vanished, the KAN-versus-MLP gap shrank). How many of the v1 verdicts changed overall was never counted. Published critiques show that weakly tuned baselines inflate claims [1] and that rankings depend on the tuning budget [2]; this experiment counts the effect in our own data.

- **Unit:** a comparison stated in both the v1 findings and the r2 findings of the same experiment (for example "Wav-KAN against MLP on gauss"), 71 units from 12 experiments, in `inputs/units.csv` (hand coding, `scripts/build_units.py`, columns v1 and r2 finding ids, class and the effect as written).
- **Class:** the experiment's own verdict: `first` or `second` (the first- or second-named arm is better by the experiment's rule), `equiv` (equivalent within the stated margin) or `inconc` (neither a difference nor an equivalence shown). A unit **changes** if its class differs between v1 and r2.
- **H1 (primary):** at least one in four units changes class (share >= 0.25); 95% bootstrap interval over experiments (12 clusters, 20 000 resamples). Supported if the lower limit >= 0.25, refuted if the upper limit < 0.25, otherwise inconclusive (`configs/analysis.yaml`).
- **Exploratory (no correction):** the transition matrix v1 to r2; the share of v1 differences that are not differences in r2; the share of v1 equivalences that persist; shares by experiment; two descriptive groups, T (r2 tuned hyperparameters that v1 had fixed or sampled per arm: E000006, E000008, E000011, E000026) and D (r2 generated new data for every final seed: E000012, E000018, E000019, E000026, E000027) compared with Fisher's exact test.
- **Expectation written in the queue (before I coded anything):** at least one in four verdicts changes. **Disclosure that limits this pre-registration:** I coded the 71 units after reading the registered findings of all 24 experiments, and the table was written before this plan was committed, so the share was already visible to me (13 of 71 in the build script output, which I read before committing). The analysis script, the threshold and the verdict rule were fixed before the script was run, but the primary result is not a blind prediction; the value of the experiment is the counting, the transition matrix and the exploratory groups, not the hypothesis test.
- **Causal attribution is not identifiable:** all weaknesses (fixed constants, shared tuning draw, one data draw, few tuning seeds) were changed together in each r2, so which weakness accounts for a change cannot be tested; groups T and D are descriptive and overlap (E000026 is in both).
- **Literature (two real searches, 2026-12-25):** a 2026 ACL study reruns three linguistic experiments under controlled hyperparameter variation and finds that some conclusions and rankings can reverse; a recommender-systems study found that 6 of 7 neural methods did not consistently beat tuned simple baselines [3]; budget dependence of conclusions is documented [2]; [1] (untuned baselines inflate optimizer claims) is cited from the queue, not re-read; no count of how many verdicts of one's own earlier protocol changed under a stricter one was found.

## 2. Methodology

`scripts/analyze.py` (numpy, scipy, pyyaml; no GPU, no download), seed 20261288. Classes are copied from the registered findings (`experiment.yaml` of each source experiment); no number is recomputed. Pairs are not matched by an algorithm but by my reading of which comparison each finding states in both versions; rows are listed in `inputs/units.csv` so every coding can be audited.

```bash
cd experiments/E000088-v1-vs-r2-verdict-changes
uv sync --frozen && bash scripts/reproduce.sh
```

Environment: Windows 11 26H2 (build 26300.10253); WSL2 2.4.11.0, kernel 5.15.167.4-microsoft-standard-WSL2; Ubuntu 24.04.1 LTS; uv 0.14.0; Python 3.12 (managed); numpy, scipy and pyyaml as in `uv.lock`; CPU only.

## 3. Results

Numbers from `scripts/analyze.py` (`results/summary.md`). The classes are my coding of the registered findings (see 3.4); the run itself is a tabulation.

### 3.1 Primary

13 of 71 comparisons change class (**18.3%**; 95% bootstrap interval over the 12 experiments [9.7%, 27.8%]). The threshold of 25% lies inside the interval: **H1 is inconclusive** (neither supported nor refuted). The expectation in the queue (at least one in four) is therefore not confirmed; the point estimate is lower.

### 3.2 Transitions (rows v1, columns r2)

| v1 \ r2 | first | second | equiv | inconc |
|---|---|---|---|---|
| first | 20 | 0 | 1 | 5 |
| second | 0 | 17 | 1 | 3 |
| equiv | 1 | 0 | 18 | 0 |
| inconc | 0 | 0 | 2 | 3 |

Only comparisons that were differences in v1 weaken: 20 of 26 `first` stay `first` (5 become inconclusive, 1 equivalent) and 17 of 21 `second` stay `second` (3 inconclusive, 1 equivalent); no comparison reverses direction. Equivalence is the most persistent class: 18 of 19 v1 equivalences remain (1 becomes `first`, the ternary Muon case, where the point estimate also changes sign).

### 3.3 By experiment, groups and changed comparisons (exploratory, uncorrected)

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

- Group T (r2 tuned previously fixed or per-arm sampled constants: E000006, 008, 011, 026): 7 of 25 changed inside against 6 of 46 outside (Fisher p = 0.197).
- Group D (new data for every final seed: E000012, 018, 019, 026, 027): 9 of 47 inside against 4 of 24 outside (p = 1.0).
- Both groups overlap (E000026) and the weaknesses changed together, so neither is a test of a cause.

Changed comparisons (13):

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

#### Exploratory and unexpected findings
- Of the 47 v1 differences, 10 (21.3%, [11.9%, 36.8%]) are not differences in r2 and none reverses; the pattern is a weakening toward inconclusive, not a flip.
- Of the 5 v1 inconclusive comparisons, 2 became equivalent in r2 (E000012 diabetes 5k and E000026 Wav-KAN diabetes): a longer, better-tuned run supported equivalence where v1 could not.
- E000013, E000014, E000019, E000020 and E000025 (24 comparisons) show no change at all; E000011 (2 of 3) and E000018 (3 of 7) show the most.

### 3.4 Threats to validity (design, written before the analysis)
- **What the seeds vary.** No model is trained here: the resampling seed varies which experiments enter each bootstrap resample, and the tuning seeds (initialization) and data splits of the source experiments are fixed inside each experiment, so intervals describe the choice of experiments, not new initializations or new data splits.
- **Coding by the author, not blind.** The classes are my reading of verdicts that I helped produce; I read all findings before coding; the unit list and the granularity (how a multi-task finding is split into units) are my choices, and a different split would change the share. The coding is published row by row.
- **Units are not independent.** Units of one experiment share arms, tuning and data; the bootstrap over 12 experiments accounts for that, but twelve clusters give wide intervals.
- **Verdict classes are coarse and thresholded.** A change from p = 0.045 to p = 0.06 is counted as a changed class; the share is sensitive to the margins of the original experiments (+-1 pp, 10%, 5 pp) and to Holm correction inside each.
- **Tuning draws.** v1 and r2 differ in the independent draws of tuning trials, in the tuning seeds and often in constants and data; a change can come from sampling noise in either version, not only from the protocol, and r2 itself has no second rerun to estimate that noise.
- **Selection of experiments.** Only the 12 pairs that were rerun, chosen because their v1 verdicts looked fragile or important; the share may not describe the other v1 experiments.
- **Pre-registration.** Script, threshold and rule are committed before the first run, but the table was coded first and its summary was already seen (disclosed above).
- **Scope.** One author, one framework, one repository; no classification beyond CIFAR-10/100, no language model beyond a character GPT, no outside replication.
- **Results-time caveats.** The primary test is inconclusive and not blind; 13 changed units are few, and two units in E000026 and one in E000012 turn on a p-value crossing 0.05 or a CI edge; counting units differently (for example one unit per experiment finding) would give another share.

### 3.5 Findings registered
- **F-158 (mixed):** 13 of 71 comparisons (18.3%, [9.7%, 27.8%]) change class; the expectation of at least one in four is inconclusive.
- **F-159 (positive):** 10 of 47 v1 differences weaken, none reverses, 18 of 19 equivalences persist.
- **F-160 (null):** exploratory groups T (7 of 25 against 6 of 46, p = 0.197) and D (9 of 47 against 4 of 24, p = 1.0) show no group effect, and the weaknesses cannot be separated.

## 4. Paper draft

**Abstract.** How often do conclusions of weakly tuned experiments change under a stricter protocol is rarely counted. We tabulated 71 comparisons that appear in both the version-1 and the r2 findings of 12 of our own experiments (independent tuning draws, three tuning seeds, tuned arm-specific constants and, for regression and forecasting, new data for each final seed in r2) and classified each as first arm better, second better, equivalent or inconclusive. 13 of 71 (18.3%, 95% bootstrap interval over experiments [9.7%, 27.8%]) change class, so the hypothesis of at least one in four is inconclusive. Of 47 v1 differences, 10 are no longer differences in r2 and none reverses direction; 1 of 19 equivalences changes. Classes were coded by the authors after reading the findings, so the test is not blind, and the protocol changes cannot be separated.

**Discussion.** Re-running twelve experiments under a stricter protocol changed the class of 13 of 71 shared comparisons, a share whose interval contains the one in four we expected. The changes are mostly a weakening of earlier differences (10 of 47) and never a reversal of direction, while earlier equivalences are almost all kept (18 of 19), so a v1 equivalence deserves more trust than a v1 difference. The coding is mine and was done with the share in view, the 12 experiments are the reruns that seemed fragile, and the protocol changes cannot be separated, so the numbers describe this repository only.

**Conclusion.** Between v1 and r2, 18.3% of comparisons (interval [9.7%, 27.8%]) change verdict class, differences weaken without reversing, and equivalences persist; the one-in-four expectation is not confirmed.

## 5. Relevance score

Both dates: 2026-12-25. Scored from scratch for this experiment against the rubric anchors, re-read before scoring (N: "known method on a new dataset" = 1 and "combination not found in a documented literature search" = 3; counting the verdict changes of one's own reruns found no direct precedent, but it is a tabulation of own data around a known concern, scored 1.5; E: anchor 3 is |d| >= 0.5 and p < 0.05, anchor 1 is p >= 0.05; the primary interval contains its threshold and the coding is not blind, scored 1.5; A: "gain only in a narrow toy setting" = 1, a reading rule for own verdicts, scored 1.0; C: "niche topic" = 1 and "active topic" = 3, scored 2.5). Hand computation: 0.25·1.5 + 0.25·1.5 + 0.15·3.0 + 0.10·1.25 + 0.15·1.0 + 0.10·2.5 = 0.375 + 0.375 + 0.450 + 0.125 + 0.150 + 0.250 = 1.725. ERS = **1.73** (rounded half-up; N 1.5, E 1.5, R 3.0, T 1.25, A 1.0, C 2.5).

| Criterion | Score | Justification |
|---|---|---|
| N novelty | 1.5 | The 2026-12-25 searches (snippet-level) found a 2026 ACL study that reruns three linguistic experiments under varied hyperparameters and sees some conclusions and rankings reverse, a recommender-systems study in which 6 of 7 neural methods did not consistently beat tuned simple baselines (1905.01395), and the 2019 budget-dependence report (1909.03004), and no count of how many verdict classes of one's own earlier protocol change under a stricter rerun: a tabulation of own data around a known concern. |
| E evidence | 1.5 | 71 comparisons from 12 experiments; the share that changes class is 18.3% with a bootstrap interval of [9.7%, 27.8%] that contains the 25% threshold, so the primary test is inconclusive; the secondary shares (21.3% of v1 differences, 5.3% of v1 equivalences) rest on a hand coding by the author who had already seen the share, with no seeds or effect size. |
| R reproducibility | 3.0 | Pinned uv.lock, committed code and a committed row-by-row table, plan pushed before the analysis script was run (commit 77be72f); one-command script, 18 s on one CPU; no download; 00:00:18 of processing time; the coding itself was done by hand and not by a script from the source files; no clean-clone run and no third-party reproduction. |
| T readiness | TRL 3 (T = 1.25) | TRL 3: laboratory tabulation of this repository's own registered findings; no application. |
| A applicability | 1.0 | Practical gain: a usable reading rule for the repository's version-1 verdicts, since an equivalence is much more stable (1 of 19 changed) than a difference (10 of 47 weakened) and about one verdict in five changes class under a stricter protocol; the result improves no model, only how earlier conclusions are read. |
| C timeliness | 2.5 | Replication and tuning fairness are active topics (the 2026 benchmark critiques in the searches), though counting one's own verdict changes is a niche application. |

Search queries: "replication stricter hyperparameter tuning protocol reverses earlier machine learning conclusions weak baselines how many claims change"; "reproducibility of deep learning comparisons rerun with untuned versus tuned baselines proportion of reversed results".

<!-- BEGIN:ers-validation (generated by tools/validate_ers.py) -->

### 5.1 ERS validation: WARN

`tools/validate_ers.py` run on 2026-12-25: recomputes the ERS, checks that each justification cites this experiment's own evidence, and compares the six sub-scores with the previous 5 experiments to detect carried-over scores.

| Experiment | N | E | R | TRL | T | A | C | ERS (conclusion) |
|---|---|---|---|---|---|---|---|---|
| E000043 | 3.0 | 3.5 | 3.0 | 3 | 1.25 | 1.5 | 3.0 | 2.73 |
| E000051 | 2.0 | 3.5 | 3.0 | 3 | 1.25 | 1.0 | 2.5 | 2.35 |
| E000052 | 1.0 | 3.5 | 3.0 | 3 | 1.25 | 1.0 | 3.0 | 2.15 |
| E000057 | 2.0 | 4.0 | 3.0 | 3 | 1.25 | 1.5 | 3.0 | 2.60 |
| E000061 | 2.0 | 2.5 | 3.0 | 3 | 1.25 | 1.0 | 4.0 | 2.25 |
| **E000088 (this)** | 1.5 | 1.5 | 3.0 | 3 | 1.25 | 1.0 | 2.5 | 1.73 |

- WARN: R: sentence identical to E000043: "no clean-clone run and no third-party reproduction...."  [+2 more previous experiments]

<!-- END:ers-validation -->

## 6. References
1. Wen et al. (2025), Fantastic pretraining optimizers and where to find them (arXiv:2509.02046).
2. Sivaprasad et al. (2020), Optimizer Benchmarking Needs to Account for Hyperparameter Tuning (arXiv:1910.11758).
3. Ferrari Dacrema et al. (2019), On the Difficulty of Evaluating Baselines: A Study on Recommender Systems (arXiv:1905.01395), found in the 2026-12-25 search.
4. The 12 version-1 experiments and their r2 reruns (this repository).
