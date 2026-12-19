#!/bin/bash
# Open diffuse on the committed vs working plaintext of the encrypted profile file given as $1.
# Both plaintexts live only in gpgedit temp dirs; saving the right pane re-encrypts into the working file.
set -e
skill="$(dirname "$0")"
gpgpath="$(readlink -f "$1")"
committed="$(mktemp -d)"
trap 'rm -rf "$committed"' EXIT # Holds only ciphertext, but would otherwise accumulate in /tmp.
git -C "$(dirname "$gpgpath")" show "HEAD:./$(basename "$gpgpath")" > "$committed/$(basename "$gpgpath")"
GPGPATH="$gpgpath" EDITOR="$skill/diffouter.sh" gpgedit "$committed/$(basename "$gpgpath")"
