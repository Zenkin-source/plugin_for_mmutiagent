---
name: code-optimize
description: Use when the user asks to "optimize", "speed up", "improve performance", "reduce memory usage", "refactor for performance", "make it faster", "reduce complexity", or "tune".
model: glm-5.1
allowed-tools: Read, Edit, Bash, Grep
---

# Code Optimization

Analyze and improve code performance, memory usage, and algorithmic efficiency.

## Workflow

1. **Profile** — Identify performance bottlenecks and hot paths
2. **Analyze** — Check algorithm complexity (time & space)
3. **Optimize** — Apply targeted optimizations with minimal readability trade-off
4. **Validate** — Verify correctness after optimization
5. **Document** — Note performance improvements and trade-offs

## Optimization Focus Areas

- **Algorithm**: Replace O(n²) with O(n log n) where possible, use appropriate data structures
- **I/O**: Batch operations, add caching, reduce redundant calls
- **Memory**: Object reuse, lazy loading, streaming for large datasets
- **Concurrency**: Async I/O, parallel processing, thread pooling
- **Database**: Query optimization, indexing, connection pooling

## Principles

- Measure before optimizing — don't optimize without data
- Preserve readability — add comments explaining WHY an optimization exists
- Maintain backwards compatibility
- Always verify with benchmarks

## Trigger Examples

- "Optimize this data processing pipeline"
- "Reduce memory usage in this function"
- "Speed up this database query"
- "Refactor this loop for better performance"
