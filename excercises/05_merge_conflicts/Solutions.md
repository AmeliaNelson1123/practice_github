# Solutions - Exercise 5

## Terminal Solution

```bash
# Setup
git switch main && git pull

# Branch A
git switch -c feature/conflict-a
# Edit ReadMe.md: change line 1 to "# Welcome to Alice's Introduction to GitHub"
git add ReadMe.md
git commit -m "Alice retitles README"
git push origin feature/conflict-a

# Back to main, then Branch B
git switch main
git switch -c feature/conflict-b
# Edit ReadMe.md: change line 1 to "# Welcome to Bob's Introduction to GitHub"
git add ReadMe.md
git commit -m "Bob retitles README"
git push origin feature/conflict-b
```

```bash
# Merge branch A into main via GitHub PR (web), then:
git switch main
git pull                         # now main has "# Welcome to Alice's..."

# Try to merge B - CONFLICT
git merge feature/conflict-b
# Output: CONFLICT (content): Merge conflict in ReadMe.md
```

Open `ReadMe.md`. You'll see this section:
```
<<<<<<< HEAD
# Welcome to Alice's Introduction to GitHub
=======
# Welcome to Bob's Introduction to GitHub
>>>>>>> feature/conflict-b
```

Edit it to the version you want - for example:
```
# Welcome to our Introduction to GitHub
```
(delete all three marker lines - `<<<<<<<`, `=======`, `>>>>>>>`)

```bash
git add ReadMe.md
git commit -m "Resolve merge conflict in README title"
git push
```

Verify with:
```bash
git log --oneline
# Shows: resolve commit, Alice's commit, previous history
```

## Web Solution

1. Create `feature/conflict-a` on web → edit first line of `ReadMe.md` → commit.
2. Create `feature/conflict-b` on web → edit **same** first line differently → commit.
3. Open PR for `conflict-a → main` → merge it.
4. Open PR for `conflict-b → main` → GitHub shows red conflict banner.
5. Click **Resolve conflicts** → GitHub's editor highlights both versions.
6. Delete the marker lines (`<<<`, `===`, `>>>`) and keep the version you want.
7. Click **Mark as resolved** → **Commit merge** → **Merge pull request**.

## Key Takeaways
- Conflicts aren't errors - they're Git asking for your decision.
- The three markers always have the same structure: `HEAD` = current branch, bottom = incoming branch.
- You must delete ALL three marker lines (`<<<<`, `====`, `>>>>`) - leaving any of them in the file will break things.
- `git merge --abort` cancels the whole merge and puts you back to where you started if you get overwhelmed.
