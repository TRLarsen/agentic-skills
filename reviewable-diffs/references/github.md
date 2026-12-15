# Delivering changes on GitHub

## Contents

- [Single pull requests](#single-pull-requests)
- [Annotating your own PR with review comments](#annotating-your-own-pr-with-review-comments)
- [Collapsing generated files](#collapsing-generated-files)
- [Stacked PRs with gh-stack](#stacked-prs-with-gh-stack)
- [Stacking without gh-stack](#stacking-without-gh-stack)
- [Updating a PR during review](#updating-a-pr-during-review)

## Single pull requests

- Self-review the PR diff on GitHub (or `gh pr diff <n>`) before requesting review.
  Check for accidental files, debug output, and that CI has run.
- Title = the imperative summary line. Body = the description template in SKILL.md,
  opening with the TL;DR bullets. If the repo has a PR template, fill it in rather
  than replacing it, and keep the TL;DR at the top.
- If a tool generated the title or body (gh-stack does; so do some agents and
  Copilot), rewrite it to the description bar. Use `gh pr edit <n> --title ... --body-file <file>`.
- Link issues with closing keywords ("Fixes #123") when the PR should close them.
- Open as a draft until it is ready for review, if the user prefers that workflow.
- If many files changed, give an explicit reading order in the review guide. GitHub
  lists files alphabetically, which is rarely the logical order.
- For security-sensitive areas (auth, permissions, workflows, dependencies, data
  handling), say so explicitly in the review guide.

## Annotating your own PR with review comments

Use this to explain non-obvious lines *after* improving the code as far as you can.
Only do it if the user wants comments posted on their PR.

The REST API creates a review with many line comments in one call. Leaving `event`
out creates a **pending** review, which you then submit once. Use `event: "COMMENT"`
on your own PR. Authors generally cannot approve or request changes on their own PRs.

```bash
gh api repos/{owner}/{repo}/pulls/<n>/reviews --method POST --input - <<'JSON'
{
  "commit_id": "<head sha of the PR>",
  "event": "COMMENT",
  "body": "Author notes: start with src/limiter.py; handlers/*.py repeat one pattern.",
  "comments": [
    {"path": "src/limiter.py", "line": 42, "side": "RIGHT",
     "body": "note: refill happens lazily on read, so no background thread is needed."},
    {"path": "src/limiter.py", "start_line": 60, "line": 71, "side": "RIGHT",
     "body": "note (non-blocking): this mirrors the retry logic in client.py:88."}
  ]
}
JSON
```

- `line` is the line number in the file on the given `side` (`RIGHT` = new version,
  `LEFT` = old). For multi-line comments add `start_line` (and `start_side` if it differs).
  The older `position` field counts lines in the diff instead; prefer `line`.
- Pass `commit_id` = the PR's current head, or comments may show as outdated.
- Comments must target lines that appear in the diff. Verify afterwards with
  `gh api repos/{owner}/{repo}/pulls/<n>/comments`.
- This endpoint triggers notifications; batch everything into one review.

## Collapsing generated files

Mark generated files so GitHub hides them by default in diffs (and excludes them from
language stats), in `.gitattributes`:

```text
api/generated/** linguist-generated
package-lock.json linguist-generated
```

Adding this to `.gitattributes` is itself a config change. Propose it to the user
rather than slipping it into a feature PR.

## Stacked PRs with gh-stack

GitHub stacked PRs (generally available since October 2026) are a chain of PRs where each targets
the branch below. Each PR shows only its layer's diff; branch protections and CI are
evaluated as if each PR targets the stack's base; merging a PR also merges everything
below it. `gh stack` is the CLI extension that manages them locally.

**Constraints that affect planning:**
- All branches must be in the **same repository**. Cross-fork stacks are not supported,
  so a typical open-source contribution from a fork cannot use them (see next section).
- Stacks are strictly linear: one parent, at most one child. Parallel work = separate stacks.
- No non-interactive reorder. Fixing order later means `unstack` and rebuild, so plan
  the layers before creating the stack.

**If the gh-stack agent skill is installed, use it for all mechanics.** Install it with
`gh skill install github/gh-stack`. Its essential rules, in case it isn't:

- Requires an authenticated `gh` and Git 2.36+. Install with `gh extension install github/gh-stack`.
  Set `git config rerere.enabled true`, and `git config remote.pushDefault origin` if the
  repo has several remotes.
- `gh stack` opens interactive prompts or full-screen UIs under a terminal and can hang an
  agent. Always use the non-interactive forms:

  | Use | Never run bare |
  |---|---|
  | `gh stack init <branch>...` | `gh stack init` |
  | `gh stack add <branch>` | `gh stack add` |
  | `gh stack view --json` | `gh stack view` |
  | `gh stack submit --auto` | `gh stack submit` |
  | `gh stack checkout <target>` | `gh stack checkout` |
  | `gh stack up` / `down` / `top` / `bottom` | `gh stack switch` |
  | `gh stack merge <pr-or-stack> --yes` | `gh pr merge` (can't merge a stack) |
  | (no safe form) | `gh stack modify` (UI only) |

- Core loop: create the stack *before* writing code, then for each layer stage only the
  files that belong to it (avoid `git add -A`), commit, and `gh stack add <next-layer>`.
  Finish with `gh stack submit --auto` (draft PRs; add `--open` for ready-for-review).
- To change a lower layer: check out the layer that owns the change, commit there,
  `gh stack rebase --upstack`, `gh stack push`, then `gh stack top`.
- Branch on exit codes, not on stderr text. Code 3 = rebase conflict: resolve, `git add`,
  `gh stack rebase --continue` (or `--abort`). Code 9 = stacks not enabled on the repo:
  tell the user. Non-interactive `gh stack sync` exits 0 with "Sync aborted" when local and
  remote stacks diverged, so check the output.
- `gh stack unstack` also removes the grouping on GitHub; `gh stack unstack --local`
  removes only local tracking.
- PR titles and bodies are auto-generated from commits. Rewrite each with `gh pr edit`
  so it meets the description bar and states its position in the stack.
- Branch names: follow repo conventions; otherwise `<topic>/<concern>`.
- Branches made with jj, Sapling or git-town can be published as a stack with
  `gh stack link <bottom> ... <top>`.

`gh stack <command> --help` is authoritative. `gh stack help <command>` prints only
top-level help.

**What goes in each layer** is this skill's job: one concern per layer, dependency order,
the one-sentence test, tests with the code they test, and a description per PR that
says what this layer does and where it sits in the stack.

**Review and merge order:** ask for review from the bottom when layers are tightly
coupled; independent layers with different reviewers can be reviewed in parallel. Merge
bottom-up (merging a mid-stack PR merges those below it).

## Stacking without gh-stack

When gh-stack isn't available, isn't wanted, or the contribution comes from a fork:

**Option A: one PR with a clean commit series.** Works when the repo merges with merge
commits or rebase-merge, and reviewers are willing to review commit by commit. Say so in
the description: "Review commit by commit; each builds and passes tests." Doesn't work in
squash-only repos (the series collapses into one commit).

**Option B: manual stacked PRs** (same repo only). PR 1 targets `main`; PR 2 targets
PR 1's branch; and so on. GitHub retargets the next PR when the base branch merges and is
deleted. In each description, say which PR it depends on. If the reviewer will see lower
commits in the diff (because a PR targets `main`), say "The first N commits are from
#<base PR>; review only the last one."

**Option C (forks): sequential PRs.** Open PR 1 from your fork. Keep later work on local
branches stacked on it and open each PR after the previous one merges. Mention the
upcoming parts in PR 1's description so reviewers see the plan.

**Keeping a local stack rebased (Git 2.38+):** `git rebase -i --update-refs main` from
the top branch rebases the whole chain and moves every intermediate branch pointer.
`git config rebase.updateRefs true` makes it the default. Check the todo list for refs
you didn't mean to move.

**Routing review fixes to the right commit:** stage the fixes, then run `git absorb`
(if installed) to create `fixup!` commits targeting the commits that last touched those
lines, then `git rebase -i --autosquash <base>`. Without git-absorb, use
`git commit --fixup=<sha>` per fix.

**ghstack** (one PR per local commit, for commit-centric workflows such as PyTorch) is
another option if the repo already uses it.

## Updating a PR during review

Projects differ:
- Some (for example LLVM) ask for **fix-up commits instead of force-pushes** during review,
  so earlier comments keep their context, and squash at merge using the PR description as
  the commit message.
- Stack tools **rebase and force-push** by design. GitHub's **Rebase stack** button keeps
  approvals when an otherwise unchanged stack is rebased onto a moved base; don't assume
  the same for every local rebase.
- Follow the contributing guide; if silent, ask the user. When you force-push, use
  `--force-with-lease`.

After pushing updates, reply to each addressed comment and post one top-level comment
handing the review back ("Updated: addressed all comments; one question for you on X").
Re-read the PR description and update it if the change has drifted.
