# JVM and Memory Management

## Learning Objectives

- Explain class loading, bytecode, runtime areas, GC, JIT, and allocation.
- Diagnose memory leaks and GC pressure.
- Understand heap, stack, and metaspace differences.
- Use profiling and JVM options responsibly.

## JVM Architecture

![JVM architecture](../../assets/java/jvm-architecture.svg)

*Figure: JVM execution and runtime memory components.*

The JVM loads `.class` files, verifies bytecode, executes it using an interpreter or JIT compiler, manages runtime memory, and coordinates threads and garbage collection.

The JIT can compile frequently executed bytecode into native code. A warmed-up JVM can have substantially different performance from a freshly started process.

## Runtime Areas

| Area | Typical content |
|---|---|
| Heap | Objects and arrays |
| Thread stack | Frames, operands, primitive values, object references |
| Metaspace | Class metadata, subject to class-loader lifetime |
| Program counter and native stacks | JVM and native execution context |

## Class Loading

Typical bootstrap loading is followed by platform and application class loaders. Application class loaders should release on deployment; a retained class loader can retain application classes and static state.

## Garbage Collection

GC identifies unreachable objects and reclaimable memory. Reachability begins from GC roots, including thread stacks, static references, and JNI references.

An object can be unreachable and still not yet collected. Therefore, application code must not infer memory use from heap occupancy without GC and allocation evidence.

Common GC categories:

- young-generation collection;
- old-generation collection;
- region-based collection;
- generational and concurrent implementations.

Specific algorithms and flags vary by JDK distribution and version.

## Memory Leak Example

```java
private static final Map<String, Response> cache = new HashMap<>();

void cache(String key, Response response) {
    cache.put(key, response); // never evicted
}
```

This is a logical leak: unbounded lifetime data. Fix it with bounded size, TTL, weak/ephemeral design where appropriate, or an eviction cache.

## Stack and Heap

```java
void process(long id) {
    StringBuilder name = new StringBuilder();
}
```

The `id` primitive and frame are stack-associated. The `StringBuilder` object and mutable contents are heap-associated; the local reference is in the frame.

## Profiling Workflow

1. Confirm the symptom: latency, GC pause, OOM, container kill.
2. Capture heap usage, allocation, GC, and CPU metrics.
3. Collect a heap histogram or heap dump when permitted.
4. Use a thread or CPU profile for hot execution.
5. Identify a dominant allocation or retention path.
6. Fix and compare steady-state behavior.

Do not upload heap dumps or profiling artifacts containing secrets to untrusted systems.

## JVM Tuning

Tuning begins with evidence. Container memory limits, heap size, GC logging, and application concurrency interact. Changing flags without workload baselines can hide or transfer pressure.

## Common Mistakes

- Increasing heap for an unbounded cache.
- Using `System.gc()` for application cleanup.
- Reading GC logs only for pause time.
- Assuming stack overflow is heap exhaustion.
- Ignoring off-heap and native memory.
- Relying on finalizers.

## Hands-On Exercises

1. Create and analyze a bounded cache.
2. Explain why static maps can retain users.
3. Capture a heap histogram for a leak test.
4. Compare throughput and pause characteristics of a workload.

## Revision Summary

- JVM executes bytecode and JIT-compiles hot code.
- Heap holds objects; stacks hold frames; metaspace holds class metadata.
- GC reclaims unreachable objects.
- Logical leaks are reachable but no longer needed.
- Tune from workload evidence and container limits.
