# Logging, Monitoring, Debugging, Profiling & Performance

- **Golden order of performance work:** **Measure → Find widest bottleneck → Fix algorithm / SQL / N+1 / I/O → Re-measure!**
- **Logging levels:** `ERROR` (actionable failure needing attention), `WARN` (degraded/retried/suspicious), `INFO` (key business state transitions), `DEBUG` (verbose local diagnostics).
- **Profiling tools:** JFR + async-profiler flame graphs (Java CPU/allocations), Eclipse MAT (heap dumps), `EXPLAIN (ANALYZE, BUFFERS)` (PostgreSQL), Chrome DevTools Performance/Network (Angular).
