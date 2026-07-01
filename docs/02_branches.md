# 02 - Branches

[← Back to README](../ReadMe.md)

## Objective
Understand what a branch is, why we use them, and how to create, switch between, visualize, and delete them - on the web and in the terminal.

## What is a branch?
A branch is an independent line of development. Think of your repository's history as a timeline; a branch lets you fork off that timeline, make changes safely, and bring them back together later (see `05_merging.md`) without disturbing anyone else's work.

Every repo starts with one default branch (almost always called `main`). That branch should generally stay stable and working - it's what everyone else builds from and what gets deployed/shared.

## Why use branches?
- **Isolation** - experiment or build a feature without breaking `main` for everyone else.
- **Parallel work** - multiple people (or multiple features) can be in progress at the same time.
- **Safety net** - if an idea doesn't work out, you delete the branch and `main` was never touched.
- **Review checkpoint** - branches are what get turned into Pull Requests (`04_pull_requests.md`), giving teammates a chance to review before changes reach `main`.

## A simple "gitflow"
You don't need a complicated branching model for most lab projects - a lightweight version of *gitflow* works well:

```
main            ─────●───────────────●───────────●──>  (always stable)
                       \             /
feature/alice           ●──●──●────●               (Alice's work)
                                \
feature/bob                     ●──●──●────────●    (Bob's work)
```

- `main` - always working, always deployable.
- `feature/<name>` or `feature/<short-description>` - one branch per person/task. Merge back into `main` via a Pull Request when done, then delete the branch.

Common naming prefixes: `feature/`, `bugfix/`, `docs/`, `experiment/`. Pick one convention as a lab and stick with it - it makes the branch list scannable at a glance.

## Creating branches

**Terminal:**
```bash
git branch feature/alice          # create a branch (stays on current branch)
git switch -c feature/alice       # create AND switch to it in one step
```

**Web:** click the branch dropdown (top-left of the file list) → type a new branch name → **Create branch: `<name>`**.

## Switching branches

**Terminal:**
```bash
git switch feature/alice          # modern command
git checkout feature/alice        # older, equivalent command
```

**Web:** click the branch dropdown and select the branch you want to view/edit.

## Visualizing branches

**Terminal:**
```bash
git log --graph --oneline --all
```

**Web:** go to the **Insights → Network** graph, or the **branches** page (`github.com/<owner>/<repo>/branches`) to see every branch and how far ahead/behind it is from `main`.

## Deleting branches

**Terminal:**
```bash
git branch -d feature/alice              # delete locally (safe - refuses if unmerged)
git branch -D feature/alice              # force delete locally
git push origin --delete feature/alice   # delete on GitHub
```

**Web:** on the branches page, click the 🗑️ trash icon next to the branch. GitHub will also offer to auto-delete a branch for you right after its Pull Request is merged.

## Quick command reference
| Task | Terminal |
| ---- | -------- |
| List branches | `git branch` |
| Create a branch | `git branch <name>` |
| Create + switch | `git switch -c <name>` |
| Switch branches | `git switch <name>` |
| Delete (local) | `git branch -d <name>` |
| Delete (remote) | `git push origin --delete <name>` |
| View graph | `git log --graph --oneline --all` |

## Try it
Practice in `excercises/03_branching/` - you'll create `feature/alice`, `feature/bob`, and `feature/test`, then switch between them.

**Up next:** `03_commits.md`
