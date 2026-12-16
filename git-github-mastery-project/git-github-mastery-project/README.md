# Git & GitHub Mastery – Practical Version Control Project

A beginner-friendly, hands-on project to practise Git and GitHub using a sample Python task tracker.

## What you will learn
- Create and initialize a Git repository
- Check repository status
- Stage and commit changes
- View commit history
- Create and switch branches
- Merge a feature branch
- Connect a local repository to GitHub
- Push and pull changes
- Create a `.gitignore` file
- Understand a basic merge conflict

## Project structure
```text
git-github-mastery-project/
├── README.md
├── .gitignore
├── docs/
│   ├── git-command-cheatsheet.md
│   └── practice-exercises.md
├── scripts/
│   └── git-practice-guide.md
└── sample-project/
    └── task_tracker.py
```

## Requirements
- Git installed on your computer
- A GitHub account
- VS Code (recommended)

Check Git installation:
```bash
git --version
```

## Practise in VS Code (Windows)
1. Extract this ZIP.
2. Open the extracted folder in VS Code.
3. Open Terminal → New Terminal.
4. Configure your identity once (use your own details):
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.com"
   ```
5. Initialize the repository:
   ```bash
   git init
   git status
   ```
6. Stage and commit the starter files:
   ```bash
   git add .
   git commit -m "Initial commit"
   ```
7. Create a feature branch:
   ```bash
   git switch -c feature/update-task-tracker
   ```
8. Edit `sample-project/task_tracker.py`, then stage and commit:
   ```bash
   git add .
   git commit -m "Update task tracker"
   ```
9. Return to the main branch and merge:
   ```bash
   git switch main
   git merge feature/update-task-tracker
   ```
   If your initial branch is named `master`, use `master` instead of `main`, or rename it with `git branch -M main`.
10. Create an empty GitHub repository. Follow GitHub's instructions to connect your local repo, then push:
   ```bash
   git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
   git branch -M main
   git push -u origin main
   ```

## Important
Replace the example GitHub URL with your own repository URL. Do not upload passwords, API keys, `.env` files, or other secrets. The `.gitignore` file excludes common temporary files, but always check `git status` before committing.

## Submission evidence
Add screenshots of `git status`, commit history, branch creation/merge, and your GitHub repository page. Complete the practice exercises and update your own notes.
