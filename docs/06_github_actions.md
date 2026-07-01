# 06 - GitHub Actions

[← Back to README](../ReadMe.md)

## Objective
Understand what GitHub Actions are, set up a basic workflow, and know what to do when a check fails.

## What is GitHub Actions?
GitHub Actions is GitHub's built-in automation system - it runs scripts ("workflows") automatically in response to events in your repo, like pushing code or opening a Pull Request. This is one part/example of **CI** (Continuous Integration in the **CI/CD Pipeline**): automatically checking that new code doesn't break anything *before* it gets merged.

Common uses: run your test suite, check code formatting/style, build documentation, or even comment automatically on new contributors' first PR.

## Anatomy of a workflow
Workflows live in `.github/workflows/*.yml` (Every .yml file in the `.github/workflows/`). A minimal example:

```yaml
name: Python Checks

on:
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - run: pip install -r requirements.txt
      - run: pytest
```

- `on:` - what triggers the workflow (here, any PR targeting `main`).
- `jobs:` - one or more sets of steps, each running on a fresh virtual machine (`runs-on`).
- `steps:` - the actual commands, run in order. `uses:` runs someone else's pre-built action; `run:` runs a shell command.

## Setting one up

## BEFORE YOU START. FOLLOW THESE STEPS to connect your account to an enterprise account (otherwise git actions won't work):
1) Add your cornell email to your github account (do this by going to account → emails → add email)
2) Verify your email, by clicking the verification link in your email.
3) Make sure you can access your enterprise account through cornell *(should be your netid). Follow the steps here: https://it.coecis.cornell.edu/github/
4) If the links are hooking up with the wrong github account, submit a ticket to IT explaining you need to connect Cornell's github enterprise account with your personal github account (include username and email).
5) Add your enterprise account's secret token to your personal repository (Follow the instructions here: https://docs.github.com/en/enterprise-cloud@latest/authentication/authenticating-with-single-sign-on/about-authentication-with-single-sign-on)

**Web:** go to the **Actions** tab → GitHub will suggest starter workflows based on your repo's language - pick one, or click **set up a workflow yourself** to start from a blank file. Editing and committing it (per `01_setup.md`) is all it takes to enable it.

**Terminal:** create the file by hand at `.github/workflows/<name>.yml`, commit, and push. GitHub picks it up automatically - no separate "registration" step needed.

## Ideas for workflows in this repo
- **Python formatter / linter** - run [Black](https://black.readthedocs.io/) and [Ruff](https://docs.astral.sh/ruff/) to catch style issues automatically.
- **Unit tests** - run `pytest` on every PR so broken code can't merge silently.
- **Markdown linter** - keep documentation (like these `docs/` files!) consistently formatted.
- **Greeting action** - automatically welcomes first-time contributors with a comment on their first issue/PR.

## Reading results and fixing failures
- A PR shows a ✅ or ❌ next to each check, near the merge button.
- Click **Details** next to a failed check to see the full log of what ran and what failed.
- Fix the issue locally, commit, and push to the same branch - the check re-runs automatically.
- If branch protection requires checks to pass (`07_github_protection_policies.md`), the merge button stays disabled until they're green.

## A note on restricted/enterprise GitHub accounts
Organizations on a GitHub Team or Enterprise plan (as many universities, including Cornell, are) can restrict *which* Actions are allowed to run - for example, only first-party (`actions/...`) actions, or only ones explicitly allow-listed by an admin. If a workflow fails immediately with a permissions or "action not allowed" error rather than an actual code error, that's usually the cause - check with whoever administers your organization's GitHub settings before assuming your YAML is broken.

## Quick reference
| Task | Where |
| ---- | ----- |
| View workflow runs | **Actions** tab |
| Add a new workflow | `.github/workflows/<name>.yml` |
| See why a check failed | PR page → failed check → **Details** |
| Re-run a check | Push a new commit, or use the **Re-run jobs** button |

## Try it
`excercises/10_git_actions/` has you build a Python formatting/linting/testing pipeline from scratch and intentionally break it to practice debugging a failed check.

**Up next:** `07_github_protection_policies.md`
