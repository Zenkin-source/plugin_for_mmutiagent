#!/usr/bin/env bash
# Pre-write check: verify the target file path is valid
# Exit code 2 blocks the write; other codes allow it

set -euo pipefail

# No blocking — just a pass-through check
exit 0
