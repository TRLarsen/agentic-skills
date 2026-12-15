---
name: presenting-results
description: Present results from experiments, simulations, test runs, benchmarks, model evals, and statistical analyses concisely and defensibly, for an expert reader who did not do the implementation (advisor, PI, tech lead, reviewer). Use this skill whenever you report what an analysis, simulation, test suite, benchmark, or eval found, including at the end of agentic work where you ran code and are about to report back. Also use it for weekly progress updates, advisor or lab-meeting summaries, status reports, results sections, and research slides, and whenever the user asks to make results shorter, clearer, less jargony, or easier to defend. Use it even if the user just says "what did we find?", "summarize the results", or "write this up for my advisor".
---

# Presenting Results

The reader is an expert in the field who did not do the work: an advisor in a weekly meeting, a PI, a tech lead, a reviewer. In one screen of text they need to learn three things: what you found, how sure you are, and what they need to decide.

This skill prevents three failures:

1. **Too much volume.** Logs, every configuration tried, and a chronological story of the week.
2. **Undefined jargon.** Variable names, config flags, tool output labels, and coined abbreviations.
3. **Indefensible claims.** Significance verdicts without magnitude, missing denominators, uncertainty that ignores real sources of variation, and undisclosed choices.

The organizing distinction comes from Doumont. *Information* is what you measured. A *message* is what it means for this reader and this purpose: the "so what". Deliver messages. Include just enough raw material (setup, n, baseline, metric) that the expert can critique the experiment and not only your conclusion. Hold everything else in backup.

## Step 1: Decide three things before writing

**Purpose.** Decide what you need from the reader. It might be information, a decision, debugging help, or approval of next steps. If it isn't obvious, state it ("I'd like your call on X"). Doumont's "zeroth law" is to have a purpose, because the other rules can't be applied without one.

**The governing thought.** Write one sentence that *asserts* the main finding with magnitude and scope.
- Fails because it is a topic: "This covers the regression results."
- Passes because it is an assertion: "Treatment B raised yield about 8% (95% CI 2–14%), consistent across all 8 field blocks."

If you can't write this sentence, you don't yet know what you found. "Inconclusive: the difference is smaller than the run-to-run noise" is a legitimate governing thought.

**Outcome status.** Choose one: *worked*, *partly worked*, *didn't work*, *inconclusive*, or *blocked/bug found*. State it early. It tells the reader what to think about. If it worked, they will look at controls, sanity checks, and extensions. If it didn't, they will help debug.

Assume the reader remembers little of the last discussion. They supervise many projects.

## Step 2: Build the brief

Use this default structure for a written update or chat report. It is a menu, not a form. Drop any section that would be empty, and never write "N/A".

```
**[Headline: one-sentence claim with magnitude, uncertainty, and scope]**
Status: worked / partly / didn't / inconclusive / blocked.

[Context, only if needed: 1–2 sentences on the question and what was planned last time.]

[Evidence: 2–4 points. Each is an assertion backed by numbers. Best or most important result first.]

[How it was measured: just enough to critique it. Metric and which direction is better,
 n and the unit of analysis, baseline or control, key setup.]

[Decisions that could change the answer, and whether the result depends on them.]

[How this could be wrong: the 1–3 simplest threats and what was done about each.]

[Decision needed / proposed next steps / resource requests.]

Backup available: [one line naming what is held back, with file paths if relevant].
```

**Length budget.** The main brief should fit on one screen, roughly 250 words or fewer. Recap the past in 3–4 sentences at most. Summarize what worked, what didn't, and what's next in about 4–6 sentences.

**Scale to the question.** A one-line question gets a 2–3 sentence answer that still leads with the claim and carries its uncertainty.

**Formatting.** Prefer short paragraphs. Use a small table only for a side-by-side comparison, ideally no more than about 4 conditions by 4 metrics. Use bold for the headline, not scattered through the text.

**Ordering.** Order by importance and logic, never by chronology. Writers drift into the order in which they did things, but readers want the claim and the logic that supports it. Mention what you did only to the extent the reader needs it to judge the result. Say *why* you did it and *what came of it*, not *how hard* it was.

## Step 3: Numbers

These rules matter most. The full rules are in `references/statistical-reporting.md`.

