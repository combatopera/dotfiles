#!/usr/bin/env python3
'gpgedit EDITOR that applies the old/new pairs in the JSON file named by $EDITS, each old occurring exactly once.'
from pathlib import Path
import json, os, sys

path = Path(sys.argv[1])
original = text = path.read_text()
for edit in json.loads(Path(os.environ['EDITS']).read_text()):
    count = text.count(edit['old'])
    if 1 != count:
        sys.exit(f"Expected 1 occurrence but got {count}: {edit['old']!r}")
    text = text.replace(edit['old'], edit['new'])
if text != original: # Writing touches mtime, which is what makes gpgedit re-encrypt.
    path.write_text(text)
