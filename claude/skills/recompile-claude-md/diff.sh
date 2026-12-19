#!/bin/bash
# Open diffuse on the committed vs working plaintext of the encrypted base profile.
# Both plaintexts live only in gpgedit temp dirs; saving the right pane re-encrypts into the working file.
set -e
skill="$(dirname "$0")"
gpgpath="$(dirname "$(readlink -f ~/.claude/CLAUDE.md)")/.profile/base.md.gpg"
committed="$(mktemp -d)"
trap 'rm -rf "$committed"' EXIT # Holds only ciphertext, but would otherwise accumulate in /tmp.
git -C "$(dirname "$gpgpath")" show "HEAD:./$(basename "$gpgpath")" > "$committed/$(basename "$gpgpath")"
GPGPATH="$gpgpath" EDITOR="$skill/diffouter.sh" gpgedit "$committed/$(basename "$gpgpath")"
