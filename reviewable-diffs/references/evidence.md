# Evidence behind the rules

Read this when a user asks *why*, or when deciding how strictly to apply a rule. Strength
labels: **strong** (multiple independent sources or a controlled experiment),
**moderate** (one solid study or broad practitioner consensus), **weak** (vendor data,
small samples, or non-significant effects). Sources were checked in November 2026.

## Contents

- [Size](#size)
- [Splitting](#splitting)
- [Ordering and attention](#ordering-and-attention)
- [Explanation](#explanation)
- [Agent-authored PRs](#agent-authored-prs)
- [Where sources disagree](#where-sources-disagree)
- [Sources and attribution](#sources-and-attribution)

## Size

- **Small changes are reviewed more effectively.** Strong. A controlled experiment
  (Baum et al. 2019) found smaller changes reviewed more effectively. Microsoft data
  (Bosu et al. 2015) shows more files means a lower share of useful comments. A 2026
  mining study (Rahman et al., preprint) finds each additional file lowers the odds that
  any given file gets a review comment by about 9%. SmartBear's 2006 Cisco study (vendor)
  saw defect-finding fall beyond roughly 200–400 lines per session, above ~500 lines per
  hour, and after ~60 minutes.
- **Typical sizes are small.** Moderate. Google's median change is 24 lines; over 35%
  touch one file (Sadowski et al. 2018). Phabricator's median was 35 lines. Graphite's
  data puts the median PR near 50 lines.
- **Thresholds.** Practitioner guidance, not measured limits: Google says ~100 lines is
  usually reasonable, ~1,000 usually too large, and file count matters. Lynch looks to
  split above 400 lines of production code.
- **Too small has costs too.** Weak but consistent. Graphite (vendor data) reports higher
  revert rates under 25 lines. Rahman et al. find elevated latent-bug rates for 2–3 file
  PRs and the lowest around 10 files (small effect sizes; association only). Google and
  Phabricator both warn against changes too small to be understood alone.
- **Size and speed.** Mixed. Two large studies found PR size does not predict
  time-to-merge (Kudrjavets et al. 2022, 845k PRs) or time in review at Meta (Chen et al.
  2022). Graphite's data claims ~50-line PRs merge faster. GitHub reports repos using
  stacks saw more merged code and slightly faster merges (vendor, no method published).
  Hence: argue from quality.

## Splitting

- **One idea per change; tests with it; new APIs with a caller; every step builds.**
  Strong consensus: Google, Linux kernel, Phabricator, gh-stack.
- **Separate refactoring from behavior change; separate formatting.** Strong consensus:
  Google, Lynch, Phabricator, kernel.
- **Plan before coding.** Moderate: Google, gh-stack stack design guide, GitHub's
  stacking tutorials.
- **Present logical steps, not history; don't over-split.** Kernel process docs.
- **Avoid unused infrastructure until the last patch.** Kernel: bisection would blame
  the enabling patch.

## Ordering and attention

- **Earlier files get more attention.** Strong for comments, moderate for defects.
  Fregnan et al. 2022: across 219k PRs, earlier files got more comments; in an
  experiment, one of two seeded defects had 64% lower odds of being found when its file
  was last. Rahman et al. 2026 find a small association between later position and
  later bug fixes.
- **Tell reviewers where to start.** Recommended by Fregnan et al., SmartBear, GitHub Docs.
- **Baum's ordering principles** (group related parts; give information before it is
  needed; prefer grouping on conflict; treat closely related parts as one chunk; closest
  is "visible at once"; make grouping explicit). Weak as measured: the ordering effect
  in their experiment was positive but not statistically significant.
- **Tests and build/config files get less useful review.** Moderate (Fregnan; Bosu et al.).

## Explanation

- **Understanding is reviewers' main difficulty.** Strong (Bacchelli & Bird 2013).
- **Descriptions: imperative summary, then what and why, shortcomings, context;
  re-check before merge; tool-generated descriptions meet the same bar.** Google.
- **Explain *why*; the diff shows *what*.** Phabricator, kernel.
- **Test plans** work as author-to-reviewer walkthroughs; their quality correlates with
  review engagement and fewer reverts at Meta (Chen et al. 2022). Moderate.
- **Answer confusion with clearer code**, explicit "done" replies, minimal lag. Lynch
  (practitioner experience).

## Agent-authored PRs

- **Watanabe et al. (TOSEM; 567 Claude Code PRs vs matched human PRs, Feb–Apr 2025):**
  - 83.8% accepted vs 91.0% for humans; similar merge times; 54.9% merged without revision.
  - 39.9% of agent PRs had multiple purposes vs 12.2% of human PRs. *But* the most common
    pairings were feature+test, refactor+test and fix+test, which this skill considers
    one purpose. Treat "agents bundle" as real but smaller than the headline.
  - Agent PRs added more lines (median 48 vs 24) and had far longer descriptions (median
    355 vs 56 words).
  - 64% of rejections had no stated reason. Among stated reasons, "too large" was 3.3%
    of rejections. Size is one cause among several, not the dominant one.
  - Revisions most often fixed bugs (often error handling), docs that weren't updated,
    structure/refactoring, and style/lint issues.
- **Nakashima et al. 2026 (654 rejected PRs, five agents + humans, AIDev dataset):**
  seven rejection reasons appeared only for agents, including distrust of AI code and
  "too large"; 67.9% of rejections had no explicit feedback. The authors caution that the
  remaining categories have small samples.
- **A further 2026 preprint** (arXiv:2605.22534; not in the original brief, abstract-level
  reading only) found about 36% of 353 rejected agent PRs failed because of the agent's
  work; the rest were workflow-related or unexplained.
- **GitHub** positions stacked PRs as the answer to high-volume, AI-generated code.

Bottom line: the agent-specific evidence supports keeping PRs focused, explaining
context, and following through. It does not show that size is the main reason agent PRs fail.

## Where sources disagree

| Topic | Positions | This skill's choice |
|---|---|---|
| New API and its caller | Google: same change. Kernel: separate adjacent patches. | Same change, or adjacent with a pointer |
| Tests as their own layer | GitHub's tutorials put tests in a final layer. Google: tests with the code they test. | Tests with code; independent tests may go first |
| Force-push during review | LLVM: fix-up commits, no force-push. Stack tools: rebase and force-push. | Follow the repo; ask if unclear |
| Size and speed | Graphite: small merges faster. Kudrjavets, Meta: no relation. | Don't claim speed |
| Minimum size | "As small as possible" vs. evidence that tiny PRs revert more | One complete idea is the floor |

## Sources and attribution

Practitioner guides:
- Google Engineering Practices: Small CLs; Writing good CL descriptions. CC BY 3.0.
  https://google.github.io/eng-practices/
- Phabricator, "Writing Reviewable Code" (FreeBSD mirror). Apache-2.0.
  https://github.com/freebsd/phabricator/blob/master/src/docs/flavor/writing_reviewable_code.diviner
- Linux kernel: submitting-patches.rst and 5.Posting.rst. https://docs.kernel.org/process/
- Michael Lynch, "How to Make Your Code Reviewer Fall in Love with You" (2020). CC BY 4.0.
  https://mtlynch.io/code-review-love/
- SmartBear, "Best Practices for Code Review" (vendor). Paraphrased.
- Conventional Comments. CC BY 3.0. https://conventionalcomments.org/
- LLVM GitHub User Guide. https://llvm.org/docs/GitHub.html

Research:
- Sadowski et al., "Modern Code Review: A Case Study at Google," ICSE-SEIP 2018.
- Bacchelli & Bird, "Expectations, Outcomes, and Challenges of Modern Code Review," ICSE 2013.
- Bosu, Greiler & Bird, "Characteristics of Useful Code Reviews," MSR 2015.
- Baum, Schneider & Bacchelli, "Associating Working Memory Capacity and Code Change
  Ordering with Code Review Performance," EMSE 2019.
- Fregnan et al., "First Come First Served," ESEC/FSE 2022. arXiv:2208.04259.
- Barnett et al., "Helping Developers Help Themselves," ICSE 2015.
- Chen et al., "Leveraging Test Plan Quality to Improve Code Review Efficacy," ESEC/FSE 2022.
- Kudrjavets, Nagappan & Rastogi, "Do Small Code Changes Merge Faster?" MSR 2022. arXiv:2203.05045.
- Chen, Rigby & Nagappan, "Understanding Why We Cannot Model How Long a Code Review Will Take," ESEC/FSE 2022.
- Rahman, Codabux & Roy, "Does Order Matter?" preprint, 2026. arXiv:2609.22610.
- Watanabe et al., "On the Use of Agentic Coding," TOSEM. arXiv:2509.14745.
- Nakashima et al., "Why Agentic-PRs Get Rejected," 2026. arXiv:2602.04226.
- Graphite research posts (vendor, not peer reviewed). https://graphite.com/research

Tooling:
- gh-stack and its agent skill. MIT. https://github.com/github/gh-stack
- GitHub Docs: stacked PRs, helping others review, linguist-generated, PR reviews REST API,
  reviewing AI-generated code. https://docs.github.com/
- GitHub changelog: stacked PRs generally available, 2026-10-06.
- tuicr and its agent skill. MIT. https://github.com/agavra/tuicr
- git-absorb. BSD-3-Clause. https://github.com/tummychow/git-absorb
- ghstack. MIT. https://github.com/ezyang/ghstack
- Adam Johnson, "Rebase stacked branches with --update-refs" (2022).

Material from CC BY sources above is adapted and paraphrased; quoted phrases are short.
gh-stack's non-interactive command table is adapted from its MIT-licensed skill.
