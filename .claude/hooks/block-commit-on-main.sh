#!/usr/bin/env bash
# PreToolUse hook: refuse `git commit` while the project is on main (AGENTS.md: never commit to main).
# Exit 2 blocks the tool call and shows stderr to Claude; exit 0 lets normal permissions decide.

cat > /dev/null  # the tool input on stdin is not needed

branch=$(git -C "${CLAUDE_PROJECT_DIR:-.}" branch --show-current 2>/dev/null)

if [ "$branch" = "main" ]; then
  echo "Blocked: you are on main. Create or switch to a feature branch first (see AGENTS.md)." >&2
  exit 2
fi

exit 0
