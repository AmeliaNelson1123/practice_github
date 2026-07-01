# Solutions - Exercise 3

## Terminal Solution

```bash
# Start on main
git switch main

# Create and work on feature/alice
git switch -c feature/alice
# Open ReadMe.md in your editor, add: "Alice was here"
git add ReadMe.md
git commit -m "Alice's edit"

# Back to main, then create feature/bob
git switch main
git switch -c feature/bob
# Open ReadMe.md in your editor, add: "Bob was here" (on a different line than Alice)
git add ReadMe.md
git commit -m "Bob's edit"

# Back to main, create feature/test
git switch main
git switch -c feature/test

# Visualize all branches
git log --graph --oneline --all

# Delete feature/test
git switch main               # can't delete the branch you're on
git branch -d feature/test

# Push alice and bob to GitHub
git push origin feature/alice
git push origin feature/bob
```

### What git log --graph --oneline --all should look like
```
* a1b2c3d (origin/feature/bob, feature/bob) Bob's edit
| * d4e5f6g (origin/feature/alice, feature/alice) Alice's edit
|/
* 7h8i9j0 (HEAD -> main, origin/main) <last commit on main>
```

### Challenge: Check branch tracking
```bash
git branch -vv
# Output shows each local branch, its remote counterpart, and how far ahead/behind
# * main          7h8i9j0 [origin/main] <message>
#   feature/alice a1b2c3d [origin/feature/alice] Alice's edit
#   feature/bob   d4e5f6g [origin/feature/bob] Bob's edit
```

## Web Solution

1. Click the branch dropdown → type `feature/alice` → **Create branch: feature/alice from main**.
2. Click `ReadMe.md` → ✏️ → add `Alice was here` at the bottom → **Commit changes** (ensure you're committing to `feature/alice`).
3. Click branch dropdown → `main`.
4. Repeat for `feature/bob` and `feature/test`.
5. To see branches visually: **Insights** (top nav) → **Network**.
6. Delete `feature/test`: **Code** tab → branch dropdown → **View all branches** → 🗑️ next to `feature/test`.

## Key Takeaways
- Branches are cheap - create them freely for any new piece of work.
- `git switch -c <name>` creates and switches in one step (the most common operation).
- `git log --graph --oneline --all` gives a compact visual of all branches at once.
- Always `git switch main` before creating a new branch - otherwise you branch off whatever branch you were on.
