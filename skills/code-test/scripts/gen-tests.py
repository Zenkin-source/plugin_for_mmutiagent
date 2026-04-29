#!/usr/bin/env python3
"""
Test Generator: Analyzes source files and generates test templates.

Usage: python3 gen-tests.py <source-file> [framework]
Frameworks: pytest, jest (default: pytest)
"""

import sys
import ast
import os
from pathlib import Path


def extract_functions_python(file_path: str) -> list:
    """Extract function names and their arguments from a Python file."""
    with open(file_path) as f:
        tree = ast.parse(f.read())

    functions = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            args = [arg.arg for arg in node.args.args]
            functions.append({"name": node.name, "args": args})
    return functions


def generate_pytest_tests(functions: list, module_name: str) -> str:
    """Generate PyTest test file content."""
    lines = [
        f'"""Tests for {module_name}."""',
        "",
        f"import {module_name}",
        "",
        "",
    ]

    for func in functions:
        lines.append(f"def test_{func['name']}():")
        lines.append(f'    """Test {func["name"]}."""')
        lines.append(f"    result = {module_name}.{func['name']}(")
        lines.append(
            "        " + ", ".join(func["args"]) if func["args"] else "        # TODO: add args"
        )
        lines.append("    )")
        lines.append("    assert result is not None")
        lines.append("")
        lines.append("")

    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: gen-tests.py <source-file> [framework]")
        sys.exit(1)

    source_file = sys.argv[1]
    if not os.path.exists(source_file):
        print(f"File not found: {source_file}")
        sys.exit(1)

    ext = os.path.splitext(source_file)[1]
    module_name = Path(source_file).stem

    if ext == ".py":
        functions = extract_functions_python(source_file)
        test_content = generate_pytest_tests(functions, module_name)
        test_file = f"test_{module_name}.py"
        Path(test_file).write_text(test_content)
        print(f"Generated {len(functions)} test cases → {test_file}")
    else:
        print(f"Unsupported file type: {ext}")
        sys.exit(1)


if __name__ == "__main__":
    main()
