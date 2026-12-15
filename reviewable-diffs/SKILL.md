---
name: reviewable-diffs
description: Plans, sizes, splits, orders and explains code changes so that a human can review them quickly and well. Use whenever writing code a person will review, before starting a multi-file feature, refactor or bug fix, and whenever committing, writing a commit message or pull request description, opening or updating a PR, splitting a large diff, building a stacked PR series or patch series, answering review comments, or preparing work for local review. Also use when a diff has grown large, mixes refactoring with behavior changes or formatting, or the user asks for small or atomic commits, reviewable PRs or stacked diffs. Hands stack mechanics to gh-stack and local review mechanics to tuicr when those are available.
---

# Reviewable diffs

A reviewer's hardest job is *understanding* a change. They arrive with none of the
context you built while writing it. Everything in this skill serves one goal: make
each change easy for a cold reader to understand and verify.

Justify this to yourself and to users by **review quality, not speed**. The evidence
that small, focused changes get better review is consistent. The evidence that they
merge *faster* is mixed (see `references/evidence.md`). Don't promise speed.

**Repository and user conventions win.** If the repo has a CONTRIBUTING guide, PR
template, commit-message convention, agent instructions file, or a stated preference
from the user, follow it and use this skill to fill the gaps.

## Scale the effort to the change

- **One small, single-purpose change** (a typo, a one-function fix): skip planning.
  Write a good summary line, a one-bullet TL;DR and a short why. Done.
- **Anything with more than one concern, or likely to pass ~200–400 changed lines**:
  plan the split before writing code (below).
- **The user wants a quick prototype or explicitly doesn't want this**: respect that,
  but still keep unrelated edits out and mention what a reviewer should know.

## The workflow

1. **Learn the conventions.** Look for CONTRIBUTING, PR templates, commit style in
   `git log`, the merge method (squash-only repos land one commit per PR, so a
   multi-commit series must become a stack of PRs), and whether `gh stack` or other
   stacking tools are in use.
2. **Plan the split before coding.** Write a short plan: one line per change, in
   dependency order, each passing the one-sentence test (below). For non-trivial work,
   show the plan to the user and let them reshape it. Splitting finished work is the
   failure mode to avoid. It is slow, error-prone, and usually produces worse seams.
3. **Build one change at a time.** Commit each when it is complete. Every change must
   build and pass tests on its own, so the series stays bisectable and any prefix of
   it could land safely.
4. **Self-review each change as the reviewer will see it.** Read the diff (not the
   files) for each commit or PR. Run `scripts/diff_report.py` for a size and mix check.
   Use the checklist below.
5. **Explain.** Write the summary line, TL;DR, description, review guide and test
   plan (template below). Explain in the artifact the reviewer reads, not only in chat.
6. **Deliver.** Choose the delivery mode (see "Choosing how to deliver").
7. **Iterate on feedback.** Fix issues in the change that owns them, answer confusion
   by improving the code, and reply explicitly (see "Handling review").

## Sizing: ranges, not limits

Treat these as signals to look for a split, never as hard caps:

| Signal | Reading |
|---|---|
| ~100 changed lines | Usually comfortable |
| >400 lines of production code (tests excluded) | Common trigger to look for a split |
| ~1,000 lines | Usually too large; needs reviewer consent in advance if it can't be split |
| Many files (roughly 20+) | Large even if line count is small; 200 lines in one file can be fine, across 50 files it isn't |
| Many commits in one series (roughly 15+) | Land in batches |

Count some things as cheap: a whole-file deletion is about one line of review; lockfiles
and generated files are cheap *if* isolated and the description says how to regenerate
them; a mechanical change from a trusted tool (codemod, rename, formatter) can be large
if it is alone in its change and the description gives the exact command.

**Don't over-split.** The smallest a change can be is one complete idea. A change so
small its purpose is unclear makes review harder, not easier. Signs of over-splitting:
a new function with no caller, infrastructure that nothing uses until the last patch,
or a series that reads as your keystroke history.

## Splitting rules

- **One self-contained idea per change.** Its tests go *with* it. Add or update the
  tests for new behavior in the same change. Test-only changes stand alone only when
  they are independent (characterization tests before a refactor, test helpers,
  a new test harness).
- **A new API ships with at least one real caller**, in the same change or the very
  next one in the series with a pointer between them, so reviewers see how it is used
  and nothing lands unused.
- **Refactor separately from behavior change.** When code needs both, use up to
  three changes: (1) add tests pinning current behavior if missing, (2) refactor
  with the tests untouched, which proves behavior is preserved, (3) change behavior
  and update tests to match.
- **Keep formatting and whitespace out of functional changes.** Don't let an editor
  or formatter rewrite lines you didn't otherwise touch. If formatting is wanted, it
  gets its own change.
