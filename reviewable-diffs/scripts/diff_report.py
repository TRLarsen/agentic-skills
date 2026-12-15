#!/usr/bin/env python3
"""Report how reviewable each commit (or the working tree) is.

Usage:
  python diff_report.py                  # commits in <merge-base with main>..HEAD
  python diff_report.py main..HEAD       # any revision range
  python diff_report.py --worktree       # uncommitted changes (git diff HEAD)
  python diff_report.py --staged         # staged changes only
  python diff_report.py --json main..HEAD

For each change it prints raw +/- counts, a "review weight" that discounts
things reviewers can check quickly (whole-file deletions, lockfiles, files
marked linguist-generated), the production-code share of that weight, and
flags worth acting on before asking for review.

The thresholds are heuristics from published guidance, not rules:
~100 changed lines is usually fine, >400 lines of production code is a
common split trigger, ~1000 lines is usually too large. Repository and
reviewer conventions take precedence.

Requires only git and Python 3.8+. Read-only: never modifies the repo.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import subprocess
import sys
from dataclasses import dataclass, field, asdict

EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"

LOCK_AND_GENERATED = [
    "package-lock.json", "npm-shrinkwrap.json", "yarn.lock", "pnpm-lock.yaml",
    "bun.lockb", "Cargo.lock", "poetry.lock", "uv.lock", "Pipfile.lock",
    "Gemfile.lock", "composer.lock", "go.sum", "flake.lock", "*.min.js",
    "*.min.css", "*_pb2.py", "*_pb2_grpc.py", "*.pb.go", "*.generated.*",
    "*/generated/*", "*/__generated__/*", "*.snap",
]
BUILD_AND_CONFIG = [
    "package.json", "pyproject.toml", "setup.py", "setup.cfg",
    "requirements*.txt", "Cargo.toml", "go.mod", "Gemfile", "pom.xml",
    "*.gradle", "*.gradle.kts", "Makefile", "*.mk", "CMakeLists.txt",
    "*.cmake", "BUILD", "BUILD.bazel", "WORKSPACE", "*.bzl", "Dockerfile",
    "*.dockerfile", "docker-compose*.yml", "docker-compose*.yaml",
    ".github/workflows/*", ".gitlab-ci.yml", ".circleci/*", "Jenkinsfile",
    "tsconfig*.json", ".eslintrc*", "eslint.config.*", ".prettierrc*",
    "webpack.config.*", "vite.config.*", ".gitattributes", ".gitignore",
    "*.tf", "*.tfvars", "Chart.yaml", "values*.yaml", ".env*",
]
TEST_PATTERNS = [
    "test/*", "tests/*", "*/test/*", "*/tests/*", "__tests__/*",
    "*/__tests__/*", "spec/*", "*/spec/*", "test_*.py", "*/test_*.py",
    "*_test.py", "*_test.go", "*.test.*", "*.spec.*", "*Test.java",
    "*Tests.java", "*Test.kt", "*_spec.rb", "*Tests.cs", "*Test.cs",
]


def git(*args: str) -> str:
    result = subprocess.run(["git", *args], capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{result.stderr.strip()}")
    return result.stdout


def matches(path: str, patterns: list[str]) -> bool:
    name = path.rsplit("/", 1)[-1]
    return any(fnmatch.fnmatch(path, p) or fnmatch.fnmatch(name, p) for p in patterns)


def linguist_generated(paths: list[str]) -> set[str]:
    """Paths the working tree's .gitattributes marks linguist-generated."""
    if not paths:
        return set()
    out = subprocess.run(
        ["git", "check-attr", "linguist-generated", "--stdin"],
        input="\n".join(paths), capture_output=True, text=True,
    ).stdout
    flagged = set()
    for line in out.splitlines():
        path, _, value = line.rpartition(": ")
        path = path.rsplit(": linguist-generated", 1)[0]
        if value.strip() in ("set", "true"):
            flagged.add(path)
    return flagged


def parse_numstat(text: str) -> list[tuple[int, int, str]]:
    rows = []
    for line in text.splitlines():
        if not line.strip():
            continue
        added, deleted, path = line.split("\t", 2)
        if "=>" in path:  # rename: keep the new path
            if "{" in path:
                pre, rest = path.split("{", 1)
                mid, post = rest.split("}", 1)
                path = pre + mid.split(" => ")[-1] + post
            else:
                path = path.split(" => ")[-1]
            path = path.replace("//", "/")
        a = 0 if added == "-" else int(added)  # "-" means binary
        d = 0 if deleted == "-" else int(deleted)
        rows.append((a, d, path))
    return rows


