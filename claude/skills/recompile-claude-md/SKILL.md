---
name: recompile-claude-md
description: Recompile the user's global CLAUDE.md profile (encrypted .profile/base.md.gpg, plus plain-text .profile/home.md for ~/projects) from auto-memories, edit via gpgedit, review the diff in diffuse, then retire the folded-in memories. Use when the user says "recompile claude.md" or asks to fold memories into CLAUDE.md.
---

# Recompile CLAUDE.md

`~/.claude/CLAUDE.md` is a symlink to a stub in the dotfiles repo. The stub includes files from its sibling `.profile` directory:
- `base.md.gpg`: the general rules, symmetrically encrypted, included everywhere.
- `home.md`: plain text, included only when the working directory is ~/projects. It holds the rules specific to ~/projects.
- `work.md`: included in any other working directory. Leave it alone unless the user asks.

Never write the plaintext of `base.md.gpg` to a lasting file. Every read and write of it goes through `gpgedit`: it decrypts to a temp dir, runs `$EDITOR` on that copy, and re-encrypts only if the file changed, using the passphrase stored in `gpgedit pass`, so no pinentry prompt appears. `$EDITOR` must be a single executable path, with no arguments. `home.md` is ordinary plain text: read and edit it with the normal file tools.

Scripts live in this skill's directory (written `$SKILL` below). Run them through `readlink -f` so you get the dotfiles copy.

```bash
SKILL="$(dirname "$(readlink -f ~/.claude/skills/recompile-claude-md/SKILL.md)")"
PROFILE="$(dirname "$(readlink -f ~/.claude/CLAUDE.md)")/.profile"
GPG="$PROFILE/base.md.gpg"
```

## Steps

1. **Read the current rules.** Run `EDITOR="$SKILL/show.sh" gpgedit "$GPG"`, which ends with "File not modified.", and read `$PROFILE/home.md`. The "Compiling CLAUDE.md" section of `base.md.gpg` governs the rest of these steps.
2. **Read the memories.** Look in every `~/.claude/projects/*/memory/` folder. Some are symlinks to others, so skip duplicates. Read `MEMORY.md` and each memory file.
3. **Decide which memories to fold in, and where.**
   - General rules go in `base.md.gpg`. Leave out anything specific to a project or directory: names of projects, files or paths, and examples drawn from them.
   - Rules that apply only under ~/projects (overrides of base rules, local conventions) go in `home.md`. It is plain text in the dotfiles repo, so if a rule looks sensitive, ask before moving it there.
   - Project facts, reminders and ideas stay in memory.
   - Reword each rule in CLAUDE.md's style (short imperative bullets) and put it in the section it belongs to, giving `home.md` the same section headings as `base.md.gpg`. Merge it with an existing bullet where they overlap. Don't copy the memories' Why/How headings.
4. **Apply the change.**
   - For `base.md.gpg`: write a JSON list of `{"old": ..., "new": ...}` pairs to a file in the scratchpad. Each `old` must occur exactly once in the plaintext. Then run `EDITS=<that file> EDITOR="$SKILL/apply.py" gpgedit "$GPG"`. If an `old` isn't found, `apply.py` exits without writing, so nothing is re-encrypted. Delete the edits file afterwards.
   - For `home.md`: edit it directly.
5. **Show the diff.** If `base.md.gpg` changed, run `bash "$SKILL/diff.sh"` in the background. It opens diffuse with the committed version on the left and the working version on the right. Tell the user that saving the right pane re-encrypts into the working file. If `home.md` changed, say so; it is plain text, so the user can diff it themselves.
6. **Retire the memories.** After the user has reviewed the diff, delete each memory that was folded in and remove its line from `MEMORY.md`. Keep the ones you left out. Fix any `[[links]]` that pointed to deleted memories.
7. **Offer to commit** the changed files under `claude/.profile/` in the dotfiles repo. Use the content-free message "update" whenever `base.md.gpg` is among them. Don't commit unless the user says to.

To check the result, run step 1's command again. Don't decrypt with plain `gpg`: after `gpgedit` re-encrypts, the new salt makes plain `gpg` prompt through pinentry.
