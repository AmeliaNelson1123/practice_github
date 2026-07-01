# Solutions - Exercise 7

## Terminal Solution

```bash
# Part 1: Explore existing patterns
cat .gitignore
git status
# Notice: data/same_name_ignore.csv, data/same_name_ignore.txt,
# and data/files_to_ignore_storage/ do NOT appear in status

git add data/same_name_ignore.csv
# Output: The following paths are ignored by one of your .gitignore files
```

```bash
# Part 2: Add new patterns
# Open .gitignore and add at the bottom:
#   .env
#   data/raw/
#   *.xlsx
#   __pycache__/
#   output/

# Test them:
echo "API_KEY=abc123_do_not_commit" > .env
touch report.xlsx
mkdir output && touch output/results.csv

git status
# None of those files appear! They're ignored.

git add .gitignore
git commit -m "Add .env, raw data, and output ignore patterns"
git push
```

```bash
# Part 3: Accidentally staged sensitive file
# Step 1: Comment out data/raw/ in .gitignore temporarily
# (change "data/raw/" to "# data/raw/")

git add data/raw/sensitive_document.csv
git status
# => Changes to be committed:
#      new file:   data/raw/sensitive_document.csv
# Oh no! Staged a sensitive file.

# Remove from staging without deleting the file:
git rm --cached data/raw/sensitive_document.csv
git status
# => Untracked files: data/raw/sensitive_document.csv

# Restore .gitignore (un-comment data/raw/ line)
git add .gitignore
git commit -m "Restore data/raw/ ignore rule"
git push
```

## Web Solution

**Exploring and editing .gitignore:**
1. Click `.gitignore` in the root of the repo.
2. Click ✏️ to edit - you can see and modify all the patterns.
3. Add the new lines at the bottom.
4. Commit changes.

**Testing patterns:**
- This is harder on the web - you can't easily create test files from the browser without committing them first.
- The best way to test is to check whether certain files you know exist (like `data/same_name_ignore.csv`) appear in any uncommitted changes - if they don't show up as changed, they're being ignored.

## Key Takeaways
- `.gitignore` must be committed to actually take effect for your whole team.
- `git rm --cached <file>` removes a file from tracking without deleting it from your disk.
- If a sensitive file is already in history (even a deleted commit), it can still be found - `.gitignore` only prevents future tracking.
- Wildcards: `*.xlsx` matches any .xlsx file anywhere; `data/raw/` ignores the whole folder and everything in it.
