# Exercise 1 - Clone and Initialize a Repository

[← Back to README](../../ReadMe.md) | [Reference: docs/01_setup.md](../../docs/01_setup.md)

## Background
Before you can work with files on your computer, you need a repository. There are two methods: (1) **cloning** or (2) **initializing**. 
To learn more, [← look at the doc 01_setup.md](../../docs/01_setup.md)

## Goal
1. Clone this repository to your computer (or explore it fully on the web).
2. Run `git status` to see what Git thinks about your current files.
3. Make a small edit to `ReadMe.md` and save it back to GitHub.
4. Understand what `git init` does and when you'd use it.

## Challenge (optional extra)
Create a completely new repository from scratch using `git init`, connect it to GitHub, and push your first commit - without using the GitHub "Create repository" button to generate any starter files.

---

## Instructions (Parts 1-3)

### Part 1 - Clone and explore

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Get the repo URL | Click the green **Code** button on GitHub → copy HTTPS URL | - |
| Download the repo | `git clone <URL>` | Click **Code** → **Download ZIP** (no history) |
| Open the folder | `cd practice_github` | Click folders in the file browser |
| Check repo status | `git status` | - (no equivalent) |

After cloning in the terminal, run `git status`. Because you haven't changed anything, you'll see: `nothing to commit, working tree clean`.

### Part 2 - Edit the README and save it

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Open the README | Open `ReadMe.md` in VS Code, RStudio, or any editor | Click `ReadMe.md` → ✏️ pencil icon |
| Make a change | Add a new line: `My name is <your name>` | Add the same line in the browser editor |
| Save the file | Save normally in your editor (Ctrl+S) | - |
| Stage | `git add ReadMe.md` | (happens automatically on web) |
| Commit | `git commit -m "Add my name to README"` | Scroll down → write commit message → **Commit changes** |
| Push | `git push` | (happens automatically on web) |

After your edit in the terminal, run `git status` again - you'll see `modified: ReadMe.md`.

### Part 3 - Understand `git init` (terminal only)

`git init` is used when starting a new project from an empty folder. Here is how it works:

```bash
# `mkdir` makes a new empty folder, and 
# `my-new-project` is the folder name
mkdir my-new-project
# `cd` moves you into a folder, and 
# `my-new-project` is the folder you are moving to
cd my-new-project
# turn that folder into a git repository
git init
# checking to see what files were edited, and what files are staged (no files should be present, unless you already have a README.md file, which should then be red)
git status
# `echo` prints or writes a line. 
# `"# My New Project" is what you are adding.
# `> README.md` is what file you are writing to
echo "# My New Project" > README.md
# checking to see what files were edited, and what files are staged (README.md should be red)
git status
# `git add` stages the files, aka, it determines what files have changes you want to save.
# `README.md` is the file you edited.
git add README.md
# making sure the files you staged loaded correctly. (README.md should be green)
git status
# `git commit` Saves your checkpoint, all staged documents at the snapshot of when the documents were saved.
# `-m` means you are writing the message.
# `"Initial commit"` is the message we are using.
git commit -m "Initial commit"
```

### Part 4 - connecting your new repository to github:
To connect it to a new GitHub repository:
1. On GitHub: click **+** → **New repository** → give it a name → **do not** add README/gitignore (keep it empty) → **Create repository**.
2. Copy the URL it shows you, then back in the terminal:
```bash
git remote add origin https://github.com/<you>/<repo-name>.git
git push -u origin main
```
