"""PreToolUse hook: refuse Bash commands that run Python on a script from stdin (`python -`, `python3 -`).

Why: in this Windows Git Bash setup, `python -` (with or without a heredoc) hung the shell for the full
120 s timeout five times on 2026-11-23, even with stdin redirected from /dev/null. A written rule did not
stop it, so this hook does. `python -c "..."`, `python -m ...` and `python script.py` are not affected.

Input: the hook JSON on stdin (tool_name, tool_input.command). Output: a PreToolUse deny decision as JSON,
or nothing (allow). Test: echo '{"tool_name":"Bash","tool_input":{"command":"python - <<EOF"}}' | python execution/block_python_stdin.py
"""
import json
import re
import sys

# "python" or "python3" (optionally .exe or a path), then a lone "-" as its first argument.
PATTERN = re.compile(r"(?:^|[\s;&|(/\\])python3?(?:\.exe)?\s+-(?=\s|$|[<|;&)])")


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return 0
    if data.get("tool_name") != "Bash":
        return 0
    cmd = str((data.get("tool_input") or {}).get("command") or "")
    if not PATTERN.search(cmd):
        return 0
    json.dump({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": (
            "Blocked: `python -` (a script on stdin) hangs this Windows shell for 120 s. Write the code to a "
            ".py file in your scratchpad with the Write tool and run `python <that file>` instead, or use "
            "`python -c \"...\"` for a one-liner."),
    }}, sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
