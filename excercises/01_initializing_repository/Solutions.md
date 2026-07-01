# Solutions - Exercise 1

## Terminal Solution

```bash
# 1. Clone the repo
git clone https://github.com/<owner>/practice_github.git
cd practice_github

# 2. Check current status (should be clean)
git status

# 3. Edit ReadMe.md in your editor, then:
git status                          # shows "modified: ReadMe.md"
git add ReadMe.md
git commit -m "Add my name to README"
git push
```

### Challenge: git init from scratch
```bash
mkdir my-new-project
cd my-new-project
git init
echo "# My New Project" > README.md
git add README.md
git commit -m "Initial commit"

# After creating an empty repo on GitHub:
git remote add origin https://github.com/<you>/<repo-name>.git
git push -u origin main
```

## Web Solution

1. Navigate to the repo on GitHub.
2. Click `ReadMe.md` → ✏️ pencil icon.
3. Add `My name is <your name>` at the bottom.
4. Scroll to **Commit changes** → write a message → click **Commit changes**.
5. Done - the web combines add + commit + push into one step.

## Key Takeaways
- `git clone` downloads a full copy of the repository including all history.
- `git init` starts a brand-new repository in a local folder (no history yet).
- `git status` is your "what's happening right now" command - run it often.
- The web interface handles add/commit/push in one step; the terminal gives you more control.
