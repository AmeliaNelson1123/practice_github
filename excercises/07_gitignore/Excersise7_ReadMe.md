# Exercise 7 - .gitignore

[← Back to README](../../ReadMe.md) | [Reference: .gitignore](../../.gitignore) | [Reference: docs/09_good_git_habits.md](../../docs/09_good_git_habits.md)

## Background
Some files should **never** be tracked by Git: credentials, sensitive data, generated output, OS junk files. The `.gitignore` file tells Git to pretend they don't exist. It's one of the most important habits to build - once a file is pushed, it's in the history even after you delete it.

## Goal
1. Explore the patterns already in this repo's `.gitignore` file.
2. Add new patterns: `.env`, `data/raw/`, `*.xlsx`, `__pycache__/`, and `output/`.
3. Verify each pattern actually works by creating test files and checking `git status`.
4. Practice recovering from an accidentally staged sensitive file.

## Files to work with
- `data/same_name_ignore.csv` and `data/same_name_ignore.txt` - already ignored by `data/same_name_ignore` (no extension) in .gitignore
- `data/files_to_ignore_storage/` - already ignored
- `data/raw/sensitive_document.csv` - should be ignored by `data/raw/`

---

## Instructions

### Part 1 - Understand existing patterns

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Read the .gitignore | `cat .gitignore` | Click `.gitignore` in the file browser |
| Check which data files are ignored | `git status` - notice `data/same_name_ignore.*` and `data/files_to_ignore_storage/` don't appear | Same |
| Try to stage an ignored file | `git add data/same_name_ignore.csv` - Git refuses with "The following paths are ignored" | - |

### Part 2 - Add new patterns to .gitignore

Open `.gitignore` in your editor and add these lines at the bottom:

```
# Sensitive credentials - never commit these
.env

# Raw/sensitive data folder
data/raw/

# Any Excel file anywhere in the repo
*.xlsx

# Python cache files
__pycache__/

# Generated output that can be recreated
output/
```

Save and verify:

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Create a fake .env | `echo "API_KEY=abc123_do_not_commit" > .env` | (terminal only for this test) |
| Check status | `git status` - `.env` should NOT appear (ignored!) | - |
| Create a fake xlsx | `touch report.xlsx` | - |
| Check status | `git status` - `report.xlsx` should NOT appear | - |
| Commit .gitignore | `git add .gitignore` → `git commit -m "Add .env, raw data, and output ignore patterns"` → `git push` | Edit .gitignore on web, commit |

### Part 3 - Recover from accidentally staged sensitive file

| Task | Terminal | Notes |
| ---- | -------- | ----- |
| Temporarily remove `data/raw/` from .gitignore | Comment it out or delete the line | (so Git sees the file) |
| Stage it by accident | `git add data/raw/sensitive_document.csv` | |
| See it in staging | `git status` - shown as "new file" | Oh no! |
| Remove from staging (safe) | `git rm --cached data/raw/sensitive_document.csv` | Does NOT delete the file - just un-stages it |
| Verify | `git status` - file is back to "Untracked" | |
| Restore .gitignore | Put `data/raw/` back in .gitignore | Now it disappears from git status again |
| Commit the restored .gitignore | `git add .gitignore` → `git commit` → `git push` | |

> ⚠️ **If you had already pushed the file:** `git rm --cached` removes it from future commits, but it's still in the git history. You'd need more advanced steps to fully purge it. That's why preventing it with .gitignore upfront matters!
