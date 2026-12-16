---
name: recompile-claude-md
description: Recompile the user's global encrypted CLAUDE.md (.CLAUDE.md.gpg) from auto-memories, edit it via gpgedit, review the diff in diffuse, then retire the folded-in memories. Use when the user says "recompile claude.md" or asks to fold memories into CLAUDE.md.
---

# Recompile CLAUDE.md

`~/.claude/CLAUDE.md` is a symlink to a stub in the dotfiles repo. The stub includes its sibling `.CLAUDE.md.gpg`, which is symmetrically encrypted. Never write its plaintext to a lasting file. Every read and write goes through `gpgedit`: it decrypts to a temp dir, runs `$EDITOR` on that copy, and re-encrypts only if the file changed, using the passphrase stored in `gpgedit pass`, so no pinentry prompt appears. `$EDITOR` must be a single executable path, with no arguments.

Scripts live in this skill's directory (written `$SKILL` below). Run them through `readlink -f` so you get the dotfiles copy.

```bash
SKILL="$(dirname "$(readlink -f ~/.claude/skills/recompile-claude-md/SKILL.md)")"
GPG="$(dirname "$(readlink -f ~/.claude/CLAUDE.md)")/.CLAUDE.md.gpg"
```

## Steps

1. **Read the current rules.** Run `EDITOR="$SKILL/show.sh" gpgedit "$GPG"`. It ends with "File not modified." Its "Compiling CLAUDE.md" section governs the rest of these steps.
2. **Read the memories.** Look in every `~/.claude/projects/*/memory/` folder. Some are symlinks to others, so skip duplicates. Read `MEMORY.md` and each memory file.
3. **Decide which memories to fold in.** Keep only general rules. Leave out anything specific to a project or directory: names of projects, files or paths, and examples drawn from them. Reword each rule in CLAUDE.md's style (short imperative bullets) and put it in the section it belongs to. Merge it with an existing bullet where they overlap. Don't copy the memories' Why/How headings.
4. **Apply the change.** Write a JSON list of `{"old": ..., "new": ...}` pairs to a file in the scratchpad. Each `old` must occur exactly once in the plaintext. Then run `EDITS=<that file> EDITOR="$SKILL/apply.py" gpgedit "$GPG"`. If an `old` isn't found, `apply.py` exits without writing, so nothing is re-encrypted. Delete the edits file afterwards.
5. **Show the diff.** Run `bash "$SKILL/diff.sh"` in the background. It opens diffuse with the committed version on the left and the working version on the right. Tell the user that saving the right pane re-encrypts into the working file.
6. **Retire the memories.** After the user has reviewed the diff, delete each memory that was folded in and remove its line from `MEMORY.md`. Keep the ones you left out. Fix any `[[links]]` that pointed to deleted memories.
7. **Offer to commit** `claude/.CLAUDE.md.gpg` in the dotfiles repo. Don't commit unless the user says to.

To check the result, run step 1's command again. Don't decrypt with plain `gpg`: after `gpgedit` re-encrypts, the new salt makes plain `gpg` prompt through pinentry.
