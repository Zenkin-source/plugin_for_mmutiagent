---
name: code-gen
description: Use when the user asks to "create", "generate", "build", "scaffold", "write", "implement", or "develop" new code, project structure, or feature implementation. Triggers on requests like "create a REST API", "build a React component", "scaffold a Python project", "write a CLI tool".
model: deepseek-v4-pro
allowed-tools: Read, Write, Bash, Grep
---

# Code Generation

Generate production-quality code with proper structure, error handling, and type safety.

## Workflow

1. **Understand Requirements** — Clarify inputs, outputs, constraints, and edge cases
2. **Choose Design Pattern** — Select appropriate pattern from references/patterns.md
3. **Scaffold Structure** — Create file tree and module skeleton
4. **Generate Implementation** — Write core logic with error handling
5. **Add Type Annotations** — Ensure type safety and IDE support
6. **Basic Validation** — Quick syntax and import check

## Output Standards

- All generated code must include type annotations (Python: type hints, JS: JSDoc/TS)
- Follow language-specific style guides:
  - Python: PEP 8
  - JavaScript/TypeScript: StandardJS
  - Others: community standard
- Include basic error handling for I/O operations
- Keep functions focused (< 50 lines per function)
- Add docstrings for public APIs

## Model Strategy

- **DeepSeek-V4**: Primary code generation (strong reasoning for complex logic)
- Simple scaffolding can skip to lighter models
- Use scripts/model-router.py for automatic model selection

## Trigger Examples

- "Create a FastAPI REST API with CRUD endpoints"
- "Build a React todo app component"
- "Generate a Python CLI tool using argparse"
- "Scaffold a TypeScript library project"
