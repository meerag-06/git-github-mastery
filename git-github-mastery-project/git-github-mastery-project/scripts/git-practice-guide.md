# Guided Git Practice

Run these commands from the root of the extracted project folder.

```bash
git init
git status
git add .
git commit -m "Add starter task tracker"
git switch -c feature/add-task
```

Now edit `sample-project/task_tracker.py` and add another item to the `tasks` list.

```bash
git diff
git add sample-project/task_tracker.py
git commit -m "Add a new practice task"
git switch main
git merge feature/add-task
git log --oneline
```

If Git says the branch `main` does not exist, check your branch name using `git branch`. If the initial branch is `master`, switch to `master`, or rename the current branch with `git branch -M main`.

## Connect to GitHub

Create a new repository on GitHub. If the repository is empty, connect and push:

```bash
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git branch -M main
git push -u origin main
```

Use the actual URL shown by GitHub. If `origin` already exists, inspect it with `git remote -v` rather than adding it again.
