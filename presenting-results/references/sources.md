# Sources and Provenance

Each entry says what the source contributed to this skill and how it was accessed when the skill was written (November 2026):

- **Full text** means the open-access text was read in full.
- **Abstract/secondary** means only the abstract, the publisher page, or reliable summaries were read.
- **Not accessed** means the entry relies on the brief's summary and general knowledge of the work. It may be paywalled, a book, or not fetchable.

## Structure and communication

- **[S1] Minto, *The Pyramid Principle*.** *Not accessed (book).* Contributed: the governing thought (a one-sentence assertion, not a topic), the "false pyramid", and claim first with detail below.
- **[S2] Mensh & Kording (2017), "Ten simple rules for structuring papers," *PLOS Comp Bio*.** *Full text.* Contributed: Context → Content → Conclusion at every scale; the "Why was I told that?" and "So what?" tests; the drift into autobiographical, chronological order; one central contribution; defining terms and avoiding abbreviations; not varying synonyms for one concept; avoiding zig-zag; parallel form; figure titles that state the conclusion. Also their own observation that impatient readers need content first, and that C-C-C relies on the title and abstract having delivered the claim. The skill uses this to reconcile answer-first with C-C-C.
- **[S3] Gopen & Swan (1990), "The Science of Scientific Writing," *American Scientist*.** *Full text.* Contributed: reader expectations; the stress and topic positions; subject–verb proximity; action in the verb; old information before new; "a sentence is too long when it has more candidates for stress than stress positions"; the observation that structural revision exposes logical gaps; the aim of clarification, not simplification; and context on the left, results on the right in tables.
- **[S4] Doumont (2002), "The Three Laws of Professional Communication," *IEEE TPC*.** *Full text.* Contributed: information versus message ("so what"); adapt to the audience; maximize signal-to-noise (nothing is neutral, and improving often means removing); effective redundancy (say it again, differently); the zeroth law, have a purpose.
- **[S5] Alley, the assertion–evidence approach.** *Not accessed.* Contributed: sentence headlines over visual evidence. Replication of its benefits is mixed.

## Advisor and weekly-meeting format

- **[S6] Chua, Hughes, Perez & Evans (2025), "Tips On Empirical Research Slides," LessWrong, with comments.** *Full text.* Contributed:
  - Recap the last meeting, then state the outcome ("worked" leads to controls and extensions; "didn't work" leads to debugging), then give a prioritized agenda.
  - Always show the prompt or setup and error bars, the "raw ingredients" for critique.
  - Show the best setup first, with the rest in backup.
  - Simple charts, values on bars, and axes labeled with which direction is better.
  - Proposed baselines that could invalidate the result.
  - End with next steps and resource requests.
  - Ted Sanders's comments: sentence titles, error bars on the delta, state your objectives, include real data and outputs, and don't over-polish.
- **[S7] Ernst, "Writing a progress/status report."** *Full text.* Contributed: last week's plan, this week's progress including blockers, measurable goals for next week, an agenda, a few paragraphs to a page, and cutting details irrelevant to the reader.
- **[S8] Henley, "Lessons from my PhD."** *Full text.* Contributed: "advisors are input/output machines"; assume they forgot the last meeting; a recap of 3–4 sentences; a 4–6 sentence summary of what worked, what didn't, and what's next; unmotivated details; tell why you did it and what came of it, not how you spent your time; topic sentences.
- **[S9] MIT OCW RES.16-9960 (2026).** *Not accessed.*

## Jargon

- **[S10] Pinker (2014), *The Sense of Style*.** *Not accessed (book).* Contributed: the curse of knowledge, and the burden of abbreviations even when they are defined.
- **[S11] Bullock et al. (2019); Shulman et al. (2020).** *Not accessed.* Contributed: jargon impairs processing fluency even with definitions. Calibrate rather than eliminate.
- **[S12] Cruz & Lombrozo (2025), *Nature Human Behaviour*.** *Abstract/secondary* (author PDF excerpt and abstract). Contributed:
  - Across 9 experiments (about 6,700 participants), jargon increased satisfaction with poor or circular explanations because readers assumed it filled gaps, while reducing comprehensibility.
  - Generating one's own explanation reduced the inflation. This is the basis for the "say it without the term" test.
  - Lay audiences only.

## Statistical reporting

- **[S13] Lang & Altman, SAMPL Guidelines (2013/2015).** *Full text.* Contributed:
  - Verifiability and reusability as guiding principles.
  - Numerators and denominators; mean (SD), not ±; never SE for variability.
  - Rounding to meaningful precision.
  - Exact p-values and no "NS"; one- or two-sided tests; multiplicity; outliers and missing data.
  - Labeling post-hoc analyses as exploratory.
  - Smallest important difference; no low/moderate/high labels without defined bands.
  - Not extrapolating regressions; Bayesian reporting items.
