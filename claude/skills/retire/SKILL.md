---
name: retire
description: Delete the current Claude Code session and exit, after the user confirms. Only when the user types /retire.
disable-model-invocation: true
---

# Retire this session

1. Ask with AskUserQuestion: "Retire this session? It will be deleted and Claude Code will exit." Options: "Retire" (delete and exit) and "Keep" (carry on).
2. If the answer is Keep, or anything else, say the session is kept and stop.
3. If the answer is Retire, run `bash ~/.claude/skills/retire/retire.sh` with Bash. It ends this session, so write nothing after it.
