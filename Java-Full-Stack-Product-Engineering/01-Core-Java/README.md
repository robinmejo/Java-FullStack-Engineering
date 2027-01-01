# Domain 01 — Core Java (Java 21 LTS)

> **Baseline:** Java 21 LTS (Eclipse Adoptium `jdk-21.0.12`). Every guide explicitly distinguishes **Java Language Specification (JLS) / JVM Specification guarantees** from **HotSpot implementation details** so your mental model survives version upgrades and tough SDE-2 interviews.

---

## Navigation

### A. Java Fundamentals (`01-fundamentals/`)
- [01 — JDK, JRE, JVM & Execution Pipeline](01-fundamentals/01-jdk-jre-jvm-and-execution.md)
- [02 — Data Types, Casting, Operators, Control Flow, Arrays, Wrappers & Modifiers](01-fundamentals/02-types-variables-operators-control-flow.md)
- [03 — Strings, Immutability, String Pool, StringBuilder & StringBuffer](01-fundamentals/03-strings-pool-and-builders.md)

### B. Object-Oriented Programming (`02-oop/`)
- [01 — Classes, Constructors, OOP Pillars, Interfaces vs. Abstract Classes & Composition](02-oop/01-classes-objects-constructors-pillars.md)
- [02 — Object Lifecycle, `equals()`, `hashCode()`, `Comparable` & `Comparator`](02-oop/02-equals-hashcode-and-object-contracts.md)
- [03 — SOLID Principles in Real Java & Spring Design](02-oop/03-solid-principles-in-java.md)

### C. Collections Framework (`03-collections/`)
- [01 — Collection Hierarchy: Lists, Sets, Queues, Deques & Complexity](03-collections/01-hierarchy-lists-sets-queues.md)
- [02 — Maps, `HashMap` / `HashSet` Internals, Fail-Fast & Thread-Safe Collections](03-collections/02-maps-and-hashmap-internals.md)

### D. Modern Java (`04-modern-java/`)
- [01 — Java 8: Lambdas, Functional Interfaces, Streams, `Optional` & `java.time`](04-modern-java/01-java8-lambdas-streams-optional-datetime.md)
- [02 — Java 9–21: Records, Sealed Classes, Pattern Matching, Switch & Virtual Threads](04-modern-java/02-java9-to-21-features.md)

### E. Exception Handling (`05-exceptions/`)
- [01 — Exception Hierarchy, Try-With-Resources, Custom Exceptions & Best Practices](05-exceptions/01-exception-hierarchy-and-best-practices.md)

### F. JVM & Memory Management (`06-jvm-and-memory/`)
- [01 — JVM Architecture, ClassLoaders, Heap, Stack & Metaspace](06-jvm-and-memory/01-jvm-architecture-classloaders-memory.md)
- [02 — Garbage Collection, JIT Compilation, Tuning, Profiling & Memory Troubleshooting](06-jvm-and-memory/02-gc-jit-tuning-and-troubleshooting.md)

### G. Multithreading & Concurrency (`07-concurrency/`)
- [01 — Threads, Synchronization, `volatile`, Locks, Atomics, Deadlocks & JMM](07-concurrency/01-threads-locks-atomics-and-jmm.md)
- [02 — Thread Pools, `ExecutorService`, `CompletableFuture`, `ForkJoinPool` & Virtual Threads](07-concurrency/02-executors-completablefuture-virtual-threads.md)

### H. Other Essential Java Topics (`08-other-java-topics/`)
- [01 — Generics, Reflection, Annotations, Enums & Inner Classes](08-other-java-topics/01-generics-reflection-annotations-enums-inner-classes.md)
- [02 — Serialization, File I/O (NIO.2), JDBC, Networking, Modules & Profiling](08-other-java-topics/02-serialization-io-jdbc-networking-modules-profiling.md)

---

## Visual Assets Generated for Core Java (`assets/java/`)
- [java-compilation-execution.svg](../assets/java/java-compilation-execution.svg)
- [jvm-architecture.svg](../assets/java/jvm-architecture.svg)
- [classloader-hierarchy.svg](../assets/java/classloader-hierarchy.svg)
- [heap-stack-string-pool.svg](../assets/java/heap-stack-string-pool.svg)
- [gc-g1-generational-flow.svg](../assets/java/gc-g1-generational-flow.svg)
- [collections-hierarchy.svg](../assets/java/collections-hierarchy.svg)
- [hashmap-internals.svg](../assets/java/hashmap-internals.svg)
- [thread-lifecycle.svg](../assets/java/thread-lifecycle.svg)
- [jmm-happens-before.svg](../assets/java/jmm-happens-before.svg)
- [virtual-threads-vs-platform.svg](../assets/java/virtual-threads-vs-platform.svg)

## Independent Coding Practice (Solutions Kept Separate!)
- [String Compression & Pool Behavior](../coding-practice/java-fundamentals/01-string-compression-and-pool.md)
- [Employee Payroll SOLID Refactor](../coding-practice/oop/01-employee-payroll-solid-refactor.md)
- [LRU Cache & Top-K Frequent](../coding-practice/collections/01-lru-cache-and-top-k-frequent.md)
- [Employee Analytics Stream Pipelines](../coding-practice/streams/01-employee-analytics-pipelines.md)
- [Bounded Blocking Queue & Deadlock Fix](../coding-practice/concurrency/01-bounded-blocking-queue-and-deadlock-fix.md)
