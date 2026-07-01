# Exercise 9 - Recovering Mistakes

[← Back to README](../../ReadMe.md) | [Reference: docs/09_good_git_habits.md](../../docs/09_good_git_habits.md)

## Background
Everyone accidentally stages the wrong file, commits too early, or pushes something broken. Git is designed to let you undo almost anything - **as long as you know which recovery tool to reach for**. The key distinction is: have you pushed yet?

## Goal
Practice four recovery scenarios from least to most "serious":
- **Scenario A** - Unstage a file you didn't mean to stage.
- **Scenario B** - Discard edits you made to a file (⚠️ permanent loss of that edit).
- **Scenario C** - Undo a commit you haven't pushed yet.
- **Scenario D** - Safely undo a commit you already pushed.

---

## Instructions

### Scenario A - Unstage a file

| Task | Terminal |
| ---- | -------- |
| Edit `ReadMe.md` | Open in editor, add any line |
| Stage it by accident | `git add ReadMe.md` |
| Check status | `git status` - shows "Changes to be committed" |
| Unstage it | `git restore --staged ReadMe.md` |
| Check status again | `git status` - now shows "Changes not staged for commit" (edit still in file) |

### Scenario B - Discard file edits entirely

> ⚠️ **This is not undoable.** The edit in your file will be permanently gone.

| Task | Terminal |
| ---- | -------- |
| Edit `ReadMe.md` | Open in editor, add a line you want to throw away |
| Check status | `git status` - "modified: ReadMe.md" |
| Discard the edit | `git restore ReadMe.md` |
| Check file | Open `ReadMe.md` - the edit is gone |

### Scenario C - Undo a local (unpushed) commit

| Task | Terminal |
| ---- | -------- |
| Make an edit | Edit any file |
| Commit it | `git commit -am "oops, wrong commit"` |
| View history | `git log --oneline` - see the commit at top |
| Undo the commit (keep changes in file) | `git reset HEAD~1` |
| Check log | `git log --oneline` - commit is gone |
| Check status | `git status` - the edit is back as an unstaged change |

> `HEAD~1` means "one commit before the current HEAD." Use `HEAD~2` to undo the last two commits.

### Scenario D - Undo a pushed commit safely

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Make a change and push | Edit a file → `git commit -am "bad commit"` → `git push` | Edit a file → commit on web |
| Get the commit SHA | `git log --oneline` → copy the SHA (e.g. `a1b2c3d`) | Click the commit clock → click the commit → copy SHA from URL |
| Revert it | `git revert a1b2c3d` (opens editor for commit message - save and close) | Find the commit → click **Revert** button → GitHub creates a PR with the revert |
| Push the revert | `git push` | Merge the revert PR |
| View log | `git log --oneline` - see BOTH the bad commit and the revert commit | Check commit history on main |

> `git revert` does NOT erase the bad commit - it adds a new commit that undoes the changes. This is important because it keeps history honest and doesn't break other people's branches.

### When to use which

| Situation | Tool |
| --------- | ---- |
| Staged but not committed | `git restore --staged <file>` |
| Edited but not staged | `git restore <file>` ⚠️ (destructive) |
| Committed but NOT pushed | `git reset HEAD~1` |
| Committed AND pushed | `git revert <sha>` |
