---
name: code-review
description: Use when the user asks to "review", "audit", "check", "inspect", "analyze", or "examine" code quality, security, or performance. Triggers on "review this code", "check for bugs", "code audit", "security check", "find issues".
model: glm-5.1
allowed-tools: Read, Grep, Bash
---

# Code Review

Review code for security vulnerabilities, performance issues, and maintainability problems.

## Workflow

1. **Read & Understand** — Read target files and grasp logic flow
2. **Security Scan** — Check against references/security-rules.md
3. **Performance Check** — Check against references/performance-rules.md
4. **Run Automated Checks** — Execute scripts/lint-runner.py
5. **Produce Report** — Categorized findings:

   | Severity | Example |
   |----------|---------|
   | 🔴 Critical | SQL injection, memory leak, auth bypass |
   | 🟡 Warning | Unhandled error, unused variable, code smell |
   | 🔵 Suggestion | Readability, naming, optimization opportunity |

## Model Strategy

- **GLM-5.1**: Code review and analysis (strong at pattern detection)
- Focus on actionable findings, not style nitpicks
- Automated lint for style issues; manual review for logic

## Review Focus Areas

- Security: Input validation, auth, data exposure, dependency risks
- Performance: Algorithm complexity, I/O patterns, caching opportunities
- Maintainability: Code organization, naming, duplication, test coverage
- Error Handling: Edge cases, exception types, recovery paths

## Trigger Examples

- "Review this Python script for security issues"
- "Check my API handler for performance problems"
- "Audit this authentication module"
- "Find bugs in this data processing pipeline"
