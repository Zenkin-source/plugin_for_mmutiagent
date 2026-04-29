---
name: code-test
description: Use when the user asks to "test", "add tests", "generate test cases", "write unit tests", "increase coverage", "write integration tests", or "run tests". Triggers on "test this function", "add unit tests", "generate test cases", "create test suite".
model: deepseek-v4-pro
allowed-tools: Read, Write, Bash, Grep
---

# Code Test Generation

Generate comprehensive test suites covering unit tests, integration tests, and edge cases.

## Workflow

1. **Analyze Code** — Identify functions, classes, and modules to test
2. **Plan Test Coverage** — Map out test cases: happy path, edge cases, error states
3. **Generate Tests** — Create test files following project conventions
4. **Run Tests** — Execute tests via scripts/run-tests.py
5. **Report Results** — Show pass/fail summary and coverage gaps

## Test Generation Guidelines

- Unit tests for all public functions and methods
- Integration tests for API endpoints and data flows
- Edge cases: empty input, null values, boundary conditions
- Error cases: invalid input, network failure, permission denied
- Mock external dependencies where appropriate
- Follow testing framework conventions (PyTest fixtures, Jest describes)

## Supported Frameworks

| Language | Framework |
|----------|-----------|
| Python | PyTest |
| JavaScript/TypeScript | Jest |
| Python (legacy) | unittest |

## Trigger Examples

- "Add unit tests for this Python module"
- "Generate test cases for the user authentication API"
- "Write integration tests for the database layer"
- "Create a test suite for this utility library"
