# Solutions — Exercise 12

## Challenge 1: Recover a Deleted Branch

```bash
git switch -c feature/temp
echo "important work" >> ReadMe.md
git add ReadMe.md
git commit -m "temporary work"

git switch main
git branch -D feature/temp    # deleted!

git reflog
# Output includes a line like:
# a1b2c3d HEAD@{2}: commit: temporary work

git switch -c feature/temp a1b2c3d    # restored!
git log --oneline    # "temporary work" is back
```

## Challenge 2: Cherry-pick a Commit

```bash
git switch main
git switch -c feature/cherry-a
echo "A commit 1" >> ReadMe.md && git commit -am "cherry-a: first"
echo "A commit 2" >> ReadMe.md && git commit -am "cherry-a: second"

git switch main
git switch -c feature/cherry-b
echo "B commit 1" >> ReadMe.md && git commit -am "cherry-b: first"
echo "B commit 2" >> ReadMe.md && git commit -am "cherry-b: second (the one I want)"

# Note the SHA of "cherry-b: second"
git log --oneline feature/cherry-b
# d4e5f6g cherry-b: second (the one I want)

git switch feature/cherry-a
git cherry-pick d4e5f6g

git log --oneline
# => d4e5f6g (cherry-picked) cherry-b: second (the one I want)
# => (cherry-a commits)
```

## Challenge 3: Interactive Rebase

```bash
git switch main
git switch -c feature/rebase-test

# Make 4 commits
echo "v1" >> ReadMe.md && git commit -am "wip 1"
echo "v2" >> ReadMe.md && git commit -am "fix 1"
echo "v3" >> ReadMe.md && git commit -am "fix again"
echo "v4" >> ReadMe.md && git commit -am "actually done"

git log --oneline
# => <sha> actually done
# => <sha> fix again
# => <sha> fix 1
# => <sha> wip 1
# => <sha> (previous main commit)

git rebase -i HEAD~4
# Editor opens:
#   pick abc1234 wip 1
#   pick abc1235 fix 1
#   pick abc1236 fix again
#   pick abc1237 actually done
# Change to:
#   pick abc1234 wip 1
#   squash abc1235 fix 1
#   squash abc1236 fix again
#   squash abc1237 actually done
# Save and close. Then write the combined message:
#   "Complete README draft edits"

git log --oneline
# => <new sha> Complete README draft edits
# => (previous main commit)
```

## Challenge 4: Stash Changes

```bash
echo "half-done work" >> ReadMe.md    # edit but don't commit
git status    # "modified: ReadMe.md"

git stash
git status    # clean!

git switch feature/alice    # do urgent work
git switch main

git stash pop
git status    # "modified: ReadMe.md" — your edit is back!

git stash list    # empty now (pop removes from list)
# If you want to save without removing: git stash apply (keeps it in list)
```

## Challenge 5: Tags and Releases

```bash
git tag v1.0.0
git tag    # lists all tags: v1.0.0

git push origin v1.0.0
# Go to GitHub → Releases → Create a new release
# Tag: v1.0.0
# Title: v1.0.0 - Initial release
# Description: First complete version of the lab onboarding repository.

# To delete if needed:
git tag -d v1.0.0               # local
git push origin --delete v1.0.0  # remote
```

## Challenge 6: git bisect

```bash
# Assume HEAD is broken and commit abc0001 (10 commits ago) was good
git bisect start
git bisect bad HEAD
git bisect good abc0001

# Git checks out commit in the middle. Test whether the bug is present.
# If the checked-out commit is bad:
git bisect bad
# If good:
git bisect good
# Repeat until Git says: "abc0005 is the first bad commit"

git bisect reset    # return to HEAD
```
