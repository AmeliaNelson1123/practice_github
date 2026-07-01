# Exercise 3 - Branches

[← Back to README](../../ReadMe.md) | [Reference: docs/02_branches.md](../../docs/02_branches.md)

## Background
Branches let multiple people (or multiple features) be in progress at the same time without breaking each other's work, or constantly dealing with conflicting changes. `main` stays stable; everyone works on their own branch and merges when ready.

## Goal
1. Create three branches: `feature/alice`, `feature/bob`, and `feature/test`.
2. Switch between them and make a change on each of the first two.
3. Visualize all the branches to see how they diverge.
4. Delete `feature/test` (practice cleaning up a branch you don't need).

## Challenge
Push `feature/alice` and `feature/bob` to GitHub so they appear in the remote branch list, then check whether your local branches and remote branches are in sync with `git branch -vv`.

---

## Instructions

### Part 1 - Create and work on branches

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Make sure you're on main | `git switch main` | Click branch (dropdown button/selection) → select `main` |
| Create feature/alice and switch | `git switch -c feature/alice` | Branch dropdown → type `feature/alice` → **Create branch** |
| Edit a file | Open `ReadMe.md`, add a new line: `Alice was here` | Click `ReadMe.md` → ✏️ → add line |
| Commit the change | `git add ReadMe.md` → `git commit -m "Alice's edit"` | Scroll to **Commit changes** → write message → commit **to feature/alice** |
| Switch back to main | `git switch main` | Branch dropdown → `main` |
| Create feature/bob | `git switch -c feature/bob` | Branch dropdown → type `feature/bob` → **Create branch** |
| Edit a file | Open `ReadMe.md`, add a **different** line: `Bob was here` | Click `ReadMe.md` → ✏️ → add different line |
| Commit | `git add ReadMe.md` → `git commit -m "Bob's edit"` | **Commit changes** → commit to `feature/bob` |
| Switch back to main | `git switch main` | Branch dropdown → `main` |
| Create feature/test | `git switch -c feature/test` | Branch dropdown → type `feature/test` → **Create branch** |

> **Notice:** when you switch back to `main` and open `ReadMe.md`, you won't see Alice's or Bob's lines - those changes only exist on their respective branches!

### Part 2 - Visualize

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| See all branches | `git branch` | Branch dropdown (lists all branches) |
| Visual history graph | `git log --graph --oneline --all` | **Insights → Network** graph |

### Part 3 - Delete a branch

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Delete feature/test (local) | `git branch -d feature/test` | **Branches** page → 🗑️ next to `feature/test` |
| Push alice/bob to GitHub | `git push origin feature/alice` then `git push origin feature/bob` | Already there if you used the web |
| Confirm remote branches | `git branch -r` | Branch dropdown on GitHub |
