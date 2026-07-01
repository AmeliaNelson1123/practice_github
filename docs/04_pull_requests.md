# 04 - Pull Requests

[← Back to README](../ReadMe.md)

## Objective
Learn what a Pull Request (PR) is, how to open one, how to review someone else's, and how to respond when you're the one being reviewed.

**This requires the web, and the terminal is optional.**

## What is a Pull Request?
A Pull Request asks: *"Hey, can we merge the changes from my branch into `main` (or another branch)?"* It bundles up every commit on your branch, shows a `diff` of everything that would change, and gives your labmates a place to comment, request changes, or approve before anything touches the shared branch.

Even working solo, PRs are useful - they create a paper trail of *why* a change was made, and they're where GitHub Actions checks run before code is allowed to merge (`06_github_actions.md`, `07_github_protection_policies.md`).

## Opening a PR

**Web:**
1. Push your branch (or commit directly to it on the web).
2. GitHub usually shows a **Compare & pull request** banner - click it. (Or go to the **Pull requests** tab → **New pull request**.)
3. Pick the base branch (usually `main`) and your compare branch.
4. Fill in a title and description - see `08_templates.md` for the PR template this repo provides at [`.github/PULL_REQUEST_TEMPLATE.md`](../.github/PULL_REQUEST_TEMPLATE.md).
5. Click **Create pull request**.

**Optional Terminal:**
```bash
git push -u origin feature/alice
```
Plain `git` can't create the PR itself (a PR is a GitHub feature, not a Git feature) - push your branch, then open the link GitHub prints in your terminal, or use the [GitHub CLI](https://cli.github.com/):
```bash
gh pr create --base main --head feature/alice --fill
```

## Writing a good PR description
- What changed, and why (not just "updated files").
- How to test/verify it, if relevant.
- Link related issues (`Closes #12`).
- Screenshots for anything visual.

## Reviewing someone else's PR
1. Open the PR → **Files changed** tab to see the diff.
2. Leave inline comments by hovering over a line and clicking the **+**.
3. When done, click **Review changes** and choose:
   - **Comment** - feedback without blocking anything.
   - **Approve** - looks good, ready to merge.
   - **Request changes** - needs fixes before it can merge (blocks merging if branch protection requires it - see `07_github_protection_policies.md`).

Be specific and kind: "Consider renaming `df2` to something descriptive, like `cleaned_survey_df`" is more useful than "naming 👎".

## Responding to review feedback
- Make more commits on the same branch and push - they automatically appear in the PR.
- Reply to comments, and click **Resolve conversation** once addressed.
- No need to open a new PR for follow-up fixes; the existing one updates live. Yay!

## Draft PRs
If your work isn't ready for review but you want visibility/CI feedback early, open it as a **Draft pull request** (toggle when creating it). Convert it to a normal PR with **Ready for review** when it's done.

## Quick reference
| Task | Terminal | Web |
| ---- | -------- | --- |
| Push a branch | `git push -u origin <branch>` | - |
| Open a PR | `gh pr create` (GitHub CLI) | **Compare & pull request** button |
| Review a PR | - | **Files changed** → **Review changes** |
| Update a PR | `git push` (same branch) | edit files / push more commits |

## Try it
`excercises/04_pull_requests/` covers opening, reviewing, commenting, and approving a PR. `excercises/11_lab_website_final_project/` puts it all together in a real collaborative workflow.

**Up next:** `05_merging.md`
