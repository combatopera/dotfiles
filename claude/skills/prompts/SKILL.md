---
name: prompts
description: List the user's own prompts from a Claude Code session, with times, from ~/.claude/history.jsonl. Only when the user types /prompts.
disable-model-invocation: true
---

# Prompts

Show the user every prompt they typed in a session, oldest first.

1. **Pick the session:**
   - If the arguments contain a session ID (a UUID), use it.
   - Otherwise use the current session: `$CLAUDE_CODE_SESSION_ID`.
2. **List the prompts** with one command:
   ```sh
   jq -r --arg s "$SESSION" 'select(.sessionId == $s) | "\(.timestamp / 1000 | strflocaltime("%m-%d %H:%M"))  \(.display)"' ~/.claude/history.jsonl
   ```
   Only if the arguments ask to leave out slash commands, insert `select(.display | startswith("/") | not) | ` after the first `select(…) | `.
3. **Show the result:** command output doesn't reach the user, so put the list in the reply, verbatim, in a code block. Don't summarise, reword or shorten any prompt. If there are none, say so and name the session ID used.

Pasted text appears as its placeholder, such as `[Pasted text #1]`; the content itself is under `pastedContents`, which this skill doesn't show.
