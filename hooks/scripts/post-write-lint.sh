#!/usr/bin/env bash
# Post-write lint: detect file type and run relevant linter
# Only runs if the linter is installed (warn-only, never blocks)

set -euo pipefail

FILE_PATH="${CLAUDE_FILE_PATH:-}"
if [ -z "$FILE_PATH" ] || [ ! -f "$FILE_PATH" ]; then
  exit 0
fi

EXT="${FILE_PATH##*.}"
case "$EXT" in
  py)
    if command -v pylint &>/dev/null; then
      pylint --exit-zero "$FILE_PATH" 2>/dev/null | tail -5
    elif command -v flake8 &>/dev/null; then
      flake8 --exit-zero "$FILE_PATH" 2>/dev/null
    fi
    ;;
  js|ts|jsx|tsx)
    if command -v eslint &>/dev/null; then
      eslint --quiet "$FILE_PATH" 2>/dev/null || true
    fi
    ;;
esac

exit 0
