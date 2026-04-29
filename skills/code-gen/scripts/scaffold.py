#!/usr/bin/env python3
"""
Project Scaffolder: Creates project structure from templates.

Usage: python3 scaffold.py <project-name> <language> <type>

Languages: python, javascript, typescript
Types: cli, web-api, library, package
"""

import sys
import os
from pathlib import Path


TEMPLATES = {
    "python": {
        "cli": ["main.py", "requirements.txt", "README.md", ".gitignore"],
        "web-api": [
            "main.py",
            "requirements.txt",
            "config.py",
            "README.md",
            ".gitignore",
        ],
        "library": [
            "__init__.py",
            "core.py",
            "utils.py",
            "setup.py",
            "README.md",
            ".gitignore",
        ],
    },
    "typescript": {
        "cli": [
            "src/index.ts",
            "package.json",
            "tsconfig.json",
            "README.md",
            ".gitignore",
        ],
        "web-api": [
            "src/index.ts",
            "src/routes.ts",
            "package.json",
            "tsconfig.json",
            "README.md",
            ".gitignore",
        ],
    },
}


def scaffold(project_name: str, language: str, project_type: str) -> str:
    """Create project directory structure and return the project path."""
    lang_templates = TEMPLATES.get(language, TEMPLATES.get("python", {}))
    files = lang_templates.get(project_type, lang_templates.get("cli", []))

    project_path = Path.cwd() / project_name
    os.makedirs(project_path, exist_ok=True)

    for file_path in files:
        full_path = project_path / file_path
        os.makedirs(full_path.parent, exist_ok=True)
        if not full_path.exists():
            full_path.write_text(f"# {file_path} - {project_name}\n")

    return str(project_path)


def main():
    if len(sys.argv) < 3:
        print('Usage: scaffold.py <project-name> <language> [type]')
        print('Languages: python, typescript')
        print('Types: cli, web-api, library')
        sys.exit(1)

    project_name = sys.argv[1]
    language = sys.argv[2]
    project_type = sys.argv[3] if len(sys.argv) > 3 else "cli"

    path = scaffold(project_name, language, project_type)
    print(f"Scaffolded project at: {path}")


if __name__ == "__main__":
    main()