- **[S14] APA JARS-Quant (Appelbaum et al., 2018).** *Not accessed.* Contributed: effect sizes with CIs; separating primary, secondary, and exploratory analyses; supplements for detail.
- **[S15] ASA Statement on p-values (Wasserstein & Lazar, 2016); Wasserstein, Schirm & Lazar (2019).** *Abstract/secondary* (the six principles were verified from multiple reproductions). Contributed: the six principles, dropping "statistically significant", and ATOM.
- **[S16] Cumming (2014), "The New Statistics."** *Not accessed.* Contributed: estimation first, and "how much?" over "is there an effect?".
- **[S17] Lakens (2013), effect sizes.** *Not accessed.* Contributed: report the statistic that answers the question, not the software default (partial η²).
- **[S18] Kass et al. (2016), "Ten Simple Rules for Effective Statistical Practice."** *Full text.* Contributed:
  - Methods should answer scientific questions.
  - Software assists the analysis but doesn't define it ("spell out" why a method fits).
  - Always give variability; naive SEs that ignore dependence underestimate it.
  - Check assumptions, especially independence.
  - Keep it simple.
  - p-values after extensive looking lose their meaning (the "bull's-eye around the arrow").
  - Replicate, and make analyses reproducible.
- **[S19] Leek (2015), *The Elements of Data Analytic Style*.** *Not accessed.* Contributed: no causal language for non-causal analyses, and the question → methods → results-with-uncertainty → conclusions-with-problems skeleton.
- **[S20] van der Bles et al. (2019, *RSOS*; 2020, *PNAS*).** *Abstract/secondary.* Contributed: in five experiments (n = 5,780, including a BBC field experiment), communicating uncertainty only slightly reduced trust, and mostly when the uncertainty was verbal. Numeric ranges cost little or nothing in trust in the source.

## Analytic decisions

- **[S21] Gelman & Loken (2013), "The Garden of Forking Paths."** *Full text.* Contributed: data-contingent choices create multiplicity without any fishing; each choice feels deterministic given the data; analyses shaped after seeing data should be labeled exploratory; analyze all relevant comparisons; pre-publication replication.
- **[S21] Wicherts et al. (2016).** *Abstract/secondary* (abstract and the checklist table). Contributed: the inventory of 34 researcher degrees of freedom, compressed in `statistical-reporting.md` §7.
- **[S21] Steegen et al. (2016), multiverse analysis.** *Not accessed.*
- **[S22] Liu, Althoff & Heer (2020), CHI.** *Abstract/secondary.* Contributed: analysts explore alternatives for reasons beyond seeking results, but often omit them from reports. This supports a brief "decisions and whether results depend on them" section.

## Computational, ML, and eval results

- **[S23] Miller (2024), "Adding Error Bars to Evals."** *Full text of the Anthropic blog version.* Contributed: SE from the central limit theorem with 95% CI = ±1.96·SE; clustered SEs, which can be more than 3× naive ones; resampling to reduce within-item variance; paired differences reported with the correlation (0.3–0.7 between frontier models); power analysis.
- **[S24] Lones (2021–2024), "How to avoid machine learning pitfalls."** *Full text* (arXiv v2, including §6). Contributed: leakage; validation versus test sets; test-set reuse and community benchmarks; fair comparison; accuracy with imbalanced classes; multiple metrics and datasets; don't generalize beyond the data; care with significance and effect size; look at the model; transparency.

## Figures and model output

- **[S25] Gelman, Pasarica & Dodhia (2002); Kastellec & Leoni (2007); King, Tomz & Wittenberg (2000); Gelman & Stern (2006).** *Not accessed.* Contributed: graphs over tables; coefficient plots with CIs; translating coefficients into substantive quantities; the significant/not-significant fallacy.

## Added beyond the brief's source list

- **Morris, White & Crowther (2019), "Using simulation studies to evaluate statistical methods," *Statistics in Medicine* 38:2074–2102.** *Abstract/secondary* (abstract and key-steps table). Added because the skill targets simulation results and the brief's sources don't cover simulation studies. Contributed: the ADEMP structure, Monte Carlo SE for every performance measure, choosing n_sim for an acceptable MCSE, and side-by-side presentation. The MCSE formulas are the standard ones from that paper.
- **Software test and benchmark reporting** (`simulation-test-ml.md` §2–3). *No single source.* This is standard engineering practice: denominators, new versus pre-existing failures, flakiness rates, repeated and interleaved timing runs, and A/A noise floors. It is the least source-grounded part of the skill.

## Known gaps and caveats

- The advisor-meeting guidance [S6–S9] is practitioner wisdom. No formal studies of advisor–student results communication were found.
- The assertion–evidence findings [S5] have mixed replication.
- The jargon studies [S11, S12] mostly used lay audiences. Applying them to expert readers is an inference.
- Several sources were not accessed in full (see above). The skill uses them only for claims widely attributed to them.
