# Solutions - Exercise 9

## Terminal Solution

```bash
# === Scenario A: Unstage a file ===
# Edit ReadMe.md (add any line)
git add ReadMe.md
git status     # "Changes to be committed: modified: ReadMe.md"

git restore --staged ReadMe.md
git status     # "Changes not staged for commit: modified: ReadMe.md" (edit still in file!)
```

```bash
# === Scenario B: Discard edits ===
# Edit ReadMe.md (add a throwaway line)
git status     # "modified: ReadMe.md"

git restore ReadMe.md    # ⚠️ PERMANENT - edit is gone
git status     # clean
# Open ReadMe.md - the line is gone
```

```bash
# === Scenario C: Undo a local commit ===
# Edit ReadMe.md
git add ReadMe.md
git commit -m "oops, wrong commit"
git log --oneline  # "oops, wrong commit" is at the top

git reset HEAD~1   # undo the commit, keep changes
git log --oneline  # commit is gone
git status         # ReadMe.md is back as "modified" (unstaged)
```

```bash
# === Scenario D: Revert a pushed commit ===
# Edit ReadMe.md, commit, and push
git add ReadMe.md
git commit -m "bad commit"
git push

git log --oneline
# a1b2c3d (HEAD -> main, origin/main) bad commit
# ...

git revert a1b2c3d
# Git opens your editor with a pre-written commit message like:
# "Revert 'bad commit'"
# Save and close the editor (in VS Code: Ctrl+S, then close the terminal tab)

git push
git log --oneline
# f7e8d9c (HEAD -> main, origin/main) Revert "bad commit"
# a1b2c3d bad commit   <- still in history, but its changes are undone
# ...
```

## Web Solution

**Scenario A/B (Unstage/Discard):** Not directly available on the web - if you edit a file in the browser, the only way to "undo" is to edit it back to the original version manually.

**Scenario C (Undo unpushed commit):** Not possible on the web - the web auto-pushes every commit immediately.

**Scenario D (Revert pushed commit):**
1. Go to the **Commits** list (clock icon on the main branch page).
2. Find the commit you want to undo.
3. Click the **...** menu → **Revert** (or click into the commit and find the **Revert** button).
4. GitHub creates a new PR containing the revert - review and merge it.

## Key Takeaways
- `git restore --staged` is safe - it just un-stages, keeps your edits.
- `git restore <file>` is **destructive** - your unsaved edits are gone, no undo.
- `git reset HEAD~1` only works on commits you haven't pushed yet.
- `git revert` is the safe way to undo a pushed commit - it adds history rather than deleting it.
- When in doubt, ask: "Have I pushed this yet?" That determines which tool to use.
