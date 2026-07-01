# Exercise 11 - Lab Website: Final Project

[← Back to README](../../ReadMe.md)

## Background and Goal
This is the capstone exercise. You will use every skill from exercises 1–10 to complete a real mini-project: adding your own bio and photo to the lab website.

The rules mirror what you'd encounter on a real lab repo:
- You need your own feature branch (no direct commits to `main`).
- A Pull Request is required, and it must use the PR template.
- The lab website owner (Renata) must approve your PR before it merges.
- GitHub Actions checks must pass before merging.

By the end, your bio and photo will be part of the lab website alongside your labmates'.

## Files to edit/add
- `lab_website_bio_image/template_bio.md` - copy this, rename it, and fill in your information
- `lab_website_bio_image/<your_name>.jpg` (or `.png`) - your photo

---

## Instructions

| Task | Terminal | GitHub Web |
| ---- | -------- | ---------- |
| **1. Create a personal feature branch** | `git switch main && git pull` → `git switch -c feature/<your-name>` | Branch dropdown → type `feature/<your-name>` → **Create branch** |
| **2. Copy the bio template** | `cp lab_website_bio_image/template_bio.md lab_website_bio_image/<your_name>_bio.md` | In `lab_website_bio_image/` → **Add file** → **Create new file** → name it `<your_name>_bio.md` → copy template content |
| **3. Fill in your bio** | Open `lab_website_bio_image/<your_name>_bio.md` and replace each `[placeholder]` field | Edit the file in the browser |
| **4. Add your photo** | Copy your photo into `lab_website_bio_image/` and name it `<your_name>.jpg` (or `.png`) → `git add lab_website_bio_image/` | **Add file** → **Upload files** → drag your photo into `lab_website_bio_image/` |
| **5. Commit your changes** | `git add lab_website_bio_image/` → `git commit -m "Add <your name> bio and photo"` | **Commit changes** (ensure you're on your feature branch!) |
| **6. Push your branch** | `git push -u origin feature/<your-name>` | (already on GitHub) |
| **7. Open a PR** | Terminal prints a URL - open it | **Compare & pull request** |
| **8. Fill in the PR template** | - | Fill in all sections of the PR template: what you added, how to verify (view the bio/photo), tag any related issues |
| **9. Review a classmate's PR** | - | Go to **Pull requests** → open a classmate's PR → **Files changed** → leave an inline comment on something specific |
| **10. Address review feedback** | Edit your bio/photo based on feedback → commit and push to the same branch | Edit on web → commit to the same branch |
| **11. Watch CI checks pass** | - | Checks appear at the bottom of the PR - click **Details** if any fail |
| **12. Merge** | - | Once Renata approves and checks pass → **Squash and merge** → **Confirm** |
| **13. Delete your branch** | `git branch -d feature/<your-name>` | Click **Delete branch** after merging |
| **14. Pull main locally** | `git switch main && git pull` | - |

---

## What a good bio includes
See `lab_website_bio_image/template_bio.md` for the full template. At minimum:
- Your name and role (PhD student, postdoc, RA, etc.)
- Your research interests (2–3 sentences)
- Your pronouns (optional)
- A professional/semi-professional photo

## Challenge
After your PR is merged, go look at the complete network graph (**Insights → Network**) and find your branch in the history. Then look at `main`'s commit log - find the squash commit that represents your PR.
