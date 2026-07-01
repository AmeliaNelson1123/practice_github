# Exercise 10 - GitHub Actions

[← Back to README](../../ReadMe.md) | [Reference: docs/06_github_actions.md](../../docs/06_github_actions.md)

## Background
GitHub Actions automatically runs quality checks every time someone pushes or opens a PR. This is called **Continuous Integration (CI)** - your tests, formatter, and linter run without anyone having to remember to do it manually. If checks fail, the PR can't merge until they're fixed.

## Goal
1. Create a workflow file that runs Black (formatter), Ruff (linter), and pytest (tests) on every PR.
2. Push it on a branch and open a PR - watch the ✅ checks pass.
3. Intentionally break something - watch the ❌ fail.
4. Fix it and watch it go green again.

## Files already in this repo for you to test with
- `src/hello.py` - two simple functions: `greet()` and `add()`
- `tests/test_hello.py` - pytest tests for those functions
- `requirements.txt` - lists `black`, `ruff`, and `pytest`

---

## Instructions


## BEFORE YOU START. FOLLOW THESE STEPS to connect your account to an enterprise account (otherwise git actions won't work):
1) Add your cornell email to your github account (do this by going to account → emails → add email)
2) Verify your email, by clicking the verification link in your email.
3) Make sure you can access your enterprise account through cornell *(should be your netid). Follow the steps here: https://it.coecis.cornell.edu/github/
4) If the links are hooking up with the wrong github account, submit a ticket to IT explaining you need to connect Cornell's github enterprise account with your personal github account (include username and email).
5) Add your enterprise account's secret token to your personal repository (Follow the instructions here: https://docs.github.com/en/enterprise-cloud@latest/authentication/authenticating-with-single-sign-on/about-authentication-with-single-sign-on)

### Part 1 - Create the workflow file

Create a new file at `.github/workflows/python_checks.yml` with this content:

```yaml
name: Python Checks

on:
  pull_request:
    branches: [main]
  push:
    branches: [main]

jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install dependencies
        run: pip install -r requirements.txt
      - name: Check formatting (Black)
        run: black --check src/
      - name: Lint (Ruff)
        run: ruff check src/
      - name: Run tests (pytest)
        run: pytest
```

Understanding each section:
- `on:` - what triggers this workflow (PRs and direct pushes to `main`)
- `jobs:` → `runs-on:` - what kind of machine runs it (a fresh Ubuntu virtual machine)
- `steps:` - runs in order; each step must succeed for the next to run

### Part 2 - Push and see the checks run

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Create a branch | `git switch -c feature/add-ci` | Create `feature/add-ci` |
| Create the workflow file | Create `.github/workflows/python_checks.yml` | **Add file** → **Create new file** → type path `.github/workflows/python_checks.yml` |
| Stage and commit | `git add .github/workflows/python_checks.yml` → `git commit -m "Add CI workflow for Python checks"` | Commit on web |
| Push | `git push -u origin feature/add-ci` | (automatic) |
| Open a PR | Open PR → `feature/add-ci` → `main` | **Compare & pull request** |
| Watch checks | Look for the checks section at the bottom of the PR | Same |

Wait for the ✅ to appear. If they fail, click **Details** to read the full log.

### Part 3 - Break it on purpose (so you know what failure looks like)

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Create a branch | `git switch -c feature/break-ci` | Create `feature/break-ci` |
| Break the formatting | Edit `src/hello.py` - add `x=1+2` (no spaces - Black will hate this) | Edit `src/hello.py` on that branch |
| Commit and push | `git add src/hello.py` → `git commit -m "Add badly formatted line"` → `git push` | Commit on web |
| Open a PR | Open PR | **Compare & pull request** |
| See the failure | Click **Details** next to the failed ❌ check to read the error | Same |

Black's error will look like: `would reformat src/hello.py - Oh no! 💥 💔 💥`

### Part 4 - Fix it

| Task | Terminal |
| ---- | -------- |
| Fix the formatting | Edit `src/hello.py` → change `x=1+2` to `x = 1 + 2` |
| Or let Black fix it automatically | `black src/` (without `--check`) - modifies the file for you |
| Commit and push | `git add src/hello.py` → `git commit -m "Fix Black formatting"` → `git push` |

The PR check will re-run automatically - watch it go green.
