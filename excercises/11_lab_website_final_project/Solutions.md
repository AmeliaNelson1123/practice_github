# Solutions - Exercise 11

## Terminal Solution

```bash
# 1. Start from an up-to-date main
git switch main
git pull

# 2. Create your personal branch
git switch -c feature/jane-smith    # replace with your name

# 3. Copy the template
cp lab_website_bio_image/template_bio.md lab_website_bio_image/jane_smith_bio.md

# 4. Edit your bio
# Open lab_website_bio_image/jane_smith_bio.md in your editor
# Replace every [placeholder] with your real information

# 5. Copy your photo
cp /path/to/your/photo.jpg lab_website_bio_image/jane_smith.jpg

# 6. Stage everything
git add lab_website_bio_image/jane_smith_bio.md
git add lab_website_bio_image/jane_smith.jpg
git status    # verify only your two files are staged

# 7. Commit
git commit -m "Add Jane Smith bio and photo"

# 8. Push
git push -u origin feature/jane-smith
# Terminal prints: Create a pull request at https://github.com/.../pull/new/feature/jane-smith
```

On GitHub:
- Open the PR using the URL from the terminal output (or **Compare & pull request** banner).
- Fill in all sections of the PR template.
- Request review from Renata (or tag your lab lead).

Addressing feedback:
```bash
# After receiving review comments, make changes:
# Edit lab_website_bio_image/jane_smith_bio.md

git add lab_website_bio_image/jane_smith_bio.md
git commit -m "Update bio based on review feedback"
git push    # PR updates automatically
```

After approval + green checks:
- On GitHub: **Squash and merge** → confirm → **Delete branch**.

```bash
# Clean up locally
git switch main
git pull
git branch -d feature/jane-smith
```

## Web Solution

1. Branch dropdown → type `feature/jane-smith` → **Create branch from main**.
2. Navigate to `lab_website_bio_image/` → **Add file** → **Create new file** → name `jane_smith_bio.md`.
3. Copy content from `template_bio.md` and fill in your info → **Commit changes**.
4. Back in `lab_website_bio_image/` → **Add file** → **Upload files** → drag your photo → commit.
5. **Compare & pull request** → fill in PR template → **Create pull request**.
6. Review a classmate's PR: **Pull requests** → click a classmate's → **Files changed** → hover over a line → **+** → comment.
7. When approved and checks pass → **Squash and merge** → **Delete branch**.

## Key Takeaways
- This exercise used every skill from the earlier exercises: branching, commits, push, PRs, code review, responding to feedback, CI checks, and merging.
- The PR template ensures every contribution has consistent structure.
- CODEOWNERS (`.github/CODEOWNERS`) is what routes the review automatically to Renata - it's not just a convention, it's enforced by branch protection.
- Squash merge keeps `main`'s history readable: one entry per person's contribution.
