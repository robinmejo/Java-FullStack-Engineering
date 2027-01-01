# JVM Internals

See [JVM and Memory Management](../06-JVM-Memory/README.md) for a broader overview.

## Class Loading

Class loaders load, link, and initialize classes. Linking includes verification, preparation, and resolution. Class identity depends on both the binary class name and the defining class loader.

## Bytecode Execution

The JVM verifies bytecode and may interpret it before compiling frequently used paths with a just-in-time compiler. JIT optimizations depend on observed runtime behavior and can be deoptimized if assumptions change.

## Runtime Memory

- Heap: object allocations, shared by threads.
- Thread stack: method frames and local execution state.
- Metaspace: class metadata.
- Native memory: JVM and native library allocations.

An `OutOfMemoryError` is not always a Java heap problem; inspect the exact error and process/container metrics.

## Garbage Collection

Objects reachable from GC roots remain live. Collectors reclaim unreachable objects using different algorithms and latency/throughput tradeoffs. Record JDK version and collector before interpreting flags or logs.

## Diagnostic Workflow

1. Capture JVM version and container memory limit.
2. Read the exact OOM or GC symptom.
3. Compare heap, non-heap, native, allocation, and pause metrics.
4. Use a heap dump, histogram, thread dump, or profiler appropriate to the symptom.
5. Identify a retaining or allocation path before changing flags.

## Useful JDK Diagnostics

```powershell
jcmd -l
jcmd <pid> Thread.print
jcmd <pid> GC.heap_info
jcmd <pid> GC.class_histogram
```

`jcmd` availability and diagnostic commands depend on the JDK and process permissions. A heap histogram is a clue about object counts, not proof of a leak. Capture a baseline and compare after the workload; heap dumps may contain sensitive data and must be handled as sensitive artifacts.

## Exercises

1. Distinguish heap exhaustion from metaspace exhaustion.
2. Explain why a static collection can prevent reclamation.
3. Interpret a GC pause timeline with application latency.
4. Describe class-loader leaks in redeployed applications.
