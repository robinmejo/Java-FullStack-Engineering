# Java 21 Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **String vs StringBuilder vs StringBuffer** | Immutable/pooled vs mutable fast (default in loops!) vs synchronized legacy. |
| **`HashMap` JDK 8–21** | `h^(h>>>16)`, `(n-1)&h`, load factor `0.75`, treeify at chain ≥ 8 & cap ≥ 64, untreeify at 6. |
| **`equals` & `hashCode`** | Equal objects MUST share hashCode; never use mutable keys or Lombok `@Data` on JPA entities. |
| **`volatile` vs `Atomic*` vs `ReentrantLock`** | Visibility+ordering vs lock-free CAS vs timed/interruptible/fair lock (no VT pinning!). |
| **JVM Memory** | Heap (objects, String Pool) + Metaspace (native class metadata) + Stacks (per-thread). Size `-XX:MaxRAMPercentage=70.0`! |
| **Virtual Threads (JDK 21)** | Scale blocking I/O (not CPU!). Never pool. Avoid `synchronized` around I/O. |

- **Deep Dive Reference:** [Open Full Domain Guide](../01-Core-Java/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
