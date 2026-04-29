# Optimization Guide

## Profiling First
Always measure before optimizing. Use:
```bash
# Python
python3 -m cProfile -o profile.stats script.py
pip install py-spy memory_profiler

# JavaScript
node --prof app.js
# Chrome DevTools for frontend
```

## Common Optimizations

### Python
- Use local variables instead of global lookups
- List comprehensions > map/filter
- `set` for membership tests > `list`
- `deque` for queue operations > `list.pop(0)`
- String join > concatenation in loops
- Use `__slots__` for memory-heavy classes

### JavaScript/TypeScript
- Avoid unnecessary re-renders (React.memo, useMemo)
- Debounce search inputs and resize handlers
- Use Web Workers for CPU-heavy tasks
- Tree-shaking and code splitting
- Lazy load images and non-critical resources

### Database
- Index columns used in WHERE, JOIN, ORDER BY
- Avoid SELECT * — fetch only needed columns
- Use connection pooling
- Batch inserts with single transaction
- Consider read replicas for read-heavy workloads

## Trade-offs to Document
- Memory vs Speed: Caching improves speed but uses memory
- Readability vs Performance: Sometimes fast code is less readable
- Development Time vs Optimization: Don't over-optimize early
- Complexity vs Gain: Simple 20% improvement > complex 50% improvement
