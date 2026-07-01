# Solutions - Exercise 6

## Terminal Solution

```bash
# === Part 1: Regular merge ===
git switch main
git switch -c feature/regular-merge

# Make 4 messy commits
# (Edit ReadMe.md each time - change one line each time)
git add ReadMe.md && git commit -m "wip: first draft"
git add ReadMe.md && git commit -m "fix: small correction"
git add ReadMe.md && git commit -m "actually fix it"
git add ReadMe.md && git commit -m "final version"

git push origin feature/regular-merge
# Open PR on GitHub → Merge pull request → "Create a merge commit"

git switch main
git pull
git log --oneline
# => <merge commit sha>  Merge pull request #N from feature/regular-merge
# => <sha>  final version
# => <sha>  actually fix it
# => <sha>  fix: small correction
# => <sha>  wip: first draft
# => ... (previous history)
```

```bash
# === Part 2: Squash merge ===
git switch main
git switch -c feature/squash-merge

# Same 4 messy commits
git add ReadMe.md && git commit -m "wip: first draft"
git add ReadMe.md && git commit -m "fix: small correction"
git add ReadMe.md && git commit -m "actually fix it"
git add ReadMe.md && git commit -m "final version"

git push origin feature/squash-merge
# Open PR on GitHub → "Squash and merge" → write clean message: "Consolidate README draft edits"

git switch main
git pull
git log --oneline
# => <sha>  Consolidate README draft edits
# => ... (previous history - no trace of the 4 messy commits!)
```

### Bonus: graph view
```bash
git log --graph --oneline --all
# Shows visually how Part 1 has a merge node, Part 2 is a straight line
```

## Web Solution

1. Create a branch → make 4 separate edits + commits (each via the pencil → edit → commit cycle).
2. Open a PR → in the merge button dropdown:
   - **Part 1:** choose **Create a merge commit**
   - **Part 2:** choose **Squash and merge**, write a clean single commit message
3. After each merge, go to **main** → clock icon (commit history) to see the difference.

## Key Takeaways
- Regular merge preserves every commit - useful when the history is meaningful.
- Squash merge collapses all branch commits into one - useful when the individual commits are messy or don't tell a useful story.
- Most labs prefer squash for feature branches: the PR description captures the *why*, and main stays clean.
- You can always see more detail in the PR itself - you don't need it all in the main branch log.
