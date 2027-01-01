# LLD 10 — Logging Framework

1. **Requirements:** Levels (`DEBUG < INFO < WARN < ERROR`); threshold filtering; pluggable formatters (`PlainText`, `JsonFormatter`); pluggable appenders (`Console`, `RotatingFile`, `AsyncQueue`); zero blocking of business threads when I/O slows.
2. **Assumptions:** Thread-safe logger registry; lazy message supplier avoids string concatenation cost when level is disabled.
3. **Entities & Responsibilities:** `Logger`, `LogLevel`, `LogEvent` (immutable record), `LogFormatter`, `LogAppender`, `AsyncAppender` (bounded queue + background worker).
4. **Relationships:** `Logger` filters by level → builds `LogEvent` → fans out to `List<LogAppender>` → each formats via `LogFormatter`.
5. **Pattern Selection:** **Chain of Responsibility** (level filter/routing), **Strategy** (`LogFormatter`, `LogAppender`), **Observer** (fan-out to appenders).
6. **UML Class Diagram:**
   ![Logging Framework UML](../../assets/lld/10-logging-framework-uml.svg)
7. **Core Java Sketch:** Bounded `ArrayBlockingQueue` inside `AsyncAppender` drops/counts low-priority `DEBUG` logs under disk saturation instead of stalling HTTP threads or causing OOM!
8. **Execution Flow:** Check `level.ordinal() >= configured.ordinal()` *before* evaluating supplier/formatting → capture timestamp, thread, logger name, MDC traceId → enqueue/write.
9. **Testing:** Filtered `DEBUG` message never invokes supplier lambda; JSON formatter escapes quotes/newlines safely (prevents CRLF log-injection!).
10. **Concurrency:** Lock-free level read (`volatile LogLevel`), thread-safe appender writes, graceful flush on JVM shutdown hook.
11. **Trade-Offs:** Async logging boosts throughput at slight risk of losing last few buffered events during hard `SIGKILL` crash.
12. **Interview Discussion & Follow-Ups:** Log rotation by size/time, PII redaction filter, structured key-value fields (`SLF4J`/`Logback`/`Log4j2` Disruptor).
