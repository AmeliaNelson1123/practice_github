# Solutions - Exercise 10

## Terminal Solution

```bash
# Part 1: Create the workflow file
git switch -c feature/add-ci
mkdir -p .github/workflows

# Create .github/workflows/python_checks.yml with the YAML from the exercise README
# (copy/paste the yaml block into your editor)

git add .github/workflows/python_checks.yml
git commit -m "Add CI workflow for Python checks"
git push -u origin feature/add-ci
# Open PR on GitHub → watch checks run
```

```bash
# Part 3: Break it intentionally
git switch -c feature/break-ci

# Edit src/hello.py - add a badly-formatted line:
#   x=1+2   <-- no spaces around operators (Black violation)

git add src/hello.py
git commit -m "Add badly formatted line"
git push -u origin feature/break-ci
# Open PR → Black check will fail with:
# "would reformat src/hello.py"
```

```bash
# Part 4: Fix it
# Option A: Fix manually (change x=1+2 to x = 1 + 2)

# Option B: Let Black fix it for you
black src/
git add src/hello.py
git commit -m "Fix Black formatting"
git push
# PR check re-runs automatically - should go green
```

## Web Solution

On the web, you can create `.github/workflows/python_checks.yml` by:
1. Going to the **Actions** tab → GitHub may suggest a Python workflow - click **Configure** on one.
2. Or: from the file browser, click **Add file** → **Create new file** → type the path `.github/workflows/python_checks.yml` in the filename box (GitHub auto-creates subfolders).
3. Paste the YAML, commit to your branch.

Reading failures:
- Open the PR → scroll to the checks at the bottom → click **Details** on the failed check.
- The Actions log shows the exact error with line numbers.

## Key Takeaways
- GitHub Actions workflows are just YAML files in `.github/workflows/` - no registration needed.
- `black --check` reports formatting issues without changing files; `black <dir>` fixes them.
- `ruff check` catches style/lint issues; it's faster than flake8 and covers more ground.
- Click **Details** on a failed check - don't just stare at the red X; the log tells you exactly what's wrong.
- CI protects `main` by refusing to let bad code merge - but only if you also set up a branch protection rule requiring checks to pass (see `docs/07_github_protection_policies.md`).
