# Statistical Reporting Reference

Read this when a brief contains descriptive statistics, comparisons, tests, regression or other model output, multiple comparisons, or analytic choices that need disclosing. The rules come mainly from the SAMPL guidelines (Lang & Altman), the ASA p-value statement, Kass et al.'s "Ten Simple Rules", Cumming's estimation approach, Lakens on effect sizes, King/Tomz/Wittenberg on substantive interpretation, Gelman & Stern, and Gelman & Loken.

## Contents
1. Guiding principle
2. Describing data
3. Estimates, intervals, and p-values
4. Comparisons
5. Model output (regression, ANOVA, correlation)
6. Multiplicity and data-dependent analysis
7. Inventory of analytic decisions worth disclosing
8. Figures and tables

---

## 1. Guiding principle

There are two tests a report must pass.

**First, verifiability.** A knowledgeable reader with access to the data should be able to verify the results. This is the ICMJE wording that SAMPL adopts.

**Second, reusability.** Results should be reported in enough detail that they can feed into other analyses. A p-value can't be re-analyzed. An estimate with its precision and n can.

In a short brief, you meet both tests by putting the headline numbers in the brief and the full detail in backup, so nothing is lost.

## 2. Describing data

- Give the total sample size and the size of each group *for each analysis*. Say what the unit is: runs, seeds, test items, plots, subjects.
- Give numerators and denominators for every percentage.
- For roughly symmetric data, give mean (SD). Don't write mean ± SD, because readers can't tell whether ± means SD, SE, or a CI.
- For skewed data, give the median and interquartile range (or other percentiles). Report the actual endpoints, not just the width of the range. Runtimes and latencies are usually skewed.
- **Never use SE to describe variability in data.** SE describes the precision of an estimate. Use SD, percentiles, or ranges for spread.
- Round as much as is reasonable. Match precision to the smallest meaningful difference and to the noise.
- Don't call a correlation or association "low", "moderate", or "high" unless the bands are defined. Even then, ask whether the labels mean anything in this domain.

## 3. Estimates, intervals, and p-values

- **Lead with estimation.** Give the effect size with a confidence interval (or credible interval) in the units the reader cares about. Phrase the question as "how much, and how precisely do we know it?"
- **Choose the effect size that answers the question.** Software defaults often don't. Lakens's example is SPSS's partial η², which is rarely what a reader wants. Prefer raw differences in natural units when the units are meaningful, such as ms, percentage points, t/ha, or % error. Use standardized effects (Cohen's d, r) mainly when units aren't meaningful or you are comparing across studies. Always say which one you used.
- **Prefer 95% CIs over bare SEs for precision.** SAMPL notes that ±1 SE is only about a 68% interval. If you report SE, as is conventional in ML evals, label it and give n so the reader can convert.
- **Write p-values exactly**, such as p = .03 or p = .22. Report anything below .001 as p < .001. Never write "NS" or a bare "p < .05". Say whether the test was one- or two-sided, and justify a one-sided test.
- The ASA statement sets out what p-values do and don't mean:
  - A p-value indicates how incompatible the data are with a specified model.
  - It does *not* give the probability that the hypothesis is true, or that the data arose by chance alone.
  - Conclusions shouldn't rest only on whether a p-value crosses a threshold.
  - Proper inference requires full reporting and transparency.
  - A p-value doesn't measure the size or importance of an effect.
  - By itself it is not a good measure of evidence.
- **Don't use "statistically significant" as the conclusion.** The 2019 *American Statistician* editorial recommends dropping the phrase altogether. At minimum, never let it replace the magnitude.
- **Large n makes trivial differences significant.** Also state whether the difference is big enough to matter. SAMPL advises stating the smallest difference that matters in practice before reporting tests. For equivalence or non-inferiority, give the margin.
- **For Bayesian analyses**, state the priors, why you chose them, and how sensitive the posterior is to them. Summarize the posterior with a central value and a credible interval.

## 4. Comparisons

- **Report the difference itself, with its uncertainty.** Don't report two means with two separate error bars and leave the reader to compare them.
- **Pair whenever the conditions share units**: the same items, seeds, inputs, subjects, plots, or machines. The paired SE of the mean difference is

  SE(mean difference) = √[(Var_A + Var_B − 2·Cov_AB) / n]

  Positive correlation between conditions shrinks it. Say that the comparison is paired, and say what was paired.
- **The difference between "significant" and "not significant" is not itself significant** (Gelman & Stern). If A beats the baseline with p = .01 and B beats it with p = .20, that is *not* evidence that A beats B. Test A versus B directly.
- **Compare like with like.** The same data splits, the same tuning effort for every method, and the same metric definition. A "bigger number" from a different split or a less-tuned baseline isn't a win.

## 5. Model output (regression, ANOVA, correlation)

