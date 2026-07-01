# 07 - GitHub Protection Policies

[← Back to README](../ReadMe.md)

## Objective
Learn what branch protection rules and related policies are, why labs/teams use them, and how to set them up.

## What are protection rules?
Protection rules (configured under **Settings → Branches** on the web - this is **not** something you can do from the terminal) let you enforce *how* changes are allowed to reach an important branch, usually `main`. Instead of trusting everyone to remember "always open a PR" or "always run the tests," you make GitHub enforce it.

## Why use them
Without protection, anyone with write access can push straight to `main` - no review, no tests, no safety net. One bad `git push --force` can rewrite or delete history that other people's work depends on. Protection rules turn "please don't do that" into "GitHub literally won't let you do that."

## Common rules and what they do
| Rule | Effect |
| ---- | ------ |
| **Require a pull request before merging** | Disables direct pushes to the branch - every change must go through a PR |
| **Require approvals** | A PR needs at least N approving reviews before it can be merged |
| **Require status checks to pass** | The GitHub Actions checks from `06_github_actions.md` must succeed before merging |
| **Require conversation resolution** | All open review comments must be marked resolved first |
| **Require linear history** | Disallows merge commits, forcing squash or rebase merges |
| **Restrict who can push** | Limits direct pushes (even to feature branches) to specific people/teams |
| **Block force pushes / deletion** | Prevents `git push --force` or branch deletion on the protected branch |

## Setting up a rule (web only)
1. **Settings → Branches → Add branch protection rule** (or **Add ruleset**, on newer repos).
2. Enter the branch name pattern (e.g. `main`).
3. Check the boxes for the rules you want.
4. **Create** / **Save changes**.

## CODEOWNERS
The [`.github/CODEOWNERS`](../.github/CODEOWNERS) file lets you require *specific people* to review changes to specific files or folders, rather than just "anyone." For example, you could require the lab manager's approval on anything in `data/`, while general code changes just need any one approval. Combine it with **Require approvals** above (and check "Require review from Code Owners") to enforce it.

```
# Example CODEOWNERS syntax
# Path                  Owner(s)
*                        @lab-lead
/data/                   @lab-lead @data-steward
/.github/workflows/      @lab-lead
```

## Why this matters for a lab
Picture the final project in `excercises/11_lab_website_final_project/`: everyone gets a feature branch, but only the website owner can approve merges into `main`. That's a protection rule in action - "require a PR" plus "require approval from a specific person" - and it's exactly the kind of safety net you'd want on a real shared lab repository, where an accidental push could wipe out someone else's analysis.

## Quick reference
| Task | Where |
| ---- | ----- |
| Add/edit protection rules | **Settings → Branches** |
| Require specific reviewers | `.github/CODEOWNERS` + "Require review from Code Owners" |
| Check if a branch is protected | Branches page shows a 🛡️ shield icon |

## Try it
These rules are what make `excercises/11_lab_website_final_project/` work as a collaborative exercise - read through it to see protection policies in context.

**Up next:** `08_templates.md`
