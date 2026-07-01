# Exercise 4 - Pull Requests

[← Back to README](../../ReadMe.md) | [Reference: docs/04_pull_requests.md](../../docs/04_pull_requests.md)

## Background
A Pull Request (PR) is how changes move from a feature branch into `main` on GitHub. It gives your team a place to review the diff, leave comments, and approve before anything merges. Even solo, it creates a paper trail and runs your CI checks automatically.

## Goal
1. Open a PR from `feature/alice` → `main`.
2. Leave an inline comment on the diff.
3. Approve the PR (or have a classmate approve it).
4. Merge using **Squash and merge**, then delete the branch.

## Prerequisites
Complete Exercise 3 so that `feature/alice` exists and is pushed to GitHub.

## Challenge
Use the GitHub CLI in the terminal to open the PR without touching the browser at all: `gh pr create --base main --head feature/alice --title "..." --body "..."`.

---

## Instructions

### Part 1 - Open the Pull Request

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Ensure branch is pushed | `git push -u origin feature/alice` | (already on GitHub if you used the web) |
| Open the PR | Terminal prints a URL - open it in your browser, **or** use `gh pr create` (GitHub CLI) | Go to **Pull requests** tab → **New pull request** |
| Set base/compare | - | **base:** `main` ← **compare:** `feature/alice` |
| Write description | - | Fill in title + description using the PR template that appears |
| Create | - | Click **Create pull request** |

A good PR title: `"Add Alice's lab member edit to README"`.  
A good description: What changed (`Added "Alice was here" to the README`), and why (practicing the PR workflow).

### Part 2 - Review the PR

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| See the diff | - | Click **Files changed** tab |
| Leave an inline comment | - | Hover over any changed line → click the **+** that appears → type a comment → **Add single comment** |
| Submit your review | - | Click **Review changes** (top right of Files changed) → choose **Approve** → **Submit review** |

> If working solo: you can leave a comment and then immediately approve your own PR. In a lab setting, swap PRs with a classmate.

### Part 3 - Merge and clean up

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Merge | - | Click the dropdown arrow on **Merge pull request** → select **Squash and merge** → **Confirm squash and merge** |
| Delete the branch | - | Click **Delete branch** (shown right after merging) |
| Pull the merged changes locally | `git switch main` → `git pull` | - |
