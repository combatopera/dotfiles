#!/bin/bash
# Delete the current Claude Code session, then exit it. Run from inside the session by the retire skill.
set -e
sid="$CLAUDE_CODE_SESSION_ID"
pid="$CLAUDE_PID"
[[ "$sid" =~ ^[0-9a-f-]{36}$ && -n "$pid" ]] || { echo "Not inside a Claude Code session." >&2; exit 1; }
# Delete only once Claude has exited, so nothing it writes on the way out survives.
setsid bash -c '
    while kill -0 "$2" 2>/dev/null; do sleep .2; done
    rm -rf ~/.claude/projects/*/"$1".jsonl ~/.claude/projects/*/"$1" ~/.claude/file-history/"$1" ~/.claude/session-env/"$1" /tmp/claude-$(id -u)/*/"$1" "$XDG_RUNTIME_DIR/claude-turn-$1"
' scrap "$sid" "$pid" </dev/null >/dev/null 2>&1 &
kill -TERM "$pid"
