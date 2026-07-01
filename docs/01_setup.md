# 01 - Setup: Cloning, Creating, and Saving Your Work

[← Back to README](../ReadMe.md)

## Objective
By the end of this doc you'll be able to get a repository onto your computer (or opened in your browser), make an edit, and save that edit back to GitHub - using either the terminal or the web interface.

## What is a repository ("repo")?
A repository is just a project folder that Git is keeping track of. It holds your files (code, data references, docs, etc.) *and* the full history of every change ever made to them. "GitHub" is the website that hosts these repositories online; "Git" is the tool that actually tracks the history.

## Do I need to download the github application?
Git is a language of commands access through the terminal, and it has an easy-to-use user interface on the web. If you just want to use the web aplication, you do not need to download anything. If you want it to integrate with your terminal easier, or if the commands are not working, download git here: https://desktop.github.com/download/

## Public vs. Private repositories
- **Public** - anyone on the internet can see the code (not necessarily edit it). Great for open-source projects, portfolios, or labs that want their work to be citable/reusable.
- **Private** - only people you explicitly invite can see it. Use this for anything with unpublished results, credentials, or sensitive data.

> WARNING: A repository's visibility does **not** protect individual files. Especially, in a public repository, if a sensitive file gets committed, it's exposed. Even in a private repository, documents are not necessarily encrypted, and are still shared with those who have access. Additionally, if someone switched the visibility from private to public, people could search the history and see sensitive files depending on your setup, cleaning protocols, etc. To make sure these files are not shared accidentally, use a `.gitignore` (see the root [`.gitignore`](../.gitignore) file), and it's a habit worth building from day one. See `09_good_git_habits.md`.

You choose public/private when you create the repo, and you can change it later in **Settings → General → Danger Zone** on the web.

## Creating a new repository

**On the web:**
1. Click the **+** icon (top right of GitHub) → **New repository**.
2. Give it a name, choose Public/Private, optionally add a README/`.gitignore`/license.
3. Click **Create repository**.

**In the terminal** (starting from an empty local folder):
```bash
git init
git add .
git commit -m "Initial commit... or something here to test that your repository is connected correctly"
git remote add origin https://github.com/<you>/<repo-name>.git
git push -u origin main
```
`git init` turns a plain folder into a Git repository. `git remote add origin ...` tells your local copy where its "home" on GitHub is.

## Cloning an existing repository (downloading it)

**On the web:** click the green **Code** button → **Download ZIP** (no Git history, just a snapshot).

**In the terminal**, start on the web, click the green **code** button → **copy the link** (usually HTTPS) → enter the following in the terminal:
```bash
git clone <pasted-link-here>
cd <repo-name>
```
OR (Harder way)! find the repository and owner name, and input it manually following this pattern.
```bash
git clone https://github.com/<owner>/<repo-name>.git
cd <repo-name>
```


## Editing files

**On the web:** open the file by finding and clicking it → click the pencil ✏️ icon (usually a grey outline) → edit → scroll down to **Commit changes**.

**In the terminal:** open the file in your editor of choice (VS Code, RStudio, vim, etc.), make your changes, and save normally - Git doesn't need anything special at this step.

## Saving your changes: add, commit, push
### In the terminal
Saving in Git is a five-step process:

| Step | What it does | Command | Notes |
| ---- | ------------- | ------- | ------- |
| 1. Check Status | Look at what files you want to add to the commit. | `git status` | Files in your `.gitignore` should not show up in the list produced by `git status`. |
| 2. Stage | Mark which changes you want to save | `git add <file>` (or `git add .` for everything) | No notes |
| 3. Check Status | Ensure the files you staged are the files you want to save edits for. This may seem silly, but can be really important when making sure no sensitive or unecessary files are committed. | `git status` | This is a way to make sure your `.gitignore` file works the way you think it does and that you didnt miss anything. |
| 4. Commit | Take a labeled snapshot | `git commit -m "Short description of the change."` | Save your long descriptions for the Pull Request/Code review. Try to base these around why you made the changes and what you did. These should be small changes, basically committing once ever half or full day. |
| 5. Push | Upload that snapshot to GitHub | `git push` | You can choose to make lots of commits before pushing, but to speed up the process, push every time you commit |

Check what's changed before you stage anything with `git status`, and review the actual line-by-line changes with `git diff`.

### On the web
On the **web**, editing a file and clicking **Commit changes** does add + commit + push all in one step

### Difference between terminal and web
The web is faster for tiny edits, while the terminal is better once you're juggling multiple files.

## Removing files from github history:
It is important to note that **if a file has previously been commited and pushed, it remains in the history**. It can be and feel very dangerous to actually remove files from git hub history, and it is easy to erase parts of the repository or other files unintentionally. Reference this url with care if needed: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

Remember, each repository is limited on space, so **large files** may not save properly, require additional payment, or limit performance and be difficult to remove. If you accidentally submit a file that is too large and it causes syncing and updating problems, carefuly follow this website: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

## Quick terminal command reference
| Task | Terminal |
| ---- | -------- |
| Start tracking a folder | `git init` |
| Download a repo | `git clone <url>` |
| See what changed | `git status` / `git diff` |
| Stage changes | `git add <file>` |
| Save a snapshot | `git commit -m "message"` |
| Upload to GitHub | `git push` |

## Try it
Head to `excercises/01_initializing_repository/` and `excercises/02_first_commit/` to practice this for real.

## See also
- `08_templates.md` - repo and PR templates you can start new projects from
- `07_github_protection_policies.md` - what happens when a repo restricts direct pushes to `main`

**Up next:** `02_branches.md`
