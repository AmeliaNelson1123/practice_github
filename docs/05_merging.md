# 05 - Merging (and Handling Conflicts)

[← Back to README](../ReadMe.md)

## Objective
Learn the difference between a regular merge and a squash merge, how to actually merge a branch, and how to resolve a merge conflict without panicking.

## What happens when you merge
Merging takes the changes from one branch and combines them into another (usually: your feature branch → `main`). Git figures out what changed on each side since they diverged and combines them automatically - *unless* both branches touched the same lines, in which case you get a **merge conflict** (more below).

## Merge strategies: merge vs. squash vs. rebase

| Strategy | What it does | When to use it |
| -------- | ------------- | --------------- |
| **Merge commit** | Keeps every individual commit from your branch, plus one new "merge commit" tying them together | When the individual commit history is meaningful and you want to preserve it |
| **Squash and merge** | Combines *all* commits from your branch into a single new commit on `main` | When your branch has messy "wip", "fix typo", "actually fix typo" commits you don't need preserved individually |
| **Rebase and merge** | Replays your branch's commits on top of `main` with no merge commit at all | When you want a perfectly linear history (more advanced - see `excercises/12_bonus_challenges/`) |

For most lab work, **squash and merge** keeps `main`'s history clean and easy to read - one entry per PR.

## How to merge

**Web:** open the PR → scroll to the bottom → click the dropdown next to the merge button to pick **Create a merge commit**, **Squash and merge**, or **Rebase and merge** → confirm.

**Terminal:**
```bash
git switch main
git merge feature/alice              # regular merge commit
git merge --squash feature/alice     # squash (then commit manually)
```

## What's a merge conflict?
A conflict happens when two branches changed the *same lines* of the *same file* in different ways, and Git can't guess which version you want. It's not an error - it just needs a human decision.

## Anatomy of a conflict
Git marks the conflicting section directly in the file:
```
<<<<<<< HEAD
This is what's currently on your branch (main).
=======
This is what's coming in from the other branch.
>>>>>>> feature/alice
```
- Everything between `<<<<<<<` and `=======` is **your current branch's** version.
- Everything between `=======` and `>>>>>>>` is the **incoming** version.

## Resolving a conflict, step by step

**Terminal:**
1. Run the merge - Git tells you which files conflict.
2. Open each conflicted file, decide what the final version should look like, and delete the `<<<<<<<` `=======` `>>>>>>>` markers entirely.
3. Stage the resolved file: `git add <file>`
4. Finish the merge: `git commit` (Git pre-fills a merge commit message for you).
5. If you change your mind partway through: `git merge --abort` to bail out and start over.

**Web:** if the conflict is simple, GitHub shows a **Resolve conflicts** button right on the PR page, with a built-in editor that highlights both sides - edit it directly in the browser and click **Mark as resolved**. For complex conflicts, GitHub will ask you to resolve it locally in the terminal instead.

## Quick reference
| Task | Terminal |
| ---- | -------- |
| Merge a branch | `git merge <branch>` |
| Squash merge | `git merge --squash <branch>` |
| Abort a messy merge | `git merge --abort` |
| Mark a conflict resolved | `git add <file>` then `git commit` |

## Try it
`excercises/05_merge_conflicts/` gives you a real conflict to resolve. `excercises/06_squash_vs_merge/` compares the two strategies and shows how to inspect history afterward.

**Up next:** `06_github_actions.md`
