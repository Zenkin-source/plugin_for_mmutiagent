# Security Rules Reference

## Input Validation
- [ ] All user input is validated (type, length, format, range)
- [ ] SQL queries use parameterized statements (no string concatenation)
- [ ] File paths are sanitized to prevent path traversal
- [ ] URLs and redirects are validated against allowlist

## Authentication & Authorization
- [ ] Passwords use strong hashing (bcrypt, argon2)
- [ ] JWT tokens have expiration and proper signature
- [ ] Rate limiting is applied to auth endpoints
- [ ] Role-based access control is enforced server-side
- [ ] Session tokens are random and securely stored

## Data Protection
- [ ] Sensitive data is encrypted at rest and in transit
- [ ] No secrets/hardcoded credentials in source code
- [ ] Environment variables for configuration
- [ ] Proper CORS configuration (not wildcard for production)
- [ ] CSRF protection for state-changing requests

## Common Vulnerabilities
- SQL Injection: Use ORM or parameterized queries
- XSS: Escape HTML output, use Content-Security-Policy
- Command Injection: Avoid shell=True, sanitize inputs
- SSRF: Validate URLs, restrict to allowed domains
- Insecure Deserialization: Use safe serialization formats

## Dependency Security
- [ ] No known-vulnerable packages
- [ ] Dependencies are pinned to specific versions
- [ ] Regular `pip audit` or `npm audit` runs

## Output encoding (prevent XSS)
Context: HTML, JavaScript, CSS, URL — each needs different encoding
