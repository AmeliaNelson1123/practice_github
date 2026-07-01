# Solutions - Exercise 8

## Terminal Solution

```bash
# Part 1: Navigate and read
ls "data/files with spaces"
# Output:
# another file.csv    sampe file.txt

cat "data/files with spaces/another file.csv"

# Backslash alternative:
cat data/files\ with\ spaces/another\ file.csv
```

```bash
# Part 2: Create, stage, commit
touch "data/files with spaces/my new file.txt"
echo "Hello from a file with spaces" > "data/files with spaces/my new file.txt"

git status
# => Untracked files:
#      "data/files with spaces/my new file.txt"
# (Git puts quotes around the path automatically)

git add "data/files with spaces/my new file.txt"
git commit -m "Add my new file to files-with-spaces folder"
git push
```

```bash
# Bonus: fix the typo in sampe file.txt
git mv "data/files with spaces/sampe file.txt" "data/files with spaces/sample file.txt"
git status
# => renamed: "data/files with spaces/sampe file.txt" -> "data/files with spaces/sample file.txt"
git commit -m "Fix typo: rename sampe file.txt to sample file.txt"
git push
```

## Web Solution

1. Navigate to `data/` → click the `files with spaces` folder.
2. Click `another file.csv` to view its contents.
3. Go back to the folder → **Add file** → **Create new file**.
4. In the name box, type `my new file.txt` (spaces work fine here).
5. Add content: `Hello from a file with spaces`.
6. Scroll to **Commit changes** → write message → commit.

**Bonus rename on web:** Open `sampe file.txt` → ✏️ → click the filename at the top of the editor → type `sample file.txt` → commit.

## Key Takeaways
- The terminal treats spaces as argument separators - always quote or escape filenames that contain spaces.
- Tab completion is the fastest way: type the first few characters and press Tab, letting the shell handle quoting automatically.
- `git` itself also accepts quoted paths in all its commands (`git add`, `git mv`, `git rm`).
- The web UI never has this problem - it handles spaces just fine in filenames.
