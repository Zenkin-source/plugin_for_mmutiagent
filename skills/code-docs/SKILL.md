---
name: code-docs
description: Use when the user asks to "document", "add docs", "generate documentation", "write docstring", "create README", "add JSDoc", or "document this".
model: deepseek-v4-pro
allowed-tools: Read, Write, Edit, Bash
---

# Documentation Generation

Generate and maintain project documentation including docstrings, READMEs, API docs, and guides.

## Workflow

1. **Extract** — Parse code structure, interfaces, and public APIs
2. **Generate** — Create documentation following the project's doc standard
3. **Format** — Apply consistent formatting and structure
4. **Output** — Generate in the requested format (Markdown, reST, etc.)

## Documentation Standards

### Python (Google-style docstrings)
```python
def function_name(param1: str, param2: int) -> bool:
    """Short description.

    Args:
        param1: Description of param1
        param2: Description of param2

    Returns:
        Description of return value

    Raises:
        ValueError: When param2 is negative
    """
```

### JavaScript (JSDoc)
```javascript
/**
 * Short description.
 * @param {string} param1 - Description of param1
 * @param {number} param2 - Description of param2
 * @returns {boolean} Description of return value
 */
```

### README Structure
- Project title and description
- Installation instructions
- Usage examples
- API reference
- Configuration options
- Contributing guidelines
- License

## Trigger Examples

- "Add docstrings to all functions in this module"
- "Generate a README for this project"
- "Document this API with JSDoc annotations"
- "Create API reference documentation"
