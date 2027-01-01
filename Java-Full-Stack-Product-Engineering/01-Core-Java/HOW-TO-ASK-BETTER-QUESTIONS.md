# How to Ask Better Questions: Core Java

## Prompt Examples

- **Beginner to advanced:** "Explain Java [concept] from fundamentals to production use. Define prerequisites, show a small example, then an application example, internals, pitfalls, tests, and interview follow-ups."
- **Internal working:** "Walk through how `HashMap.put` and `get` work conceptually in the JDK version I name. Distinguish public contract from implementation details that may change."
- **Explain code:** "Explain this Java method line by line, including object state, invariants, exceptions, and a dry run with actual variable values."
- **Debug:** "Analyze this sanitized exception and stack trace. Identify what the trace proves, list hypotheses, and give the smallest diagnostic steps before proposing a fix."
- **Review/optimize:** "Review this Java code for correctness, overflow, null behavior, complexity, allocations, thread safety, and readability. Show a revised version only after explaining the tradeoffs."
- **Interview:** "Ask me one question at a time about Java collections/JVM/concurrency. Wait for my answer, then probe my reasoning rather than immediately giving the answer."

## Include

Always state the JDK target, input constraints, whether mutation is allowed, concurrency assumptions, and whether you want hints or a full worked solution.
