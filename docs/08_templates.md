# 08 - Templates

[← Back to README](../ReadMe.md)

## Objective
Understand what templates are (for repos, PRs, issues, and code), where to find existing ones, how to build your own, and when they're actually worth the setup time.

## What is a template?
A template is a reusable starting point - instead of building something from scratch every time, you copy a pre-made structure and fill in the specifics. GitHub supports several kinds:

| Type | Purpose |
| ---- | ------- |
| **Repository template** | A whole starter repo (folder structure, configs, boilerplate code) you can stamp out a fresh copy of |
| **Pull Request template** | Pre-fills the description box when someone opens a PR, e.g. [`.github/PULL_REQUEST_TEMPLATE.md`](../.github/PULL_REQUEST_TEMPLATE.md) in this repo |
| **Issue template** | Pre-fills the form when someone files a bug report or feature request |
| **GitHub Actions starter workflow** | A pre-built `.yml` workflow for common tasks (testing, linting, deployment) |
| **Code/script template** | A skeleton script (Python, R, etc.) with the standard imports, structure, or boilerplate your lab always uses |

## Pull Request templates
This repo has one at `.github/PULL_REQUEST_TEMPLATE.md` - fill it out with the sections you want every PR to include (what changed, how to test it, related issue, checklist). Once it exists, GitHub automatically pre-fills any new PR's description with it. You can have multiple templates for different PR types using a `.github/PULL_REQUEST_TEMPLATE/` folder instead of a single file.

## Issue templates
Live in `.github/ISSUE_TEMPLATE/` as `.yml` or `.md` files. Useful for standardizing bug reports ("steps to reproduce", "expected vs. actual") or feature requests so people don't have to guess what info is helpful.

## Repository templates
Mark a repo as a template under **Settings → General → Template repository**. After that, anyone can click **Use this template** instead of **Clone**, generating a brand-new repo with the same files/structure but a clean history - ideal for "every new lab project should start with this folder layout."

## GitHub Actions templates
GitHub maintains a library of [starter workflows](https://github.com/actions/starter-workflows) for common languages and tasks. When you open the **Actions** tab on a repo with recognizable code (e.g. a `requirements.txt`), GitHub will suggest relevant ones automatically - see `06_github_actions.md`.

## Coding templates (Python / R)
Beyond GitHub-specific templates, it's worth keeping a standard script skeleton for your lab's most common languages, e.g.:

```python
"""Brief description of what this script does."""

import pandas as pd


def main():
    ...


if __name__ == "__main__":
    main()
```

```r
# Brief description of what this script does.

library(tidyverse)

main <- function() {

}

main()
```

Keeping these in a `src/` or `templates/` folder (see the root [`src/`](../src/) folder in this repo) means new lab members start from a consistent, working baseline instead of a blank file.

## When are templates most useful?
- When the same *kind* of thing gets created repeatedly (new analysis scripts, new PRs, new lab projects).
- When consistency matters more than creative freedom (onboarding new lab members, standardizing reports).
- They're **overkill** for true one-offs - don't template something you'll only ever do once.

## Quick reference
| Task | Where |
| ---- | ----- |
| Add a PR template | `.github/PULL_REQUEST_TEMPLATE.md` |
| Add issue templates | `.github/ISSUE_TEMPLATE/` |
| Make a repo a template | **Settings → General → Template repository** |
| Browse Actions templates | **Actions** tab → suggested workflows |

## Try it
Notice the PR template in action when you open a Pull Request in `excercises/04_pull_requests/` or `excercises/11_lab_website_final_project/`.

**Up next:** `09_good_git_habits.md`
