# Solutions - Exercise 2

## Terminal Solution

```bash
# Part A: Create and commit
echo "name,value" > data/processed/my_analysis.csv
git status                    # "Untracked files: data/processed/my_analysis.csv"
git add data/processed/my_analysis.csv
git status                    # "Changes to be committed"
git commit -m "Add my_analysis.csv to processed folder"
git push

# Part B: Rename
git mv data/processed/my_analysis.csv data/processed/survey_results.csv
git status                    # "renamed: data/processed/my_analysis.csv -> data/processed/survey_results.csv"
git commit -m "Rename my_analysis.csv to survey_results.csv"
git push

# Part C: Delete
git rm data/processed/survey_results.csv
git status                    # "deleted: data/processed/survey_results.csv"
git commit -m "Remove survey_results.csv"
git push
```

### Challenge: Stage only some changes
```bash
# Edit two files:
# echo "change 1" >> ReadMe.md
# echo "change 2" >> data/processed/notes.csv

# Stage only one of them:
git add ReadMe.md
git status                    # ReadMe.md staged; notes.csv still unstaged
git commit -m "Update README only"

# Now stage and commit the second:
git add data/processed/notes.csv
git commit -m "Add notes.csv"
git push
```

## Web Solution

**Create:** Go to `data/processed/` → **Add file** → **Create new file** → name it `my_analysis.csv` → add content → **Commit changes**.

**Rename:** Open the file → ✏️ pencil → click the filename in the path bar at the top and type the new name → scroll to **Commit changes**.

**Delete:** Open the file → click the **⋮** three-dot menu (top right of the file view) → **Delete file** → commit.

## Key Takeaways
- `git status` is your best friend - check it before and after every step.
- Use `git mv` and `git rm` so Git tracks renames and deletions properly.
- You can stage individual files to control exactly what goes in each commit.
- Every commit should represent one logical change with a clear message.
