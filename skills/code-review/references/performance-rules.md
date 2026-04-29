# Performance Rules Reference

## Algorithm & Data Structures
- [ ] Choose appropriate data structures (dict/set for lookups, list for sequences)
- [ ] Avoid O(n²) loops over large datasets
- [ ] Use lazy evaluation where possible (generators, iterators)
- [ ] Consider time complexity in hot paths
- [ ] Cache/memoize expensive computation results

## I/O & Database
- [ ] Batch database operations instead of single inserts
- [ ] Use connection pooling for database connections
- [ ] Add proper indexes for query patterns
- [ ] Avoid N+1 query problem (use eager loading)
- [ ] Use async I/O for I/O-bound operations
- [ ] Stream large files instead of loading to memory

## Memory
- [ ] Avoid unnecessary object creation in loops
- [ ] Use `__slots__` for classes with many instances
- [ ] Release large data structures when no longer needed
- [ ] Use memory profiling to identify leaks
- [ ] Consider object pooling for expensive objects

## Concurrency
- [ ] Thread pool for I/O-bound tasks
- [ ] Process pool for CPU-bound tasks
- [ ] Async/await for network I/O
- [ ] Proper locking for shared state
- [ ] Connection limits for external services

## Frontend
- [ ] Debounce/throttle event handlers
- [ ] Virtual list for large collections
- [ ] Code splitting and lazy loading
- [ ] Minimize re-renders in React/Vue
- [ ] Use production builds (minified, tree-shaken)

## Profiling Tools
- Python: cProfile, py-spy, memory_profiler
- JavaScript: Chrome DevTools, React DevTools
- Database: EXPLAIN ANALYZE, slow query log
