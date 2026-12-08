#!/bin/sh
OLD="$1" EDITOR="$(dirname "$0")/diffinner.sh" exec gpgedit "$GPGPATH"
