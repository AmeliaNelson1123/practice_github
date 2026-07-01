# 09 - Good Git Habits

[← Back to README](../ReadMe.md)

## Objective
A practical checklist of habits that keep a repository (and your collaborators' sanity) healthy over time.

## General rules of thumb
- **Commit often, in small logical chunks.** Easier to review, easier to revert, easier to understand later (`03_commits.md`).
- **Write commit messages for a stranger**, not for yourself five minutes from now. They won't have your context.
- **Pull before you push.** `git pull` regularly so you're never far behind `main`, and conflicts stay small.
- **One branch per feature/task**, not one giant long-lived branch everyone dumps changes into (`02_branches.md`).
- **Never commit secrets or sensitive data** - API keys, passwords, unpublished/identifiable data. Once something is pushed, assume it's permanently in the history, even if you delete it in a later commit. Use `.gitignore` to keep it from being tracked in the first place (see the root [`.gitignore`](../.gitignore) and `excercises/07_gitignore/`).
- **Don't commit large binary files** (datasets, videos, model weights) unless you have to - they bloat the repo permanently. Keep big raw data out via `.gitignore`, or use [Git LFS](https://git-lfs.com/) if you truly need to version it.
- **Review your own diff before committing** (`git diff` / `git diff --staged`). Catch the stray `print()` or commented-out block before someone else has to.
- **Keep `main` deployable/working at all times.** That's what branches and PRs are for - `main` should never be in a broken state.
- **Delete branches after merging.** A repo with 80 stale branches is hard to navigate; GitHub will even do this for you automatically.
- **Use protection rules for shared repos** so good habits aren't just "trust everyone to remember" (`07_github_protection_policies.md`).

## Good vs. bad habits

| 👎 Bad habit | 👍 Better habit |
| ------------ | ---------------- |
| One commit a week titled `updates` | Several small, clearly-described commits as you go |
| Working directly on `main` | Creating a feature branch for every change |
| Force-pushing to a shared branch | Force-pushing only to your *own* branch, and only when needed |
| Committing `data/raw/sensitive_document.csv` | Listing it in `.gitignore` *before* it's ever staged |
| A PR with no description | A PR description that says what changed and why |
| Merging your own PR with no review on a shared repo | Waiting for at least one approval, even a quick one |
| Letting a failing GitHub Actions check merge anyway | Treating a red ❌ as a blocker until it's fixed |
| Leaving 15 stale branches after merging | Deleting branches once they're merged |

## A pre-commit checklist
Before you run `git commit`, quickly ask:
1. Does `git status` show only the files I meant to change?
2. Did `git diff --staged` surface anything I forgot to remove (debug prints, secrets, temp files)?
3. Does my commit message explain *why*, not just *what*?
4. Am I on the branch I think I'm on? (`git branch` to check)

## Removing files from github history:
It is important to note that **if a file has previously been commited and pushed, it remains in the history**. It can be and feel very dangerous to actually remove files from git hub history, and it is easy to erase parts of the repository or other files unintentionally. Reference this url with care if needed: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

Remember, each repository is limited on space, so **large files** may not save properly, require additional payment, or limit performance and be difficult to remove. If you accidentally submit a file that is too large and it causes syncing and updating problems, carefuly follow this website: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository



## Try it
You won't find a single exercise dedicated to this one - instead, try applying this checklist as you work through every other exercise in `excercises/`.

**Up next:** `terminal_vs_web.md`
