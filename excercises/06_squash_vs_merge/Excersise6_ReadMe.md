# Exercise 6 - Squash vs. Merge

[← Back to README](../../ReadMe.md) | [Reference: docs/05_merging.md](../../docs/05_merging.md)

## Background
When you merge a branch with many small "wip", "fix typo", "oops" commits, those all get carried into `main`'s history. Squash merging collapses all of them into one clean, well-named commit - making the main branch's history much easier to read.

## Goal
1. Create a branch with 4 messy commits.
2. Merge it into `main` using a **regular merge** - count how many commits appear.
3. Create another branch with the same number of commits.
4. Merge it using **squash and merge** - compare the history.

## Challenge
After both merges, run `git log --oneline` and `git log --graph --oneline --all` to compare the two histories side by side.

---

## Instructions

### Part 1 - Regular merge (preserves all commits)

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Start on main | `git switch main` | Branch dropdown → `main` |
| Create branch | `git switch -c feature/regular-merge` | Create `feature/regular-merge` |
| Commit 1 | Edit `ReadMe.md`, add line `Draft 1` → `git commit -m "wip: first draft"` | Edit, commit with message `wip: first draft` |
| Commit 2 | Change to `Draft 2` → `git commit -m "fix: small correction"` | Edit same line, commit `fix: small correction` |
| Commit 3 | Change to `Draft 3` → `git commit -m "actually fix it"` | Edit, commit `actually fix it` |
| Commit 4 | Change to `Final` → `git commit -m "final version"` | Edit, commit `final version` |
| Push | `git push origin feature/regular-merge` | (already on GitHub) |
| Open PR and merge | Open PR on GitHub → click **Merge pull request** → **Create a merge commit** | Same - choose **Create a merge commit** |
| View history | `git switch main && git pull && git log --oneline` | **main** → clock icon → commits list |

You should see **5 entries**: 4 branch commits + 1 merge commit.

### Part 2 - Squash merge (all commits become one)

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Create new branch | `git switch main && git switch -c feature/squash-merge` | Create `feature/squash-merge` from `main` |
| Make the same 4 commits | Same edits and messy commit messages as Part 1 | Same as above |
| Push | `git push origin feature/squash-merge` | (already on GitHub) |
| Open PR and merge | Open PR → **Merge pull request** dropdown → **Squash and merge** | Choose **Squash and merge** → write a clean message: `"Consolidate README draft edits"` → confirm |
| View history | `git switch main && git pull && git log --oneline` | Check commits list on `main` |

You should see **1 new entry**: the squash commit, with the clean message you wrote.

### Comparing the two

```bash
git log --oneline
# Part 1 added: merge commit + 4 messy commits
# Part 2 added: 1 clean commit
```

Which is better depends on context - see `docs/05_merging.md` for guidance.
