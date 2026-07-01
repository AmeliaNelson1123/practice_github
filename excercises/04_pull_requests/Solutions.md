# Solutions - Exercise 4

## Terminal + Web Solution

```bash
# Ensure feature/alice is pushed
git switch feature/alice
git push -u origin feature/alice
# Terminal will print: "Create a pull request for 'feature/alice' on GitHub by visiting: https://..."
```

Then on GitHub:
1. Click the **Compare & pull request** banner (or go to **Pull requests → New pull request**).
2. Confirm **base:** `main`, **compare:** `feature/alice`.
3. Write title: `"Add Alice's lab member edit to README"`.
4. Write description: `"Adds a line to the README to practice the PR workflow."`.
5. Click **Create pull request**.

**Review:**
6. Click **Files changed** - you'll see the `+Alice was here` line highlighted in green.
7. Hover over the line → click **+** → leave a comment like `"Looks good!"` → **Add single comment**.
8. Click **Review changes** → **Approve** → **Submit review**.

**Merge:**
9. Click the **Merge pull request** dropdown → **Squash and merge** → **Confirm squash and merge**.
10. Click **Delete branch**.

```bash
# Pull the merged changes back locally
git switch main
git pull
git branch -d feature/alice    # clean up your local branch too
```

### GitHub CLI Challenge
```bash
# Install the GitHub CLI from cli.github.com, then:
git push -u origin feature/alice
gh pr create \
  --base main \
  --head feature/alice \
  --title "Add Alice's lab member edit to README" \
  --body "Adds a line to the README to practice the PR workflow."
# Opens in browser for review - or add --web flag to jump straight there
```

## Key Takeaways
- PRs are a GitHub feature, not a Git feature - the branch must be pushed before you can open one.
- **Squash and merge** collapses all your branch's commits into one clean commit on `main`.
- Always delete the branch after merging - keeps the repo tidy.
- Good PR descriptions save reviewers time and create a useful record for future you.
