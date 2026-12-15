# Jargon and Prose Reference

Read this when a draft is hard to follow even though every fact in it is right. That usually comes from private vocabulary, or from information sitting where readers don't expect it. Sources: Pinker (curse of knowledge), Bullock et al. and Shulman et al. (jargon and processing fluency), Cruz & Lombrozo (jargon masks explanatory gaps), Gopen & Swan (reader expectations), Mensh & Kording (structure), Doumont (signal-to-noise, effective redundancy).

## 1. Why the writer can't see the jargon

The person who did the work is the person least able to judge what a newcomer will find opaque. After a week inside a codebase, `run_17b`, `fast_path`, and "the clipped variant" feel like ordinary words. They aren't ordinary to the reader. The advisor did not write the code, did not see the config, and supervises several other projects.

Two findings sharpen this:

- **Jargon costs fluency even when it is defined.** Definitions help, but a passage dense with defined terms is still harder to process. Each abbreviation is a small tax. Several of them add up, because readers must hold the definitions in working memory or flip back to find them.
- **Jargon can hide a missing explanation.** In Cruz & Lombrozo's experiments, adding jargon made circular or incomplete explanations *more* satisfying while making them *less* comprehensible. Readers assumed the jargon filled the gap. When readers tried to generate an explanation themselves, the illusion faded.

   For a writer, the corresponding check is to try to state the mechanism without the term. If you can't, the explanation has a hole. This matters for any explanation, and especially for AI-generated ones, which can be fluent without being complete.

**Caveat.** These studies mostly used lay readers. In small expert settings, shared field terms are efficient and expected. The goal is to calibrate jargon to the reader, not to remove it.

## 2. The four kinds of terms, with rewrites

**Field-standard terms: keep them.**
- RMSE, confidence interval, cross-validation, regression discontinuity, unit test, p50 latency, Monte Carlo SE. These are fine for an expert in the field.

**Project-specific labels: replace or define.**
- ❌ "B_v2 beat baseline_naive on the ar1 configs."
- ✅ "The estimator that models autocorrelation beat the naive estimator in every autocorrelated scenario."
- ❌ "After flipping `use_fast_path`, the regression went away."
- ✅ "With the vectorized code path enabled, the slowdown disappeared."
- ❌ "The Tuesday run looks better."
- ✅ "The run with the corrected learning-rate schedule looks better." Then say what "better" means, in numbers.

**Tool output names: translate.**
- ❌ "Pr(>|t|) = 0.0071, adj_r2 = 0.31"
- ✅ "p = .007; the model explains about a third of the variation in yield."
- ❌ "val_loss_ema plateaued at 0.83"
- ✅ "Validation loss (smoothed) stopped improving at 0.83, around step 12k."
- ❌ "FAILED (errors=3, failures=1)"
- ✅ "4 of 312 tests did not pass. 3 crashed with exceptions and 1 gave a wrong result."

**Coined abbreviations: avoid them.**
- ❌ "The AAE outperforms the NE at all ρ, though the AAE's CIs UC at high ρ."
- ✅ "The autocorrelation-aware estimator beats the naive one at every level of autocorrelation, though its intervals under-cover when autocorrelation is high."

**Use one name per thing.** Choose "naive estimator" and use it every time. Don't alternate with "baseline", "standard method", and "OLS version". Readers will wonder whether these are different methods. Repeating the same word is better than varying it.

## 3. Reader expectations (Gopen & Swan)

Readers infer meaning from *where* information sits. Writing that puts things where readers expect them is clearer, whether or not it is shorter. These are principles, not rules. Violate them deliberately and rarely.

1. **Follow the grammatical subject with its verb as soon as possible.** Anything long between them reads as an interruption and gets discounted.
2. **Put new, important information in the stress position at the end of a sentence**, where readers naturally place emphasis. Semicolons and colons create extra stress positions, which lets a long sentence carry several points.
3. **Put the topic (whose story this is) and familiar information at the start**, so the sentence links back to what came before.
4. **Express the action in the verb.** Weak verbs ("is", "was observed", "has an effect on") hide what happened. "Egg extract *inhibited* transcription" beats "There was an inhibitory effect on transcription in the presence of egg extract."
5. **Give context before asking the reader to take in anything new.**

On length, Gopen & Swan argue that sentence length is not the problem in itself. A sentence is too long when it holds more pieces of stress-worthy information than it has stress positions. Splitting a sentence at the wrong place doesn't help.

**Gaps show up when you revise.** Rearranging a paragraph so that old information leads often reveals a missing logical link, such as "why does the derivatization make the measurement direct?" Supply the link. The prose problem was hiding a reasoning problem.

## 4. Structure at every scale (Mensh & Kording, Minto, Doumont)

- **Use Context → Content → Conclusion at every scale.** Without context, the reader asks "why am I being told this?" Without a conclusion, the reader asks "so what?"
- **Reconciling answer-first with context-first.** Mensh & Kording note that impatient readers need the most important content first. They argue C-C-C works in papers because the title and abstract have already delivered the claim. In a brief, the headline plays the role of title and abstract. After the headline, each evidence paragraph can follow C-C-C.
- **Avoid zig-zag.** Cover each subject in one place. Only the central claim should recur, in the headline, the evidence, and the ask.
- **Use parallel form for parallel points.** If you give three reasons, give them in the same sentence shape so the reader can concentrate on content.
- **Use effective redundancy, not repetition.** Saying the key message twice, in the headline and again in the closing ask, protects it against a distracted reader. Say it differently each time. Repeating it in the same words adds length without helping.
- **Maximize signal-to-noise.** Nothing is neutral. Every sentence, gridline, and decimal place either carries the message or dilutes it. Improving a brief usually means removing something.

## 5. Narration traps

- **Chronology.** "First I tried X. That didn't work, so I tried Y. Then on Wednesday..." Instead, give the result, then the evidence, then (in backup) the path that led there.
- **Labor narration.** "I spent most of the week setting up..." Advisors are "input/output machines": the meeting exists to get feedback, not to prove effort. If effort was the week's main output, say what it unlocked, or what blocked it, and what help would unblock it.
- **Unmotivated details.** Any fact whose relevance isn't obvious needs a few words of motivation, or it should be cut.
- **Topic sentences that don't assert.** "Next, the coverage results." Instead: "Coverage is still below target."
