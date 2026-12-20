---
name: fastmerge
description: Commit any uncommitted work on the current git branch, merge the branch into the default branch, then delete it. Only when the user types /fastmerge.
disable-model-invocation: true
---

# Fast merge

Merge the current branch into the default branch in one go, without pushing anything.

1. **Check the state with fresh commands,** since the user often runs git in parallel:
   - The current branch, and the default branch: `trunk`, `main` or `master`, whichever exists locally. If more than one exists, ask which.
   - If the current branch is the default branch, stop and say there's nothing to merge.
   - `git status --short`, and `git log --oneline <default>..HEAD` for the commits already on the branch.
2. **Commit uncommitted work** that belongs to the branch:
   - Include files changed in this session for the branch's work, and files whose diff clearly fits it.
   - Changes can come from the user's own git work or other tools. If any file looks unrelated, ask before including it, naming each file. Files left out stay uncommitted and carry over to the default branch.
   - Commit only the chosen paths, with `git commit <paths>` or explicit staging, so unrelated staged changes stay staged and uncommitted.
   - Write the message per CLAUDE.md's commit rules, including the content-free message for encrypted files.
   - If there's nothing to commit and the branch has no commits of its own, stop and say so.
3. **Merge:**
   - Switch to the default branch and run `git merge --ff-only <branch>`.
   - If that fails because the default branch has moved on, and the branch has no upstream and isn't on any remote (`git branch -r --contains <branch>` prints nothing), rebase it onto the default branch and try the fast-forward again. Otherwise merge with `git merge --no-ff`.
   - On a conflict, abort the rebase or merge, switch back to the branch, and report. Don't resolve conflicts without asking.
4. **Delete the branch** with `git branch -d <branch>`, never `-D`. Never delete a remote branch; if one exists, say it's left for the user.
5. **Report** the commits now on the default branch, with hashes, and any hook output, such as whether a push started. Never push.
