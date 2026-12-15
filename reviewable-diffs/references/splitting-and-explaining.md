# Splitting and explaining changes

## Contents

- [Planning a split: worked example](#planning-a-split-worked-example)
- [Refactor-then-change example](#refactor-then-change-example)
- [Untangling a diff you didn't plan](#untangling-a-diff-you-didnt-plan)
- [Commit messages and summaries](#commit-messages-and-summaries)
- [PR TL;DR](#pr-tldr)
- [Test plans](#test-plans)
- [Annotating your own diff](#annotating-your-own-diff)
- [Patch series (mailing lists, Gerrit)](#patch-series-mailing-lists-gerrit)
- [When a change truly can't be small](#when-a-change-truly-cant-be-small)

## Planning a split: worked example

Task: "Add rate limiting to the public API, configurable per customer."

A first instinct produces one ~900-line PR. Plan instead:

First draft of step 1:

```
1. Add RateLimiter with token-bucket logic and unit tests
```

That fails a rule: a new API needs a caller, or nothing shows how it will be used.
Revised plan:

```
1. Extract request-identity lookup into identify_client()        refactor, existing tests unchanged
2. Add token-bucket RateLimiter; use it in /v1/search behind      feature, tests for limiter + endpoint
   a default limit
3. Read per-customer limits from the customers table              schema migration + loader + tests
4. Apply the limiter to remaining /v1 endpoints                   mechanical, repeated pattern
5. Document limits and 429 responses in API docs                  docs
```

Check each line:
- One sentence each? Yes.
- Dependency order? 2 uses 1, 3 extends 2, 4 uses 2–3.
- Each builds and passes on its own? Yes; 2 ships a working default.
- Reviewer audience: 3 includes a migration, so mention the database reviewer in its
  description. 5 could go to a docs owner in parallel.
- Size: 4 may be large but repetitive. Say so and point to one representative endpoint.

Would 5 be better merged into 2–4? Many projects want docs with the behavior they
describe. Follow the repo's convention; if none, keep docs with the change that makes
them true.

## Refactor-then-change example

Task: "Make `parse_date` accept ISO week dates." The function is a 120-line tangle.

```
1. Add tests for current parse_date behavior (formats A, B, C and error cases)
2. Split parse_date into per-format helpers; tests from 1 unchanged
3. Add ISO week date support; add tests for it
```

Change 2 is easy to approve because its tests didn't move. Change 3 is small because
change 2 made room for it. If 1 and 2 are small, some reviewers prefer them combined.
Ask, or follow the repo's habit.

## Untangling a diff you didn't plan

Sometimes the work already exists as one large diff (inherited, or planning failed).

1. **List the ideas in it.** Read the full diff and write one line per distinct purpose.
   Mark formatting-only hunks, generated files, and drive-by fixes separately.
2. **Cluster by dependency.** Link each changed definition to the changed code that uses
   it. Changes whose definitions and uses only touch each other form a cluster that can
   be reviewed alone. (This is the idea behind research tools that split changesets
   automatically.) Clusters with no links to the rest are independent PRs.
3. **Order the clusters** so definitions come before uses.
4. **Rebuild the series.** Start a fresh branch from the base and apply one cluster at a
   time: `git checkout -p <big-branch> -- <paths>` or `git add -p` to stage hunks,
   commit, then build and test. Revert pure formatting hunks rather than carrying them.
5. **Verify the end state matches.** `git diff <big-branch> <new-branch>` should be
   empty (or contain only the formatting you deliberately dropped).
6. **Check each step builds.** Run `git rebase -x "<build-and-test command>" <base>`
   to run the build and tests at every commit.

If the clusters are too entangled to separate safely, tell the user and propose
either a preparatory refactor followed by a smaller change, or reviewing as one
change with a detailed review guide.

## Commit messages and summaries

The summary line should let someone skimming history know what the change did without
opening it. Write it as an imperative sentence. The body explains *why*, because the
*what* is in the diff.

Weak:

```
fix bug
```

Also weak. It restates the diff:

```
Allow dots in usernames

Change the regex so usernames can contain dots.
```

Better. It gives context the diff can't:

```
Allow dots in usernames for LDAP and Google sign-in

Usernames are restricted to [A-Z0-9] to prevent confusable names. Installs
using LDAP or Google auth have usernames like "first.last", which they
currently can't map. Dots don't create confusables in our rendering, so this
widens the pattern to include them. Other punctuation stays disallowed until
someone needs it.
```

More bad summaries to avoid: "Fix build." "Add patch." "Moving code from A to B."
"Phase 1." "Add convenience functions." "Address review comments."

For a refactor, say what it enables: "Pass a Clock into Scheduler so tests can control
time" beats "Refactor Scheduler."

For a series, each message stands alone. A reader of change 3 may never see change 1.
Say "Depends on <summary of change 1>" or "Prepares for <next change>" where useful.

## PR TL;DR

A long PR description can be well organized and still slow to digest: to learn what
the PR does, the reader has to get through Why and What first. The TL;DR fixes that
without cutting anything below it.

Example: a PR whose description opens with a detailed Why ("`analysis/segment_quality.py`
tested each segment's upset count against its run's median count... χ²/dof ~12...").
Every fact is there, but the reader has to dig for the point.

Weak TL;DR. It lists files and uses names only the author knows:

```
## TL;DR
- New `dashboard/segment_fluence.py`, ported from `xsec_core` (PR #6)
- `classify` now uses `neighbour_rates` and `excess_spread`
- Regenerated `segment_shots.csv`
```

Closer, but each bullet opens with a subject and "now", so the change is buried
mid-sentence:

```
## TL;DR
- Quality flags now use the fluence the facility logged for each segment, not an
  even split of the run's total.
- The allowed noise is measured from the data, not a fixed 10% guess, so large
  segments are no longer flagged for tiny shape differences.
```

Strong. Each change leads with its verb, the old behavior sits in a parenthetical or
"rather than" clause, the consequence follows a semicolon, and the result and
follow-up are plain statements:

```
## TL;DR
- Use logged per-segment fluence for quality flags (not an even split of the run's
  total fluence).
- Measure allowed noise from the data, rather than a fixed 10% guess; large segments
  are no longer flagged for relatively small shape differences.
- Anomaly flags fall from 359 to 167; 15 real 10–40% count jumps are newly caught.
- Follow-up: the hand-written Krypton and Copper findings quote old counts and need
  regenerating.
```

"Fluence" stays because it is standard in the reviewers' field. File names, function
names and the χ² statistic go; they belong in What and the review guide.

## Test plans

A test plan is a walkthrough for the reviewer: how you know it works, and how they can
check. Their quality is associated with better review engagement.

```
Test plan:
- `make test`: all pass (new: test_rate_limiter.py, 14 cases).
- Manual: ran the server locally and sent 120 requests/min to /v1/search with the
  default limit of 100; requests 101–120 returned 429 with Retry-After: 37.
- Not tested: behavior across multiple server instances (limiter is per-process;
  see Risks).
```

State what you did *not* test. "Tests pass" alone tells the reviewer little.

## Annotating your own diff

Author annotations help reviewers: mark where to start, explain non-obvious edits, and
flag what is mechanical. Prefer improving the code (names, structure, a *why* comment)
over annotations, since annotations disappear after merge. Annotate what code can't
say: "This ordering matters because…", "Generated by `make proto`; no hand edits",
"Same pattern as auth.py:40, applied to the other 11 handlers."

Where to put annotations:
- In the description's review guide (always available).
- As review comments on your own PR (see `references/github.md`).
- In local review tools only if the user asks (see `references/local-review.md`).

If you label comments, Conventional Comments is a widely understood format:
`<label> [decorations]: <subject>`, with labels such as `note`, `question`,
`suggestion`, `issue`, `todo`, `thought`, `chore`, `praise`, `nitpick` and decorations
`(blocking)`, `(non-blocking)`, `(if-minor)`. The same labels help when you parse
feedback: treat `issue (blocking)` before `nitpick (non-blocking)`.

## Patch series (mailing lists, Gerrit)

Projects like the Linux kernel review emailed patch series. Their conventions overlap
with everything above. Additional points:

- Each patch is justifiable on its own and the tree builds and runs after every patch,
  because bisection may stop anywhere in the series.
- Note dependencies explicitly: "This patch depends on patch X."
- Separate an API change from its new users into adjacent patches, and have code become
  active when added. Avoid infrastructure that only the final patch switches on.
- Don't over-split: a single patch can be large if it is one logical change applied
  across many files.
- Post a limited number at a time (the kernel suggests roughly 15) and wait for review.
- On resubmission, include the full description again and put the "v1 → v2" changelog
  where the project wants it (the kernel puts it below the `---` line, so it doesn't
  become part of the commit).
- Follow the project's own process documents; they override this file.

## When a change truly can't be small

This is rarer than it seems. First, look for a preparatory refactor that makes the main
change smaller, and ask the user or teammates for ideas. If it really must be large:

1. Get the reviewer's agreement in advance, so a large change isn't a surprise.
2. Write an especially thorough review guide with a suggested reading order.
3. Separate everything that *can* be separated (formatting, generated code, renames).
4. Be extra careful with tests; expect a longer review.
