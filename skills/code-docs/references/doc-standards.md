# Documentation Standards Reference

## Python Docstrings (Google Style)
```python
def fetch_data(url: str, timeout: int = 30) -> dict | None:
    """Fetch JSON data from a URL.

    Args:
        url: The endpoint URL to fetch from.
        timeout: Request timeout in seconds (default 30).

    Returns:
        Parsed JSON data as dict, or None on failure.

    Raises:
        ValueError: If the URL is empty or malformed.
        ConnectionError: If the server is unreachable.
    """
```

## JavaScript/TypeScript (JSDoc)
```javascript
/**
 * Fetches and parses JSON data from an endpoint.
 *
 * @param {string} url - The endpoint URL
 * @param {number} [timeout=30] - Request timeout in seconds
 * @returns {Promise<object|null>} Parsed JSON or null on failure
 * @throws {Error} When the request fails or returns invalid JSON
 */
async function fetchData(url, timeout = 30) {}
```

## README Structure
```markdown
# Project Name
Brief description (1-2 sentences)

## Installation
Step-by-step setup instructions

## Usage
Code examples showing common use cases

## API Reference
- `function(args)` — description, params, return value

## Configuration
Environment variables, config files

## Contributing
Guidelines for contributors

## License
MIT / Apache 2.0 / etc.
```

## General Guidelines
- One-line docstrings for simple functions
- Multi-line: Short summary line, blank line, then details
- Document public API only (private/internal can skip)
- Use imperative mood ("Fetch data" not "Fetches data")
- Keep examples runnable and up-to-date