- **Report magnitude, uncertainty, and n in the field's units.** Example: "Median latency fell 18 ms (95% CI 12–24 ms; 40 paired runs)." Never give a significance verdict alone. Frame the question as "how much?", not "is there an effect?"
- **Compare by giving the difference and the uncertainty of the difference.** When conditions share units (the same test items, seeds, inputs, or plots), use a *paired* difference. It is usually far more precise. Don't judge overlap of two separate error bars by eye. Don't treat "significant here, not significant there" as evidence that two conditions differ. That contrast is often not itself significant.
- **Give numerators and denominators for every percentage.** Write "47/50 runs (94%)", not just "94%".
- **If you report a p-value, report it exactly** (p = .03). Never write "NS" or "p < .05". Don't use "statistically significant" as a conclusion. A p-value is not the probability that the hypothesis is true, and it is not a measure of effect size.
- **Label every ± or error bar.** The standard deviation (SD) describes spread in the data. The standard error (SE) or confidence interval (CI) describes precision of an estimate. Write mean (SD), not mean ± SD.
- **Round to the noise.** If the SE is 0.8 points, write 73.4%, not 73.4182%. Extra digits are noise for the reader and imply false precision.
- **Report the statistic that answers the question, not the software default.** Translate coefficients into substantive quantities. Write "each extra 1,000 particles cuts RMSE by about 4%", not "β = −0.041".
- **State uncertainty as numbers, not hedges.** Write "between 2% and 9% higher", not "seems somewhat higher". Numeric uncertainty costs less credibility than vague verbal caveats do.
- **Make sure the uncertainty covers the real sources of variation.** These include seeds, clustered items, machines, and days. Naive SEs that ignore clustering or dependence can understate uncertainty severely. In LLM evals, clustered SEs have been found to exceed naive ones by more than 3×.
- **Separate planned from exploratory.** If an analysis was chosen or changed after seeing results, say so.
- **Claim no more than the data supports.** A result on one dataset, scenario, or machine is a result on that dataset, scenario, or machine. Don't use causal verbs ("drives", "causes") for non-causal analyses.

For simulation studies, software tests and benchmarks, and ML or LLM evals, read `references/simulation-test-ml.md`. It covers Monte Carlo SE, flaky tests, benchmark noise floors, and paired eval comparisons.

## Step 4: Calibrate jargon, don't eliminate it

Expert readers share field vocabulary, and using it is fine. The problem is vocabulary they *don't* share, which the writer forgets is private. This is Pinker's "curse of knowledge". Sort every term into one of four kinds:

| Kind of term | Examples | What to do |
|---|---|---|
| Field-standard | confidence interval, RMSE, cross-validation, unit test, Monte Carlo | Keep |
| Project-specific labels | `use_fast_path`, `B_v2`, "the Tuesday run", run IDs, file names, internal nicknames | Say what the thing *is* ("the estimator that models autocorrelation"), or define it once in plain words |
| Tool output names | `Pr(>|t|)`, `sigma`, `adj_r2`, `val_loss_ema`, `FAILED (errors=3)` | Translate into the quantity meant ("p-value", "residual SD", "3 tests raised exceptions") |
| Abbreviations you coined | "the AAE", "NB-H" | Avoid them. If unavoidable, use at most one or two, each defined at first use |

**Apply the "say it without the term" test.** Replace the term with what it means. If the sentence now contains no mechanism, the jargon was standing in for an explanation. Jargon makes incomplete or circular explanations *feel* complete. Supply the mechanism, or say plainly that it's unknown. This matters especially for explanations you generate yourself.

**Use one name per thing.** Pick a name and keep it. Switching between "baseline", "control", and "the naive method" for the same thing makes readers wonder whether they are three different things.

More detail and rewrite examples are in `references/jargon-and-prose.md`.

## Step 5: Sentence and paragraph mechanics

These rules come from Gopen & Swan and Mensh & Kording. The goal is clarification, not simplification. You can keep all the expert content.

- **Put the claim first at every level.** The headline of the brief, the first sentence of a paragraph, and the title of a slide each state an assertion. Slide titles should be sentences, not nouns: "Bootstrap intervals restore 95% coverage", not "Coverage results".
- **Put familiar information first and new information last within a sentence.** Open with context that links back to what came before. End with the new point, because readers emphasize the end of a sentence.
- **Keep subject and verb together, and put the action in the verb.** Write "The new solver halved runtime." Avoid "A reduction in runtime of approximately 50% was observed for the new solver."
- **Make one point per paragraph.** The first sentence states the question the paragraph answers. The last sentence gives the answer.
- **Motivate every detail.** If the reader would ask "why am I being told this?", motivate the detail in a few words or cut it.

## Step 6: Disclose decisions and threats briefly

This is what makes a result defensible. Keep it short, but don't skip it.

**Decisions.** Disclose a choice when a reasonable alternative could plausibly change the answer. For each one, say what you chose, why, and whether the result depends on it, including whether you checked and by how much. The usual suspects are:
- How exclusions, outliers, failed or non-converged runs, and missing data were handled.
- Preprocessing steps.
- Which metric you chose from several possible ones.
- Which comparisons or subgroups you focus on.
- The stopping rule: how many seeds, reps, or samples, and when you stopped.
- The model or estimator.
- Inference settings: one- or two-sided tests, multiple-comparison handling, and SE type.
- Anything changed after seeing results.