**Translate output into findings.** Don't paste the summary table. Turn coefficients into substantive quantities a reader can picture. For example: "Moving from the 25th to the 75th percentile of mesh density lowers error by 0.8 percentage points (95% CI 0.3–1.3)." Another example: "Probability of failure rises from 4% to 11%." King, Tomz & Wittenberg describe this as the core move from software output to findings.

**Say what was adjusted for.** For example, "adjusting for soil pH and field block". Don't just name the model call.

**Report that assumptions were checked**, and how:
- Residual plots for linearity and constant variance.
- Independence. This is the most consequential assumption: repeated measures, time series, and clustered items all violate it.
- Influential points.

Several models can pass a fit check. Fit doesn't confirm the model is right.

**Report how outliers and missing data were handled**, and how variables were selected, such as prespecified or stepwise. Stepwise selection followed by inference on the selected model is a data-dependent analysis.

**Give a fit measure where it helps.** R² is one. Its absence is rarely what a reader asks about first, so don't lead with it.

**Don't extrapolate** an effect or a fitted line beyond the range of the data.

**For correlation**, name the type (Pearson or Spearman), give the coefficient with a CI, and remember that Pearson measures *linear* association only.

**Interactions** should make sense on their own terms. An interaction without a main effect, found after looking, is a classic forking-paths result. Label it exploratory.

**Associational models don't license causal verbs.** Use "associated with" unless the design (randomization or a credible identification strategy) supports causal language. Name the design when you do use causal language.

## 6. Multiplicity and data-dependent analysis

- **Say whether and how you adjusted for multiple comparisons**, for example Bonferroni, Holm, or Benjamini–Hochberg false discovery rate. Twenty pairwise tests at α = .05 will likely produce one false positive.
- **The garden of forking paths** (Gelman & Loken). Even a single analysis is effectively one of many if its details were chosen after seeing the data. Exclusion rules, which subgroup, which metric, and whether to combine categories are all examples, and none of this requires deliberate fishing. Each choice feels deterministic given the data you saw, which is why it is easy to miss.
- What to do about it in a brief:
  - Label analyses shaped after seeing data as **exploratory**.
  - Where cheap, show that the result holds across the reasonable alternatives (a robustness or multiverse check).
  - Otherwise propose confirming on fresh data: new seeds, a held-out set, a new scenario.
  - The only fully reliable remedy is replication with the procedure fixed in advance.
- **Separate primary, secondary, and exploratory results** in the brief. Exploratory results can still be valuable. Readers just need to know which is which.
- **Include results that didn't work** when they bear on the claim. A null result for a setup the reader expected to work is information. Put it in a single line, and put the details in backup.

## 7. Inventory of analytic decisions worth disclosing

This list is adapted from Wicherts et al.'s (2016) 34 researcher degrees of freedom, compressed for computational work. Use it as a memory aid. Disclose only the items where a reasonable alternative could plausibly change the answer, and say whether you checked.

**Design and data generation**
- The scenarios or conditions chosen, and those left out.
- The number of seeds, reps, or items, and the stopping rule (fixed in advance, or "ran until it looked stable"?).
- Measuring the outcome in several ways and later picking one.

**Data handling**
- Exclusions: failed, non-converged, timed-out, or crashed runs. State how many and whether excluding them biases the result.
- Outlier rules.
- Missing data.
- Preprocessing: normalization, smoothing, filtering, deduplication.
- Merging or splitting categories or levels.

**Analysis**
- Which outcome or metric is primary.
- Which comparisons or subgroups are highlighted.
- Covariates included.
- Model or estimator choice.
- Estimation method, software, and SE type (naive, clustered, bootstrap).
- Inference criteria: α, sidedness, and multiplicity correction.

**Reporting**
- Analyses or runs not reported, and why.
- Anything decided after seeing results.
- Whether the analysis is reproducible from saved code and seeds.

## 8. Figures and tables

- **Graphs usually beat tables** for comparisons (Gelman, Pasarica & Dodhia; Kastellec & Leoni). Plot model estimates as points with CIs on a shared axis. Use tables when exact values matter.
- **Title figures with the conclusion** ("Coverage reaches 95% only with bootstrap intervals"). Use the legend to say how the result was obtained.
- **Label axes with the metric and which direction is better.** Put values on bars. Prefer simple charts. Heatmaps make readers hunt for values, so condense the key comparison into a bar or dot plot and keep the heatmap in backup.
- **When the point is a difference, plot the difference with its interval**, or at least put the error bar on the difference.
- **In tables, put context such as conditions or settings on the left and results on the right.** Readers scan left to right, from context to new information.
- **Keep the number of colors or conditions per figure small enough to read at a glance.** Three to five is typical. More is fine if the structure is clear.
