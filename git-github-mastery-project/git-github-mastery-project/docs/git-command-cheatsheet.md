# Git Command Cheat Sheet

| Command | Purpose |
|---|---|
| `git --version` | Check installed Git version |
| `git config --global user.name "Your Name"` | Set commit author name |
| `git config --global user.email "you@example.com"` | Set commit author email |
| `git init` | Initialize a repository |
| `git status` | Show working-tree status |
| `git add .` | Stage changes in the current folder |
| `git commit -m "message"` | Create a commit |
| `git log --oneline` | View compact commit history |
| `git diff` | View unstaged changes |
| `git branch` | List local branches |
| `git switch -c branch-name` | Create and switch to a branch |
| `git switch main` | Switch to main |
| `git merge branch-name` | Merge a branch into the current branch |
| `git remote -v` | List remote repositories |
| `git remote add origin URL` | Add a remote |
| `git push -u origin main` | Push main and set upstream |
| `git pull` | Fetch and integrate remote changes |
| `git clone URL` | Copy a remote repository locally |

**Tip:** `git add` stages changes; `git commit` records staged changes locally; `git push` sends commits to a remote repository.
