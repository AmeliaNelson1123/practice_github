# Exercise 5 - Merge Conflicts

[← Back to README](../../ReadMe.md) | [Reference: docs/05_merging.md](../../docs/05_merging.md)

## Background
A merge conflict happens when two branches change the **same lines** of the **same file** in different ways. Git marks the disagreement directly in the file and asks you to decide what the final version should be. This sounds scary, but it's a completely normal part of collaboration - and resolving it is a learnable skill.

## Goal
1. Intentionally create a merge conflict by having two branches edit the same line.
2. Merge one branch into `main` first.
3. Attempt to merge the second branch - Git stops and reports a conflict.
4. Resolve the conflict by editing the file and removing the conflict markers.
5. Finish the merge with a commit.

## Challenge
After resolving, use `git log --oneline` to confirm that both branches' changes appear in the final history.

---

## Instructions

### Part 1 - Set up the conflict

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Start fresh on main | `git switch main` && `git pull` | Make sure you're viewing `main` |
| Create branch A | `git switch -c feature/conflict-a` | Branch dropdown → type `feature/conflict-a` → **Create branch** |
| Edit the SAME line | Open `ReadMe.md`, change the **first line** to: `# Welcome to Alice's Introduction to GitHub` | Open `ReadMe.md` → ✏️ → change the first line |
| Commit | `git add ReadMe.md` → `git commit -m "Alice retitles README"` | **Commit changes** on `feature/conflict-a` |
| Push | `git push origin feature/conflict-a` | (already on GitHub) |
| Back to main | `git switch main` | Branch dropdown → `main` |
| Create branch B | `git switch -c feature/conflict-b` | Branch dropdown → type `feature/conflict-b` → **Create branch** |
| Edit the SAME line | Change the **first line** to: `# Welcome to Bob's Introduction to GitHub` | Open `ReadMe.md` → ✏️ → change the **same** first line differently |
| Commit | `git add ReadMe.md` → `git commit -m "Bob retitles README"` | **Commit changes** on `feature/conflict-b` |
| Push | `git push origin feature/conflict-b` | (already on GitHub) |

### Part 2 - Merge branch A first (no conflict yet)

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Open PR for conflict-a | Push, then open PR on GitHub | **Pull requests → New pull request** → base: `main`, compare: `feature/conflict-a` |
| Merge it | Merge on web → then `git switch main && git pull` | Click **Merge pull request** → **Confirm** |

### Part 3 - Try to merge branch B (conflict!)

**Terminal:**
```bash
git switch main
git pull                         # get Alice's merged changes
git merge feature/conflict-b     # CONFLICT!
```

Git will report:
```
CONFLICT (content): Merge conflict in ReadMe.md
Automatic merge failed; fix conflicts and then commit the result.
```

Open `ReadMe.md` - you'll see:
```
<<<<<<< HEAD
# Welcome to Alice's Introduction to GitHub
=======
# Welcome to Bob's Introduction to GitHub
>>>>>>> feature/conflict-b
```

**Web:** Open a PR for `feature/conflict-b → main`. GitHub shows a banner: *"This branch has conflicts that must be resolved."* Click **Resolve conflicts**.

### Part 4 - Resolve the conflict

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Edit the conflict | Open the file, delete the `<<<<<<<`, `=======`, `>>>>>>>` lines and write the final version you want, e.g. `# Welcome to our Introduction to GitHub` | Edit the file in GitHub's conflict editor; remove the markers and pick the final text |
| Mark resolved | `git add ReadMe.md` | Click **Mark as resolved** → **Commit merge** |
| Finish merge | `git commit -m "Resolve merge conflict in README title"` | Then merge the PR normally |
| Push | `git push` | (done) |
