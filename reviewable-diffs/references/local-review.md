# Local, commit-by-commit review

Use this when the user wants to review your work on their machine before anything is
pushed, as in pair programming. The principle is the same as a PR stack: the user
reviews one small, logical change at a time, in order.

## Contents

- [Prepare the series](#prepare-the-series)
- [Review with tuicr](#review-with-tuicr)
- [Review without tuicr](#review-without-tuicr)
- [Applying the feedback](#applying-the-feedback)

## Prepare the series

1. Commit each logical change separately, following the splitting rules in SKILL.md.
   Each commit builds and passes tests.
2. Run `scripts/diff_report.py <base>..HEAD` and fix or explain the flags.
3. Give the user a short walkthrough: the list of commits (summary lines), the suggested
   reading order, and for each commit what to look at closely. Keep it in chat or in the
   commit messages, not in a separate file, unless the user asks.

## Review with tuicr

tuicr is a terminal UI for reviewing diffs with line, range and file comments, and it
exports structured comments an agent can read. If the tuicr agent skill is installed,
follow it for session handling. Key points:

- **Scope each session to one commit or a short range** so the user reviews in the same
  chunks as a PR stack: `tuicr -r <sha>~1..<sha>` for one commit (git range syntax; jj
  repos take a jj revset), `tuicr -r <base>..HEAD` for
  the whole series, `tuicr -w` for uncommitted work, `tuicr pr <n>` for a GitHub PR.
  Always pass a scope explicitly so the user isn't left choosing one in the UI.
- **Launching:** inside tmux, Zellij, cmux, Rex or Herdr, the tuicr skill's wrapper
  scripts open a review pane. Otherwise ask the user to start tuicr and tell you when
  it's running. Use a long command timeout: the tmux, Zellij and Herdr wrappers wait
  until the user closes the UI.
- **Reading feedback:** `tuicr review list --repo <path>` finds the session slug;
  `tuicr review comments --repo <path> --session <slug>` returns JSON with path, line
  range, side, type and content for each comment. There is no push notification: read
  when the user says they're done, or poll about every 30 seconds while you wait.
  Zero comments with `reviewed_count == file_count` means "nothing to flag." Fewer
  reviewed files means ask whether they finished or saved to another session.
- **Comment types** (`issue`, `suggestion`, `note`, `praise`) exist only if the user
  configured them. Untyped comments are the default, so read the content.
- **Don't add your own comments to a user-led review session**, and don't pre-review your
  own patch there. Put author notes in commit messages or chat instead. Only write
  comments with `tuicr review add ... --username "<agent name>"` when the user asks you to
  review, and then verify each comment landed on a line the diff shows (a line outside
  the diff is stored but never displayed).
- `.tuicrignore` hides files from review. Suggest it for generated files rather than
  editing it unasked.

## Review without tuicr

Show one commit at a time and wait for the user's response before the next:

```bash
git log --oneline <base>..HEAD               # the series
git show --stat --patch <sha>                # one commit, with its message
git diff <base>..HEAD -- <path>              # one file across the series
git range-diff <old-base>..<old-head> <new-base>..<new-head>   # what changed between revisions
```

`git range-diff` is the best way to show the user what you changed in response to their
feedback after rewriting commits.

## Applying the feedback

- Map each comment to the commit that owns the line. Fix it there with
  `git commit --fixup=<sha>` (or `git absorb`), then `git rebase -i --autosquash <base>`.
- Re-run tests at every commit (`git rebase -x "<test command>" <base>`).
- Report back per comment: what changed, or why you didn't change it. Then offer the
  next review round with a `git range-diff` or a fresh tuicr session.