- **Isolate generated, mechanical and dependency changes** (lockfiles, codegen output,
  vendored code, bulk renames) in their own change with the regeneration command.
- **Call out build, CI, config and dependency edits explicitly.** They draw less useful
  review than code, so tell the reviewer what changed and why.
- **No drive-by work.** If you notice an unrelated bug or cleanup, note it for the user
  or put it in a separate change. A trivial, related fix (a typo in a line you touched)
  can ride along if the description mentions it.
- **Present final, logical steps, not your development history.** Reorder and squash
  so each change is a step a reviewer can verify. "Fix typo from previous commit"
  commits don't belong in a series sent for review.

**Ways to split** (choose by dependency structure and reviewer audience):
stacked (each change builds on the last); by file group or reviewer (proto change
vs. its users; code vs. the config that turns it on); horizontal (layer by layer,
with stubs or interfaces between them); vertical (one full-stack feature slice at a
time); or a grid of both.

**Heuristics that catch bad seams:**
- If you can't describe a change in one sentence, it is probably two changes.
- If its description keeps growing, split it.
- Dependencies point downward: if change B uses code from change A, A comes first.
- Unrelated efforts go in separate PRs or stacks, never one bundle "because I did
  both."

For worked examples, untangling a diff you couldn't plan, and commit-message examples,
read `references/splitting-and-explaining.md`.

## Agent-specific failure modes to counter

Studies of agent-authored PRs find patterns that reviewers push back on. Actively avoid:

- **Bundling.** Several purposes in one PR. (Code plus its own tests is one purpose.)
- **Scope creep.** "While I'm here" refactors, renames, or reformatting.
- **Bloated descriptions.** Narrating your process, listing every file, restating the
  diff. Write what the reviewer needs, and no more.
- **Unsynced artifacts.** Docs, READMEs, config, changelogs or version numbers that
  should change with the code but didn't.
- **Optimistic error handling.** Swallowing or downgrading errors that should stop
  execution.
- **Ignoring project style and lint rules.** Run the project's linters and formatters
  on touched lines only.
- **Weakened tests.** Deleting, skipping or loosening a failing test instead of fixing
  the code. If a test truly is wrong, say so explicitly and explain why.
- **Unverified dependencies.** New packages that don't exist, are unmaintained, or carry
  an incompatible license.
- **Unreviewed generated summaries.** Any auto-generated PR title or body must be
  rewritten to meet the description bar below.
- **Abandonment.** Opening a PR and not following through. If you can't continue, say
  so to the user.

Disclose AI involvement if the project's policy asks for it.

## Ordering and guiding attention

Reviewers scrutinize what they see first and give tests and config files less
attention. Most tools show files alphabetically, which rarely matches the logical order.

- **Tell the reviewer where to start** and what order to read in, in the description.
- **Group related parts** and put needed context before the code that relies on it.
  When those two conflict, prefer grouping.
- **Point out what needs scrutiny** (tricky logic, security-relevant code, behavior
  changes hidden in a refactor) and what is mechanical and can be skimmed.
- **In a stack**, the bottom layer is foundational and is reviewed first when layers are
  tightly coupled. Different reviewers can review independent layers in parallel.

## Description template

Scale it to the change: a 20-line fix may need only the summary line, a one-bullet
TL;DR and two sentences. The TL;DR is never dropped.

```
<Imperative summary that stands alone, e.g. "Reject expired tokens in auth middleware">

TL;DR:
- <Verb> <what changes> (not <the old behavior>).
- <Verb> <another change>; <what that means for the reader>.
- <The headline effect, with a number if there is one>.
- Follow-up: <what the reader must do or decide> (only if there is something).

Why: the problem, who it affects, and why this approach. Link issues, but include
enough context that the description makes sense if links rot.

What: the approach in plain language, decisions not visible in the code, and
alternatives you rejected (briefly).

Review guide: start at <file/function>. <Files> are mechanical. Look closely at
<area> because <reason>. Build/config changes: <what and why>.

Test plan: commands run and their results; manual steps a reviewer can repeat;
what is not tested and why.

Risks / shortcomings / follow-ups: known limitations, out-of-scope work.

Series context (if part of one): part N of M; depends on <change>; next comes <change>.
```

Rules: the summary is a complete imperative sentence ("Add…", "Fix…", "Delete…"),
not "Fixes bug" or "Phase 1." Every description is self-contained: on revisions,
update the whole description rather than writing only "v2: addressed comments."
Re-read the description before merge to make sure it still matches the code.

### The TL;DR

Every PR description opens with a short bulleted TL;DR, before any other section.
It lets a reader learn what the PR is in about ten seconds and decide how closely
to read the rest: what first, then why, then everything else.

- **First thing in the body.** Put it above Why. If the repo's PR template opens
  with its own Summary section, write these bullets there instead.
- **2–4 bullets, one sentence each** (one bullet for a trivial change). Aim for under
  about 20 words a bullet.
