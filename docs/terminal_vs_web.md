# Terminal vs. Web

[← Back to README](../ReadMe.md)

## Objective
Know when to reach for the terminal and when the web interface is simply faster - and understand that a few things can *only* be done in one or the other.

## Two ways to do (almost) the same thing
Everything in this repo's docs has been shown both ways on purpose: GitHub's website and the `git` command line are two interfaces to the same underlying history. Neither is strictly "better" - they're suited to different situations.

## When the terminal wins
- **Bulk or scripted operations** - renaming/moving many files, batch find-and-replace, automating repetitive tasks.
- **Resolving merge conflicts** in more than a file or two (`05_merging.md`).
- **Working offline** - commit locally on a plane, push once you're back online.
- **Full Git feature set** - things like interactive rebase, stashing, cherry-picking, and tags (`excercises/12_bonus_challenges/`) have no full web equivalent.
- **Speed, once you're comfortable** - typing `git add . && git commit -m "..." && git push` is faster than several clicks once it's muscle memory.

## When the web wins
- **Quick, one-off edits** - fixing a typo in a README doesn't need a clone.
- **Reviewing code** - inline comments, suggested changes, and a clean side-by-side diff view are much easier to read in the browser (`04_pull_requests.md`).
- **Accessibility** - works from any computer, no setup, no Git installation required.
- **Repo administration** - branch protection rules, CODEOWNERS, Actions permissions, and template settings are configured in **Settings**, which has no terminal equivalent (`07_github_protection_policies.md`).
- **Visibility** - the Actions tab, network graph, and Insights pages give you views of the repo that `git log` alone can't.

## Capability comparison
| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Create branch | ✅ | ✅ |
| Edit file | ✅ | ✅ |
| Commit | ✅ | ✅ |
| Pull Request | ✅ (via `gh` CLI) | ✅ |
| Merge | ✅ | ✅ |
| Review code with inline comments | ❌ | ✅ |
| Resolve merge conflicts | ✅ | Limited (simple conflicts only) |
| Delete branch | ✅ | ✅ |
| Set up GitHub Actions | ✅ (author the YAML) | ✅ (also via suggested templates) |
| Configure branch protection rules | ❌ | ✅ |
| Find/create templates | ✅ (author files) | ✅ (also browse suggestions) |
| Interactive rebase, stash, cherry-pick, tags | ✅ | ❌ |

## Recommendation
Learn both. Use the web for review, administration, and quick edits; use the terminal for everything else - and once you're comfortable, you'll naturally gravitate to whichever is faster for the task in front of you.

## Try it
Every exercise in `excercises/` includes a Terminal/Web comparison table - try completing a few exercises both ways to build intuition for which you prefer.
