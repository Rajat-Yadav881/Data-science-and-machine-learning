# Introduction to Version Control (Git & GitHub) — Lecture Notes

## I. Introduction to Version Control

- **Git**: A software tool designed to track code history and manage repositories (directories). It is a **distributed version control system**.
- **Git vs. GitHub**:
  - Git is the local software for tracking changes.
  - GitHub is a web-based service for hosting and storing these repositories online.
- **History**:
  - Linus Torvalds created Git after being frustrated with existing systems.
  - GitHub was later established in 2008 and acquired by Microsoft in 2018.

## II. Getting Started with Git

- **Installation**: Necessary for utilizing Git commands on a local machine.
- **Workflow**: Git operates by tracking changes within a directory, allowing developers to manage versions effectively.

## III. Hands-on Git Basics

- **Core Concept**: Git tracks file states in a repository.
- **Local Repository**: The fundamental unit for keeping track of your code's development history.

## IV. Single User Setup and Commands

- **Status Checking**: Use `git status` to see which files are being tracked, modified, or are untracked.
  ```bash
  git status
  ```
- **Adding Changes**: Use `git add` to stage files for a commit.
  ```bash
  # Stage a single file
  git add filename.txt

  # Stage all changed files
  git add .
  ```
- **Committing**: Use `git commit` to save the staged changes to the history with a descriptive message.
  ```bash
  git commit -m "Add feature: user login functionality"
  ```

## V. Ignoring Files

- **.gitignore**: A special file used to tell Git which files or directories to ignore (e.g., environment files, build folders).
  ```bash
  # Create a .gitignore file
  touch .gitignore
  ```
- **Tracking Management**: Files listed in `.gitignore` are completely overlooked by Git, ensuring sensitive data (like credentials) or temporary files are not committed to the repository.
  ```gitignore
  # Example .gitignore content
  .env
  ```
- **Partial Ignoring**: One can ignore entire directories or specific file extensions to keep the repository clean.
  ```gitignore
  # Ignore an entire directory
  node_modules/
  build/

  # Ignore all files with a specific extension
  *.log
  *.tmp
  ```

  # I. Git Branching and Workflow Management (0:55:58 - 1:13:37)

## Git Branching Concept
- A branch is an independent pointer to a specific commit, allowing parallel development without affecting the main codebase.
- Creating a new branch creates an isolated environment based on the current state of the main branch.

## Essential Commands
| Command | Description |
|---|---|
| `git branch [branch-name]` | Creates a new branch. |
| `git switch [branch-name]` | Switches the working directory to the specified branch. |
| `git switch -c [branch-name]` | A shortcut to create and immediately switch to a new branch. |
| `git branch -d [branch-name]` | Deletes a branch that has been fully merged. |
| `git branch -D [branch-name]` | Force deletes a branch even if it has not been merged. |
| `git log --oneline` | Provides a concise summary of the commit history, useful for verifying current progress on specific branches. |

## Handling Concurrent Tasks
Branching allows for **"context switching,"** where you can pause work on a feature to handle urgent hotfixes on the `master` or `main` branch, then return to your work.

- To switch to the main branch for an urgent fix:
  ```bash
  git switch master   # (or main)
  ```
- After completing the fix and committing, return to your feature branch:
  ```bash
  git switch [feature-branch-name]
  ```
![Alt text](/images/diffBranches.png)

## Merging Branches
To integrate changes from a feature branch back into the main branch, ensure you are on the target branch and use the merge command.

1. **Switch to the destination branch:**
   ```bash
   git switch master   # (or main)
   ```
2. **Merge the feature branch:**
   ```bash
   git merge [feature-branch-name]
   ```
![Alt text](/images/mergedBranch.png)

Git performs a **"merge commit"** to tie the histories together, combining the work from both branches.

**To final merging step1 press enter step2 esc + colon + w + q step3 press enter**

![Alt text](/images/BranchStandard.png)

# Git — Merge Conflicts, Stashing, Tags & Rebase

## I. Handling Merge Conflicts (1:13:37)

- **Concept:** Occurs when Git cannot automatically resolve differences between two branches, typically when both have modified the same lines in a file.
- **Resolution:**
  - Git highlights the conflicting sections with markers (`<<<<<<<`, `=======`, `>>>>>>>`)
  - Manual intervention is required to edit the file and choose which changes to keep
  - After editing, run `git add` to mark the conflict as resolved, followed by `git commit` to finalize the merge

---

## II. Stashing Changes (1:18:53)

- **Purpose:** Temporarily shelves uncommitted changes so you can switch branches to work on something else without losing progress.
- **Workflow:**
  - `git stash` → Saves your current working directory and index state
  - `git stash list` → View all stashed entries
  - `git stash pop` (implied) → Restores the most recently stashed changes to your working directory

---
# Git Stash Workflow

