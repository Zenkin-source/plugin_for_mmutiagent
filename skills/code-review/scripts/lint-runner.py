#!/usr/bin/env python3
"""
Lint Runner: Run appropriate linters based on file type.

Usage: python3 lint-runner.py <file-path>
"""

import sys
import subprocess
import os


LINTERS = {
    ".py": [["pylint", "--exit-zero"], ["flake8", "--exit-zero"]],
    ".js": [["eslint", "--quiet"]],
    ".ts": [["eslint", "--quiet"]],
    ".tsx": [["eslint", "--quiet"]],
    ".jsx": [["eslint", "--quiet"]],
}


def run_linters(file_path: str) -> list:
    """Run applicable linters for the given file and return results."""
    ext = os.path.splitext(file_path)[1]
    linter_configs = LINTERS.get(ext, [])
    results = []

    for cmd_template in linter_configs:
        cmd = cmd_template + [file_path]
        try:
            result = subprocess.run(
                cmd, capture_output=True, text=True, timeout=30
            )
            results.append(
                {
                    "tool": cmd_template[0],
                    "passed": result.returncode == 0,
                    "output": result.stdout or result.stderr,
                }
            )
        except FileNotFoundError:
            results.append(
                {"tool": cmd_template[0], "passed": True, "output": "(not installed)"}
            )
        except subprocess.TimeoutExpired:
            results.append(
                {"tool": cmd_template[0], "passed": False, "output": "(timed out)"}
            )

    return results


def main():
    if len(sys.argv) < 2:
        print("Usage: lint-runner.py <file-path>")
        sys.exit(1)

    file_path = sys.argv[1]
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        sys.exit(1)

    results = run_linters(file_path)
    for r in results:
        status = "✅" if r["passed"] else "⚠️"
        print(f"{status} {r['tool']}: {r['output'][:200]}")


if __name__ == "__main__":
    main()
