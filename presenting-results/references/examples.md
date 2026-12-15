# Worked Examples

Each example shows a typical draft, a rewrite, and the reasons for the changes. The numbers are illustrative but internally consistent. Use the pattern, not the wording.

---

## Example 1: Code change with tests and a benchmark (agentic report)

**Before**
> All good! Ran pytest: 3 failed, 309 passed, 3 skipped in 41.2s. Benchmark shows parse_fast 1.83s vs parse 2.31s — huge speedup 🚀
> ```
> FAILED tests/test_parser.py::test_unicode_bom - AssertionError: assert '\ufeffid' == 'id'
> FAILED tests/test_parser.py::test_bom_header_detection - ...
> [60 more lines of traceback]
> ```

**After**
> **The new parser is about 21% faster on the benchmark corpus, but it mishandles files that start with a byte-order mark (BOM), so it isn't ready to merge.** Status: partly worked.
>
> - **Speed.** The median time per pass over the 2,000-file corpus fell from 2.31 s to 1.83 s. The paired difference is −0.48 s (95% CI −0.52 to −0.44) over 20 interleaved runs on the same machine. Running the old parser against itself varied by about ±0.05 s, so the gain is well above noise.
> - **Correctness.** 309/312 executed tests pass. All 3 failures share one cause: the BOM is kept as part of the first column name (`'\ufeffid'` instead of `'id'`). The 3 skipped tests are Windows-only and are also skipped on main.
>
> **Next:** strip the BOM before header parsing (small fix), then rerun tests and the benchmark. No decision needed from you.
>
> Backup: full test log at `logs/pytest_2026-11-23.txt`; per-run timings at `bench/timings.csv`.

**Why:**
- "All good!" contradicted the facts, so the headline now states both halves.
- Counts got a denominator.
- Three failures were grouped into one cause, and only the decisive line is quoted.
- "Huge speedup" became a paired difference with an interval and a noise floor.
- The traceback moved to a file.
- The status was made explicit.

---

## Example 2: Regression output for an advisor

**Before**
> Ran lm(yield ~ trt + soil_ph + block, data=d2). trtB: Estimate 0.412, Std. Error 0.150, t value 2.75, Pr(>|t|) 0.0071. Adjusted R-squared: 0.31. So treatment is significant! I also tried it without soil_ph and with a log transform, and with the 3 weird plots dropped.

**After**
> **Treatment B raised yield by about 0.41 t/ha (95% CI 0.11–0.71), about 8% of the control mean of 5.1 t/ha, after adjusting for soil pH and field block.** Status: worked.
>
> This is from 96 plots in 8 blocks, with 6 plots per treatment in each block (control and B). It was the prespecified primary analysis.
>
> **Does it depend on my choices?** Not much. The estimate stays between 0.37 and 0.44 t/ha without the soil-pH adjustment, on a log scale (7–9%), and with or without the 3 plots flagged for waterlogging. Those 3 plots are included in the headline because the exclusion rule wasn't set in advance.
>
> **How it could be wrong:** neighboring plots within a block may share drainage, so plots aren't fully independent. Block adjustment handles differences between blocks but not correlation within a block. A spatial model would test this. I'd estimate half a day.
>
> **Your call:** is the spatial check worth doing before the committee meeting, or should I note it as a limitation?

**Why:**
- The software call and output labels (`Pr(>|t|)`, `Std. Error`) were translated into an estimate with a CI.
- The coefficient was turned into a substantive quantity: a percent of the control mean.
- "Significant!" was replaced by magnitude.
- The sensitivity analyses were turned from a list of things tried into a robustness statement.
- The data-dependent exclusion was disclosed.
- The main threat was named, with a proposed check.
- The note ends with a decision.

---

## Example 3: Comparing two models on an eval

**Before**
> Model A gets 62.5% and Model B gets 58.0% on CodeEval-400, so A is better by 4.5 points. (A: ±2.4, B: ±2.5)

**After**
> **Model A scored 4.5 points higher than Model B, but the eval is too small to be sure the gap is real (95% CI −1.2 to +10.2 points).** Status: inconclusive.
>
> - Scores were 250/400 (62.5%) and 232/400 (58.0%) on the same 400 coding problems, scored as pass or fail on hidden unit tests.
> - The comparison is paired by problem, and the two models' per-problem results correlate at 0.5. SEs are clustered by source repository, because the 400 problems come from 80 repositories, 5 problems each. The clustered paired SE of the difference is 2.9 points. The two separate "±" values in the draft ignored both the pairing and the clustering.
>
> **What would settle it:** detecting a 4.5-point gap reliably (80% power) needs about 3× more problems, roughly 1,300 from 260 repositories.
>
> **Decision needed:** expand the eval, or treat the models as tied for now?

**Why:**
- Two unlabeled ± values were replaced with the uncertainty of the *difference*, paired and clustered.
- The verdict changed from "A is better" to "inconclusive", which is what the data support.
- Denominators and the scoring rule were added.
- A power estimate turns "we don't know" into a concrete next step.

---

## Example 4: Weekly advisor update (whole message)

> **This week: the bootstrap intervals fix last week's under-coverage. Coverage is now 94.6% against a 95% target.** Status: worked.
>
> *Recap:* last week the autocorrelation-aware estimator was nearly unbiased, but its 95% intervals covered only 91% of the time. We agreed I'd try a block bootstrap.
>
> *Result:* across 1,000 simulated datasets (autocorrelation 0.6, n = 200), block-bootstrap intervals covered the true effect in 94.6% of datasets (Monte Carlo SE 0.7%). The analytic intervals covered 91.0% (0.9%). Median interval width grew 9%, a modest cost. Bias is unchanged (−0.02, Monte Carlo SE 0.003). 14 of 1,000 bootstrap runs (1.4%) hit the iteration cap. I counted them as non-covering, which is the conservative choice.
>
> *Caveat:* I chose the block length (10) after trying 5, 10, and 20 on these same scenarios. Coverage at 5 and 20 was 93.1% and 94.2%. I'd like to confirm length 10 on fresh seeds before calling it settled.
>
> *Next:* (1) confirm on fresh seeds; (2) run the n = 50 scenario, where I expect trouble; (3) start the methods section.
> *Question for you:* is n = 50 worth including, or is it outside the range anyone would use this for?
>
> Backup: all scenarios and block lengths in `results/week12/`.

**Why it works:**
- The claim and the status come first.
- The recap is two sentences.
- The numbers carry Monte Carlo SEs and denominators.
- The cost of the fix (wider intervals) is reported along with its benefit.
- Failures were counted and handled conservatively, and the handling is stated.
- The data-dependent choice (block length) is disclosed, with a plan to confirm it.
- It ends with ordered next steps and one specific question.
