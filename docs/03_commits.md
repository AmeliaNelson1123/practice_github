# 03 - Commits

[← Back to README](../ReadMe.md)

## Objective
Understand what a commit actually is, how the staging area works, and how to write commit messages your future self (and labmates) will thank you for.

## What is a commit?
A commit is a saved snapshot of your project at a point in time, plus a message describing what changed and why. Every commit has a unique ID (a "SHA," e.g. `a1b2c3d`) so it can always be referenced, compared, or reverted to later.

Commits are cheap - make a lot of small ones rather than one giant one. A good rule of thumb: **one commit = one logical change**. "Add data-cleaning function" is a commit. "Add data-cleaning function AND fix typo in README AND update plot colors" should probably be three.

## The staging area (why `git add` exists)
Git has three "zones" your changes pass through:

```
Working directory  ──git add──>  Staging area  ──git commit──>  Repository history
  (your edits)                  (what will be                  (permanent snapshot)
                                  in the next commit)
```

This middle step means you get to choose exactly which changes go into a commit, even if you've edited five files but only want to save two of them right now.

```bash
git status              # see what's changed, staged vs. unstaged
git add <file>           # stage a specific file
git add .                 # stage everything in the current folder
git diff                  # see unstaged changes, line by line
git diff --staged         # see what's about to be committed
```

## Making the commit
```bash
git commit -m "Add data-cleaning function for raw survey CSVs"
```

For a longer explanation, drop `-m` and Git will open your default editor for a multi-line message:
```
Add data-cleaning function for raw survey CSVs

Strips whitespace and standardizes column names so downstream
scripts don't have to special-case inconsistent headers.
```

## Writing good commit messages
- Use the **imperative mood**: "Add", "Fix", "Remove" - not "Added", "Fixes", "Removing".
- Say **why**, not just what, when it's not obvious from the diff itself.
- Keep the first line under ~50 characters; add detail below it if needed.

| 👎 Bad | 👍 Good |
| ------ | ------- |
| `update` | `Fix off-by-one error in date range filter` |
| `fixed stuff` | `Handle empty CSV input without crashing` |
| `asdkfj` | `Add unit tests for cleaning pipeline` |
| `final final v2 ACTUAL final` | *(just commit more often instead!)* |

## Viewing history
```bash
git log                  # full history
git log --oneline        # one line per commit
git show <sha>           # see exactly what a specific commit changed
```

## On the web
Editing a file in the browser and scrolling to the bottom shows a commit message box (title + optional description) before you click **Commit changes**. You can also choose **Commit directly to the `<branch>` branch** or **Create a new branch... and start a pull request**, which is the web's version of `git switch -c` + commit.

## Quick reference
| Task | Terminal |
| ---- | -------- |
| See changes | `git status`, `git diff` |
| Stage changes | `git add <file>` / `git add .` |
| Commit | `git commit -m "message"` |
| View history | `git log --oneline` |
| Inspect one commit | `git show <sha>` |

## Try it
`excercises/02_first_commit/` walks through adding, committing, deleting (`git rm`), and renaming (`git mv`) files.

**Up next:** `04_pull_requests.md`