@dataclass
class Report:
    label: str
    subject: str
    files: int = 0
    added: int = 0
    deleted: int = 0
    weight: int = 0
    production_weight: int = 0
    test_weight: int = 0
    discounted: list[str] = field(default_factory=list)
    build_config_files: list[str] = field(default_factory=list)
    whitespace_only_lines: int = 0
    flags: list[str] = field(default_factory=list)


def analyse(label: str, subject: str, diff_args: list[str]) -> Report:
    rows = parse_numstat(git("diff", "--numstat", "-M", *diff_args))
    rows_w = {p: (a, d) for a, d, p in parse_numstat(git("diff", "--numstat", "-M", "-w", *diff_args))}
    deleted_files = set(git("diff", "--name-only", "--diff-filter=D", *diff_args).split())
    generated = linguist_generated([p for _, _, p in rows])

    r = Report(label=label, subject=subject, files=len(rows))
    for a, d, path in rows:
        r.added += a
        r.deleted += d
        if path in deleted_files:
            w = 1
            r.discounted.append(f"{path} (whole-file deletion)")
        elif path in generated or matches(path, LOCK_AND_GENERATED):
            w = 1
            r.discounted.append(f"{path} (lockfile/generated)")
        else:
            w = a + d
        r.weight += w
        if matches(path, TEST_PATTERNS):
            r.test_weight += w
        else:
            r.production_weight += w
        if matches(path, BUILD_AND_CONFIG):
            r.build_config_files.append(path)
        aw, dw = rows_w.get(path, (a, d))
        if path not in deleted_files:
            r.whitespace_only_lines += max(0, (a + d) - (aw + dw))

    functional = r.weight - r.whitespace_only_lines
    if r.weight >= 1000:
        r.flags.append("very large (~1000+ weighted lines): split unless reviewers agreed in advance")
    elif r.production_weight > 400:
        r.flags.append("over ~400 production lines: look for a split")
    if r.files > 25:
        r.flags.append(f"{r.files} files: wide changes are harder to hold in mind even when lines are few")
    if r.whitespace_only_lines >= 20 and functional > 0 and r.whitespace_only_lines * 4 >= functional:
        r.flags.append(
            f"~{r.whitespace_only_lines} whitespace-only line changes mixed with ~{functional} functional ones: "
            "move formatting to its own change or revert it")
    elif r.whitespace_only_lines >= 20 and functional <= 0:
        r.flags.append("formatting-only change: say so in the summary line so reviewers can skim it")
    if r.build_config_files:
        r.flags.append("touches build/config/dependency files: explain these explicitly in the description")
    if r.production_weight >= 20 and r.test_weight == 0:
        r.flags.append("production code with no test changes: fine for pure refactors with existing coverage; "
                       "otherwise say why in the test plan")
    if r.discounted and len(r.discounted) == r.files:
        r.flags.append("all changes are deletions/generated: say how to regenerate or verify")
    return r


def default_range() -> str:
    for base in ("origin/main", "main", "origin/master", "master"):
        ok = subprocess.run(["git", "rev-parse", "--verify", "--quiet", base],
                            capture_output=True).returncode == 0
        if ok:
            mb = git("merge-base", base, "HEAD").strip()
            return f"{mb}..HEAD"
    sys.exit("Could not find main/master; pass a range such as base..HEAD")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("range", nargs="?", help="revision range, e.g. main..HEAD")
    ap.add_argument("--worktree", action="store_true", help="report uncommitted changes vs HEAD")
    ap.add_argument("--staged", action="store_true", help="report staged changes only")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()

    reports: list[Report] = []
    if args.worktree:
        reports.append(analyse("worktree", "uncommitted changes", ["HEAD"]))
    elif args.staged:
        reports.append(analyse("staged", "staged changes", ["--cached"]))
    else:
        rng = args.range or default_range()
        commits = git("rev-list", "--reverse", rng).split()
        if not commits:
            sys.exit(f"No commits in {rng}")
        for sha in commits:
            parents = git("rev-list", "--parents", "-n", "1", sha).split()[1:]
            base = parents[0] if parents else EMPTY_TREE
            subject = git("log", "-1", "--format=%s", sha).strip()
            reports.append(analyse(sha[:10], subject, [base, sha]))
        if len(commits) > 15:
            print(f"note: {len(commits)} commits; consider landing the series in batches "
                  "(the kernel guidance suggests roughly 15 at a time)\n", file=sys.stderr)

    if args.json:
        print(json.dumps([asdict(r) for r in reports], indent=2))
        return
    for r in reports:
        print(f"{r.label}  {r.subject}")
        print(f"  files {r.files}  +{r.added} -{r.deleted}  weight {r.weight} "
              f"(production {r.production_weight}, tests {r.test_weight})")
        for item in r.discounted:
            print(f"  discounted: {item}")
        for flag in r.flags:
            print(f"  ! {flag}")
        print()


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:  # e.g. piped into `head`
        sys.exit(0)
