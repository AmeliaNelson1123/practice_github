# Exercise 2 - Your First Commit (Add, Delete, Rename)

[← Back to README](../../ReadMe.md) | [Reference: docs/03_commits.md](../../docs/03_commits.md)

## Background
The add → commit → push cycle is the foundation of working with Git. 

On top of that, Git can also track when you rename or delete files by using `git mv` and `git rm` instead of doing it outside of Git.

It is important to note that **if a file has previously been commited and pushed, it remains in the history**. It can be and feel very dangerous to actually remove files from git hub history, and it is easy to erase parts of the repository or other files unintentionally. Reference this url with care if needed: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository


## Goal
1. Create a new file in `data/processed/`, stage it, and commit it.
2. Rename it using `git mv`.
3. Delete it using `git rm`.
4. Push all three changes to GitHub.

## Challenge
Stage only *some* of your changes (not all of them) in a single commit, then commit the rest separately. This is how you keep your commits focused on one logical change at a time.

---

## Instructions

### Part A - Create and commit a file

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Create a new file | `echo "name,value" > data/processed/my_analysis.csv` | Navigate to `data/processed/` → **Add file** → **Create new file** |
| Name/add content | (done by the `echo` command above) | Type filename `my_analysis.csv`, add `name,value` as content |
| Check status | `git status` (shows "Untracked files") | - |
| Stage the file | `git add data/processed/my_analysis.csv` | (automatic on web) |
| Check status again | `git status` (now shows "Changes to be committed") | - |
| Commit | `git commit -m "Add my_analysis.csv to processed folder"` | Scroll to **Commit changes** → write message → commit |
| Push | `git push` | (automatic on web) |

### Part B - Rename the file

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Rename | `git mv data/processed/my_analysis.csv data/processed/survey_results.csv` | Open the file → ✏️ → click the filename at the top → type new name |
| Check status | `git status` (shows "renamed") | - |
| Commit | `git commit -m "Rename my_analysis.csv to survey_results.csv"` | Write commit message → commit |
| Push | `git push` | (automatic on web) |

> **Why `git mv` instead of just renaming in your file manager?**
> If you rename outside of Git, it sees a deletion of the old name and a new untracked file - it loses the connection between them. `git mv` handles the rename as a single tracked operation.

### Part C - Delete the file

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Delete | `git rm data/processed/survey_results.csv` | Open the file → **⋮** (three-dot menu) → **Delete file** |
| Check status | `git status` (shows "deleted") | - |
| Commit | `git commit -m "Remove survey_results.csv"` | Write commit message → commit |
| Push | `git push` | (automatic on web) |