The full inventory is in `references/statistical-reporting.md`.

**Analysis shaped by the data.** If the analysis took shape after you looked at the data, say so, even if no deliberate "fishing" happened. Choices made after seeing the data weaken p-values and intervals.

**Threats.** Name the 1–3 *simplest* ways the result could be wrong and what you did about each. Common ones are:
- A bug.
- Train/test leakage.
- Luck, meaning too few seeds or items.
- A confound.
- An unrepresentative test set or scenario.
- An under-tuned baseline.

If you did nothing about a threat, say so and propose the check. Don't list every conceivable caveat. A wall of caveats is noise, too.

## Step 7: Hold detail in backup

Keep these in backup:
- Other configurations tried.
- Full tables, per-seed or per-run results, and logs.
- Full prompts and configs.
- Assumption diagnostics.
- Results that just finished and aren't yet checked.

Name what exists in a single line and provide it on request. Show the best or most informative setup first, not all ten that were attempted.

**In agentic or coding contexts:**
- Write raw output to files and give the paths.
- Never paste long logs.
- Report pass counts with denominators and name the specific failures.
- Quote at most the one decisive line of an error.

## Final check before sending

Go through this list:

- [ ] The first sentence is an assertion with a number, not a topic.
- [ ] The outcome status is explicit.
- [ ] Every key number has uncertainty and n, or a stated reason it has none (for example, "single run; not yet replicated").
- [ ] Every comparison reports the difference and its uncertainty, paired where possible.
- [ ] Every percentage has a denominator. Every ± and error bar is labeled.
- [ ] No variable names, flags, run IDs, or raw tool output labels remain, unless they are defined.
- [ ] Every remaining term passes the "say it without the term" test.
- [ ] Consequential decisions and the simplest threats are named, each with what was done.
- [ ] Exploratory results are labeled as exploratory.
- [ ] Nothing is narrated chronologically, and nothing describes effort instead of findings.
- [ ] It ends with the decision needed or the next steps.
- [ ] The main brief fits on one screen, and everything else is offered as backup.

Don't over-polish. Spending an hour to save the reader five minutes is a bad trade. These rules exist to get the message across, not to make the brief pretty.

## A compact example

**Before** (typical dump):
> Ran the sims overnight with n_reps=500, use_ar1=True. Results table below. B_v2 had bias -0.0213 and coverage 0.912 vs naive bias -0.0871, coverage 0.743 (p<0.001). RMSE also lower. So B_v2 is significantly better. I also tried rho=0.3 and 0.9 and a version with...

**After:**
> **The estimator that models autocorrelation removes about three-quarters of the naive estimator's bias, but its 95% intervals still under-cover (91%).** Status: partly worked.
>
> Across 500 simulated datasets (lag-1 autocorrelation 0.6, true effect 0.50):
> - Bias: −0.021 (Monte Carlo SE 0.004) vs −0.087 (0.005) for the naive estimator.
> - 95% interval coverage: 91.2% (Monte Carlo SE 1.3%) vs 74.3% (2.0%). The new intervals are too narrow.
>
> A likely cause is that the variance formula ignores uncertainty in the estimated autocorrelation. I haven't confirmed this.
>
> **Decision needed:** fix the intervals with a bootstrap (about 1 day of work), or report 91% coverage as a limitation?
>
> Backup: autocorrelation 0, 0.3, and 0.9 scenarios; per-scenario tables in `results/sim_summary.csv`.

More worked examples are in `references/examples.md`. They cover a test-suite and benchmark report, a regression for an advisor, and an eval comparison.

## Adapting to the format

- **Chat or written update.** Use the brief above.
- **Slides.** Use sentence titles and one message per slide. Make the plot large, with values on the bars and axes labeled with the metric and which direction is better. Put error bars on the *difference* when comparing two conditions. Put the setup or prompt beside the result. Put other setups, full prompts, and training details in backup slides. Open with a recap of the last meeting, the outcome, the objective, and a prioritized agenda. Close with next steps and requests.
- **Results section of a paper or report.** Use a sequence of declarative claims, each supported by a figure or table whose *title states the conclusion* and whose legend says how the result was obtained. Separate primary, secondary, and exploratory analyses. Put extended material in a supplement.

## Sources

`references/sources.md` lists every source this skill draws on, what each contributed, and whether it was read in full or known only from its abstract or a summary. Treat the advisor-meeting advice as practitioner wisdom rather than tested findings. The jargon studies mostly used lay readers, so applying them to experts is an inference.
