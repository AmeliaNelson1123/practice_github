# Exercise 8 - Files with Spaces in Their Names

[← Back to README](../../ReadMe.md)

## Background
In the terminal, spaces separate arguments - so `cat another file.csv` tries to read two files named `another` and `file.csv`. Any filename with a space in it needs special handling in the terminal, even though the web interface handles them without any issue.

## Goal
1. Navigate to `data/files with spaces/` in the terminal.
2. Read `another file.csv` using `cat`.
3. Create a new file called `my new file.txt` in that folder.
4. Stage and commit it.

## Files already in this folder
- `data/files with spaces/another file.csv`
- `data/files with spaces/sampe file.txt`

---

## Instructions

### Part 1 - Navigate and read files

There are two ways to handle spaces in the terminal:

**Option A: Wrap the path in double quotes**
```bash
ls "data/files with spaces"
cat "data/files with spaces/another file.csv"
```

**Option B: Escape each space with a backslash `\`**
```bash
ls data/files\ with\ spaces
cat data/files\ with\ spaces/another\ file.csv
```

**Option C (recommended): Tab completion**  
Type part of the path and press **Tab** - the terminal will autocomplete it and automatically add quotes or backslashes for you.

```bash
cat data/files    # press Tab here
# becomes: cat data/files\ with\ spaces/
```

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| List the folder | `ls "data/files with spaces"` | Navigate to `data/` → click `files with spaces` |
| Read a file | `cat "data/files with spaces/another file.csv"` | Click `another file.csv` |

### Part 2 - Create a new file

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| Create the file | `touch "data/files with spaces/my new file.txt"` | Go to `data/files with spaces/` → **Add file** → **Create new file** → name it `my new file.txt` |
| Add content | `echo "Hello from a file with spaces" > "data/files with spaces/my new file.txt"` | Type content directly in the editor |
| Check status | `git status` | - |
| Stage | `git add "data/files with spaces/my new file.txt"` | (automatic on web) |
| Commit | `git commit -m "Add my new file to files-with-spaces folder"` | Write commit message → **Commit changes** |
| Push | `git push` | (automatic on web) |

> **Tip:** `git add` also supports tab completion - press Tab after typing part of the path and it'll autocomplete (and add quotes if needed).

### Part 3 - Bonus: check the sampe file

The existing file `sampe file.txt` has a typo in its name ("sampe" not "sample"). Practice renaming it using `git mv`:

```bash
git mv "data/files with spaces/sampe file.txt" "data/files with spaces/sample file.txt"
git commit -m "Fix typo: rename sampe file.txt to sample file.txt"
git push
```
