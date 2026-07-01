# Exercise 12 - Bonus Challenges

[← Back to README](../../ReadMe.md)

## Background
These are standalone challenges for anyone who finishes the earlier exercises early or wants to go deeper. Each one covers a real-world Git skill that you'll eventually encounter on a research project or software team.

Complete them in any order. Solutions are in `Solutions.md`.

---

## Challenge 1 - Recover a Deleted Branch

**Scenario:** You deleted a branch before realizing you still needed a commit from it.

**Steps:**
1. Create a branch: `git switch -c feature/temp`
2. Make a commit on it: edit any file → `git commit -am "temporary work"`
3. Switch back to main: `git switch main`
4. Delete the branch: `git branch -D feature/temp`
5. Find the lost commit: `git reflog` - look for your commit message in the list
6. Copy the SHA and restore the branch: `git switch -c feature/temp <sha>`

**What is `git reflog`?** Git keeps a local log of every time HEAD moved, including to branches you deleted - for about 30 days.

---

## Challenge 2 - Cherry-pick a Commit

**Scenario:** Branch B has one great commit you want on branch A, but you're not ready to merge all of branch B.

**Steps:**
1. Create `feature/cherry-a` from main, make two commits.
2. Create `feature/cherry-b` from main, make two commits.
3. Note the SHA of one commit from `feature/cherry-b`: `git log --oneline feature/cherry-b`
4. Switch to `feature/cherry-a`: `git switch feature/cherry-a`
5. Apply just that one commit: `git cherry-pick <sha>`
6. `git log --oneline` - see the cherry-picked commit now on `feature/cherry-a`

---

## Challenge 3 - Interactive Rebase (Rewrite History Locally)

**Scenario:** Before pushing, you want to clean up your branch's last 4 messy commits into 1 clean commit.

> ⚠️ Only do this on commits you haven't pushed yet (or on your own branch only).

**Steps:**
1. Create a branch with 4 commits (edit a file 4 times, commit each time).
2. `git rebase -i HEAD~4` - opens an editor showing the last 4 commits.
3. In the editor: leave the first line as `pick`, change the other three from `pick` to `squash` (or just `s`).
4. Save and close - Git opens another editor for the combined commit message.
5. Write a clean message, save and close.
6. `git log --oneline` - see 4 commits → 1 clean commit.

---

## Challenge 4 - Stash Changes

**Scenario:** You're mid-edit and suddenly need to switch branches for something urgent - but your changes aren't ready to commit.

**Steps:**
1. Edit a file (don't commit).
2. `git status` - see the uncommitted change.
3. `git stash` - saves the edit away and restores a clean working directory.
4. `git status` - clean! You can now safely switch branches.
5. Do your other work on another branch, then switch back.
6. `git stash pop` - restores your saved edits.
7. `git stash list` - shows any stashes still saved (good to clean up when done).

---

## Challenge 5 - Git Tags and GitHub Releases

**Scenario:** You've finished a milestone version of your code and want to mark it permanently.

**Steps:**
1. Create a tag on the current commit: `git tag v1.0.0`
2. Push the tag to GitHub: `git push origin v1.0.0`
3. On GitHub: click **Releases** (right sidebar) → **Create a new release**.
4. Choose the tag `v1.0.0` from the dropdown.
5. Write release notes (what changed, what's new).
6. Click **Publish release**.
7. The release now appears as a permanent, downloadable snapshot of your code.

**List all tags:** `git tag`  
**Delete a tag locally:** `git tag -d v1.0.0`  
**Delete a tag on GitHub:** `git push origin --delete v1.0.0`

---

## Challenge 6 - Explore `git bisect` (Advanced)

**Scenario:** Something broke between commit A (good) and commit H (bad), and you have no idea which commit caused it.

`git bisect` does a binary search through your history to find the exact commit that introduced a bug.

```bash
git bisect start
git bisect bad HEAD          # current commit is bad
git bisect good <old-sha>    # this old commit was good
# Git checks out a commit in the middle - test it
git bisect good              # or: git bisect bad
# Repeat until Git identifies the exact commit that broke things
git bisect reset             # return to HEAD when done
```
