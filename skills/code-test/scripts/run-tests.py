#!/usr/bin/env python3
"""
Test Runner: Detects and runs tests for the current project.

Usage: python3 run-tests.py [directory] [framework]
Frameworks: pytest, jest (auto-detect by default)
"""

import sys
import subprocess
import os
from pathlib import Path


def detect_framework(directory: str) -> str | None:
    """Auto-detect the testing framework in the given directory."""
    dir_path = Path(directory)

    if (dir_path / "pytest.ini").exists() or (dir_path / "setup.cfg").exists():
        return "pytest"
    if (dir_path / "jest.config.js").exists() or (dir_path / "package.json").exists():
        return "jest"
    if any(dir_path.rglob("test_*.py")) or any(dir_path.rglob("*_test.py")):
        return "pytest"
    return None


def run_tests(directory: str, framework: str | None = None) -> dict:
    """Run tests and return results summary."""
    framework = framework or detect_framework(directory)

    if framework == "pytest":
        result = subprocess.run(
            ["python3", "-m", "pytest", directory, "-v", "--tb=short"],
            capture_output=True,
            text=True,
            timeout=120,
        )
    elif framework == "jest":
        result = subprocess.run(
            ["npx", "jest", "--verbose"],
            capture_output=True,
            text=True,
            timeout=120,
            cwd=directory,
        )
    else:
        return {"error": "No test framework detected", "framework": None}

    return {
        "framework": framework,
        "passed": result.returncode == 0,
        "output": result.stdout[-500:],
        "errors": result.stderr[-500:] if result.stderr else "",
    }


def main():
    directory = sys.argv[1] if len(sys.argv) > 1 else "."
    framework = sys.argv[2] if len(sys.argv) > 2 else None

    results = run_tests(directory, framework)
    if "error" in results:
        print(f"⚠ {results['error']}")
    else:
        status = "✅ Tests passed" if results["passed"] else "❌ Tests failed"
        print(f"{status} ({results['framework']})")
        print(results["output"])


if __name__ == "__main__":
    main()