In the video, Harry explains stashing as a way to temporarily save your current work (changes) so you can clean your working directory and switch tasks or fix an urgent issue without committing incomplete code (1:18:53).

## Example Workflow

1. **Stashing Changes**
   When you have unfinished work and need to switch branches or perform a quick fix, run:
   ```
   git stash
   ```
   This saves your current state into a temporary storage area, leaving your working directory clean (1:22:01).

2. **Verifying**
   You can check what is in your stash by running:
   ```
   git stash list
   ```
   (1:22:11)

3. **Working on Urgent Tasks**
   Once the working tree is clean, you can proceed to make other commits or changes. Harry demonstrates this by performing an urgent task—renaming a file—and committing it (1:22:20–1:22:44).

4. **Restoring Changes**
   After the urgent task is finished, you can bring your saved work back using:
   ```
   git stash pop
   ```
   This command applies the stored changes back to your working tree and removes them from the stash list (1:23:03–1:23:15).

## Note

Harry also mentions:
```
git stash apply
```
Use this if you want to apply the changes but keep them in the stash list for potential future use (1:23:32).

## III. Git Tags (1:26:04)

- **Purpose:** Used to mark specific points in the repository history as important, commonly for version releases.
- **Types:**
  - **Annotated Tags:** Include extra metadata (message, date, tagger)
    ```
    git tag -a v1.0 -m "message"
    ```
  - **Lightweight Tags:** A simple pointer to a specific commit
    ```
    git tag v1.1
    ```
- **Verification:**
  - `git tag` → lists all existing tags
  - `git log` → shows tags attached to specific commits

---

## IV. Git Rebase (1:29:08)

- **Concept:** An alternative to merging. Instead of creating a "merge commit," it takes all commits from your feature branch and "replays" them on top of the tip of the main branch.
- **Benefit:** Results in a linear, cleaner commit history by avoiding unnecessary merge commits.
- **Workflow:**
  1. Switch to the feature branch: `git switch [feature-branch]`
  2. Perform rebase: `git rebase [main-branch]`
  3. Switch to the main branch and merge: `git switch [main-branch]` followed by `git merge [feature-branch]`
- **Warning:** Rebasing rewrites history (changes commit hashes). Use with caution on shared branches.

# Hosting Repositories on GitHub (1:38:38 - 1:52:17)

## Authentication and Setup
- When pushing to a private repository for the first time, you must authenticate your local Git environment with GitHub.
- **SSH Keys:** A secure way to link your local machine to your GitHub account
  - Generate a key using `ssh-keygen` in your terminal
  - Copy the public key (`.pub` file) and add it to your GitHub account settings under **"SSH and GPG keys"**

---

## Remote Repository Management
- **Cloning:** Use `git clone [url]` to pull a repository from GitHub to your local machine. Ensure you use the correct URL format (SSH vs HTTPS) based on your authentication setup.
- **Pushing Changes:** Use `git push origin [branch-name]` to send your local commits to the remote GitHub server.
- **Pulling Changes:** Use `git pull` to fetch and merge changes from the remote repository into your local branch, ensuring your local version is up-to-date with team contributions.

---

## Git Fetch vs. Git Pull
| Command | Behavior |
|---|---|
| `git fetch` | Downloads data from the remote repository to your local Git database **without merging** it into your working files. Useful for reviewing changes before integrating them. |
| `git pull` | Downloads remote data and **immediately merges** it into your current working directory — effectively combines `fetch` + `merge`. |

---

## Default Branch Configuration
- Set local Git to default to `main` instead of `master` for all new repositories:
  ```
  git config --global init.defaultBranch main
  ```
  # Git Multi-User Workflow and Collaboration (2:15:35 - 2:27:33)

## Repository Management
- Cloning remote repositories to local machines to begin collaborative development
- Using **GitHub Issues** to assign tasks and communicate specific requirements (e.g., UI or styling tasks) to team members

---

## Feature Branch Development
- Developers create dedicated feature branches (e.g., `feature/initial-ui`) to work on specific tasks, keeping the **main branch stable**

---

## Pull Requests (PRs)
- A mechanism for requesting that changes be merged from a feature branch into the main repository
- Allows for **code review, discussion, and quality control** before integration

---

## Resolving Merge Conflicts
- Conflicts occur when **multiple users modify the same lines of code**

### Resolution Steps
1. **Fetch** the latest changes from the remote repository
2. **Pull** the remote changes to trigger the merge conflict
3. Use **VS Code conflict markers** (e.g., *Accept Incoming Change* vs *Keep Current Change*) to manually resolve differences
4. **Stage** the resolved files, **commit** the merge, and **push** the changes back to the remote server

## for the collabration in project setting>colabration>add friend

## Video
[![Watch the video](https://img.youtube.com/vi/AB3J8ufDYHQ/0.jpg)](https://www.youtube.com/watch?v=AB3J8ufDYHQ)
