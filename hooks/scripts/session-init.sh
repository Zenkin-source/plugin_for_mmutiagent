#!/usr/bin/env bash
# Session init: show welcome message and check tool availability

set -euo pipefail

echo "🔧 Code Workflow Plugin loaded"
echo "   Skills: code-gen, code-review, code-test, code-optimize, code-docs"
echo "   Commands: /workflow"

# Check availability of common tools (warn-only)
missing=()
for tool in python3 node git; do
  command -v "$tool" &>/dev/null || missing+=("$tool")
done

if [ ${#missing[@]} -gt 0 ]; then
  echo "   ⚠ Missing tools: ${missing[*]}"
fi

exit 0