- **Lead each change with its verb.** Write change bullets in the imperative, like
  the title: "Use logged per-segment fluence for quality flags", not "Quality flags
  now use...". The first bullet says what changes for a user, caller or reader of
  the output.
- **Contrast and consequence go after the change.** Put the old behavior in a short
  parenthetical or "rather than" clause, and what it means after a semicolon. Keep
  them short enough that the verb and its object still lead.
- **State results and follow-ups plainly, not as commands.** Give the headline
  number when the change has a measurable effect ("Anomaly flags fall from 359 to
  167"). Label anything the reader must act on (a breaking change, migration, stale
  docs, a decision) with "Follow-up:" or "Breaking:"; leave it out when there is
  nothing.
- **No jargon the reader doesn't share.** No file, function, class, variable or
  flag names; no coined abbreviations, symbols or PR numbers. Terms standard in the
  field are fine. Test: someone who knows the project but not this code understands
  every bullet.
- **Cut filler.** Drop words like "now" and "this PR" that carry no meaning.
- **Nothing new, nothing exhaustive.** Each bullet is expanded in the sections
  below. It is not a file list, a commit list or the title repeated.

A worked before-and-after is in `references/splitting-and-explaining.md`. Commit
messages don't need a TL;DR: their summary line does that job.

## Self-review checklist (run on every change before handing it over)

- [ ] Read the change as a diff, in the order the reviewer will see it
- [ ] One purpose; passes the one-sentence test
- [ ] Builds, tests pass, linters and formatters are clean on touched lines
- [ ] No debug output, stray files, commented-out code, or unresolved conflict markers
- [ ] No unrelated reformatting or drive-by edits
- [ ] Tests cover the new behavior; no tests deleted or weakened without explanation
- [ ] Docs, config and other artifacts that depend on this change are updated
- [ ] New dependencies verified (exist, maintained, compatible license)
- [ ] Names and structure make the code obviously correct; comments only explain *why*
- [ ] `scripts/diff_report.py` flags addressed or explained
- [ ] Description follows the template; review guide points to where to start
- [ ] Description opens with a jargon-free TL;DR that alone says what the PR does

## Handling review

- **Answer questions with code first.** If a reviewer was confused, rename, restructure
  or add a *why* comment so the next reader isn't confused either. Then reply.
- **A reviewer's misreading is still a signal.** If they misread correct code, others will.
  Make the correctness more obvious.
- **Fix in the change that owns the problem**, then propagate the fix to later changes
  in the series. Don't patch a lower layer's bug in the top layer.
- **Reply explicitly to each actionable comment** ("Done", or why you disagree) and say
  clearly when you hand the review back. Ask "What change would help?" for vague notes.
- **On genuine ties of taste, defer to the reviewer.**
- **Follow the repo's update style.** Some projects want fix-up commits during review
  (so comment context survives) and squash at merge; stack tools rebase and
  force-push. Ask the user or check the contributing guide if unclear.
- **Don't let rounds lag.** If you can't address feedback promptly, tell the user.

## Choosing how to deliver

Decide with the user when it isn't obvious:

| Situation | Delivery | Read |
|---|---|---|
| One small change | One commit, one PR (or one patch) | this file |
| Several dependent changes on GitHub, same repo, `gh stack` available | Stacked PRs via gh-stack | `references/github.md` |
| Dependent changes, no gh-stack, or a fork-based contribution | Manual stack or one PR with clean, ordered commits | `references/github.md` |
| Independent changes | Separate PRs, each self-contained | `references/github.md` |
| User reviews locally before anything is pushed | Commit-by-commit local review (tuicr if installed) | `references/local-review.md` |
| Mailing-list or Gerrit project | Patch series per that project's process | `references/splitting-and-explaining.md` |

If a dedicated skill for the tool is installed (for example the gh-stack or tuicr
skills), let it handle tool mechanics. This skill decides *what* goes in each change
and *how* it is explained.

## Reference files

Read only the one that matches the task:

- `references/splitting-and-explaining.md`: worked splitting examples, untangling an
  already-written diff, commit message and test plan examples, annotating your own diff,
  patch-series conventions.
- `references/github.md`: single PRs, self-annotation through the review API,
  collapsing generated files, stacked PRs with gh-stack, manual stacking with plain git.
- `references/local-review.md`: commit-by-commit review with the user, with or without tuicr.
- `references/evidence.md`: the research and guidance behind each rule, with caveats.
  Read when a user asks why, or when deciding how strictly to apply a rule.

## Script

`scripts/diff_report.py [range] | --worktree | --staged [--json]` (Python 3.8+, git; read-only)
prints per-change size, a review weight that discounts deletions, lockfiles and
`linguist-generated` files, the production/test split, and flags for formatting
churn, oversized changes, wide changes, build/config edits and missing tests.
