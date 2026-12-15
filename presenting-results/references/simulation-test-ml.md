# Simulation Studies, Software Tests and Benchmarks, and ML/LLM Evals

Read the section that matches the work being reported. The simulation section follows Morris, White & Crowther (2019). The eval section follows Miller (2024) and Lones (2021–2024). The software test and benchmark section is standard engineering practice. It is not drawn from the source list, so apply it with judgment.

## Contents
1. Simulation studies
2. Software test results
3. Performance benchmarks
4. ML and LLM evals

---

## 1. Simulation studies

A simulation study is an experiment. Report it like one.

**Use ADEMP to structure the "how it was measured" part.** Compress each element to a phrase in the brief and keep the full detail in backup:
- **A**ims: what question the simulation answers. Examples: is a method unbiased, does it beat an alternative, does it break under a given condition.
- **D**ata-generating mechanisms: the scenarios, parameter values, sample sizes, and why these.
- **E**stimands or targets: the true quantity each method is trying to recover.
- **M**ethods: the methods compared, including the obvious competitor.
- **P**erformance measures: bias, empirical SE, RMSE, coverage, power or type I error, convergence rate.

**Report Monte Carlo SE (MCSE) for every performance measure.** A different set of random numbers gives different results. This uncertainty from using a finite number of reps belongs next to each estimate. With n_sim reps:

| Performance measure | Estimate | MCSE |
|---|---|---|
| Bias | mean(θ̂ᵢ) − θ | EmpSE / √n_sim |
| Empirical SE | SD of θ̂ᵢ | EmpSE / √(2(n_sim − 1)) |
| Coverage (or power, or rejection rate) | proportion p of reps where the CI covers θ (or the test rejects) | √(p(1 − p) / n_sim) |

For example, coverage of 0.912 from 500 reps has an MCSE of about 0.013. That is clearly below 0.95, but it can't be distinguished from 0.93. Choose n_sim so that the MCSE of the key measure is small relative to the differences you care about, and say how you chose it.

**Further rules:**
- **Report failures.** Count reps that failed to converge, errored, or produced degenerate estimates, for each method and scenario. Say how they were handled. Silently dropping failures biases the comparison toward the fragile method.
- **Put methods side by side** within each scenario in tables and plots. The reader's question is almost always comparative. Show scenarios on a shared axis so trends across conditions are visible.
- **Lead with the scenario that answers the question.** Typically this is the realistic case or the case where methods differ. Summarize the rest in one line ("same ordering at ρ = 0 and 0.3; both fail at 0.9").
- **Don't generalize beyond the scenarios simulated.** "Unbiased at n ≥ 200 under normal errors" is a claim. "Unbiased" is not.
- **Make it reproducible.** Mention, in backup, that seeds, code, and the dataset of estimates are saved, with paths.

## 2. Software test results

- **Give counts with denominators**, and say which denominator. Write "309/312 executed tests pass; 3 skipped (platform-specific, also skipped on main)." Writing only "3 failures" hides the scale. Writing "99% pass" hides the count.
- **Group failures by cause, not by test name.** For example: "All 3 failures involve files starting with a byte-order mark (BOM)." Quote the single decisive assertion or error line, not the traceback. Put full logs in a file and give the path.
- **Separate new failures from pre-existing ones.** Compare against the base branch or the last green run. "No new failures; 2 known-flaky tests failed, as they do on main" is a different message from "2 failures".
- **Report flakiness as a rate.** Rerun suspected flaky tests k times and report failures/k. One pass after one failure proves nothing.
- **Say what the tests do and don't exercise** when the claim depends on it. "All tests pass" says nothing about a code path no test covers. If you added tests, say what they check.
- **State the verdict.** Is it ready to merge, blocked on a named issue, or does it need a decision? This is the "outcome status" for code.

## 3. Performance benchmarks

- **Repeat runs and report the spread.** Run time is noisy and usually right-skewed. Report the median with IQR (or mean with CI) over n runs, and name n. A single timing is an anecdote.
- **Establish a noise floor.** Run the same code against itself (an A/A comparison), or use the run-to-run variation. Compare any claimed speedup to it. A 2% speedup inside ±3% noise is "no measurable change".
- **Interleave or pair runs** (A, B, A, B...) on the same machine and state. Report the paired difference and its interval. This cancels drift from thermal state, caching, or background load.
- **Describe the environment briefly**: hardware, relevant versions, warm-up, input size or corpus. Put more in backup.
- **Report relative and absolute change together.** Write "−0.48 s per pass (−21%)". Relative change alone hides whether the absolute change matters.
- **Say whether the benchmark represents real workloads.** A micro-benchmark win may not carry over to end-to-end performance. If you only measured the micro-benchmark, say so.

## 4. ML and LLM evals

**Show the raw ingredients.** These are the prompt or task format (truncated in the brief, full in backup), the metric and which direction is better, n, and a few real example outputs. Experts critique experiments through these, and looking at real outputs guards against fooling yourself with an abstract metric.

**Standard error for a score:**
- For a mean over independent items, SE = SD/√n. For a proportion p, a quick heuristic is SE ≈ √(p(1 − p)/n), with 95% CI ≈ ±1.96·SE.
- This is a heuristic. It ignores variance from seeds, prompt wording, and sampling. Say which sources of variance your interval includes.
- Report the mean with the SE in parentheses, plus n.

**Clustered items.** When items come in groups, such as several questions per passage, several turns per conversation, or several cases per source file, cluster the SEs on the group. Clustered SEs on popular evals have exceeded naive ones by more than 3×. Ignoring clustering produces false "wins".

**Resampling noise.** For non-deterministic generation, especially with chain-of-thought, sample several answers per item and average within the item before computing the SE. This reduces within-item noise.

**Comparing models.**
- Report the **paired** difference on the shared items: the mean difference, its SE, a 95% CI, and the correlation between the two models' per-item scores.
- Higher correlation gives a tighter paired comparison. Correlations of 0.3–0.7 between frontier models are typical, so pairing is close to free precision.
- Don't compare two headline numbers that each have their own error bar.

**Power.** Before running a comparison, check whether the eval has enough items to detect the difference you care about. An underpowered eval can't support "no difference". It can only say "difference smaller than about X not ruled out".

**Lones's pitfalls that change what you can claim:**
- **Leakage.** Any information from the test set that reached training, tuning, feature selection, scaling, or augmentation invalidates the test score. Say how you prevented it.
- **Test-set reuse.** If several models or configurations were picked using the same test set, the winner's score is optimistic. Use a validation set for selection. For the final model, report a held-out score that was used once.
- **Community benchmarks.** These are reused by everyone, so small gains on them are weak evidence.
- **Fair comparison.** Use the same splits, the same tuning budget, and the same metric definitions for every method. If the baseline wasn't tuned, say so, because this is the most common reason for an inflated win.
- **Imbalanced classes.** Here accuracy misleads. Report a metric that is robust to imbalance (F1, Matthews correlation, Cohen's κ) along with accuracy. Say *which* F-score and *which* AUC (ROC or precision-recall) you mean.
- **Several views of performance.** Report several metrics or datasets where it matters. ML results are usually trade-offs, and one number rarely tells the whole story.
- **Generalization.** Good results on one dataset don't establish performance on others. Name the distribution the result applies to.
- **Look at the model.** Where feasible, report something about *what* the model learned, not only its score.
