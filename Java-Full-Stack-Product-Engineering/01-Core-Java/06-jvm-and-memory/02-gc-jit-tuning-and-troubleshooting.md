# Garbage Collection, JIT Compilation, Tuning, Profiling & Memory Troubleshooting

## Learning Objectives
1. Explain **reachability from GC roots**, **weak generational hypothesis**, and trade-offs across **Serial, Parallel, G1GC (JDK 21 default), and ZGC**.
2. Explain **tiered JIT compilation (C1/C2)** and practical **container-safe JVM flags**.
3. Troubleshoot **memory leaks, high GC pauses, and CPU spikes** methodically using JDK tools (`jcmd`, `jstack`, `jmap`, JFR).

---

## 1. GC Fundamentals & Algorithms

- **GC Roots:** Local variables/refs on live thread stacks, `static` fields, JNI global refs, active monitor objects, system class loaders. Anything unreachable from GC roots is eligible for reclamation — **even circular reference cycles** (`A ↔ B`)!
- **Weak Generational Hypothesis:** Most objects die very young (request DTOs, loop strings, iterators). Separating Young from Old avoids scanning long-lived caches constantly.

![G1GC Region Layout and Cycle](../../assets/java/gc-g1-generational-flow.svg)

*Figure 1: G1GC splits the heap into uniform regions (Eden, Survivor, Old, Humongous, Free), evacuating live objects incrementally to hit pause-time targets.*

| Collector | Flag | Strengths | Trade-offs | Best Fit |
|---|---|---|---|---|
| **Serial GC** | `-XX:+UseSerialGC` | Tiny memory footprint | Single-threaded STW pauses | Tiny single-core containers / CLI |
| **Parallel GC** | `-XX:+UseParallelGC` | Peak raw throughput | Longer STW pauses | Offline batch jobs |
| **G1GC** *(JDK 21 default)* | `-XX:+UseG1GC` | Balanced latency + throughput, predictable pauses (`-XX:MaxGCPauseMillis=200`) | Slight CPU/memory overhead vs Parallel | **Default for Spring Boot microservices** |
| **ZGC** *(Generational ZGC in JDK 21 via `-XX:+ZGenerational`)* | `-XX:+UseZGC` | Sub-millisecond STW pauses even on huge heaps (tens–hundreds GB) | Higher CPU/memory headroom | Ultra-low-latency APIs, large caches |

> **Humongous region trap in G1GC:** Any single object/array **> 50% of a G1 region size** (e.g., > 2 MB with 4 MB regions) skips Eden and allocates directly in Old as **Humongous**, risking fragmentation and premature Mixed/Full GCs!

---

## 2. Common Java Memory Leaks (Yes, GC Languages Still Leak!)

GC frees *unreachable* objects — it **cannot** free objects you accidentally keep strongly referenced forever:
1. **Unbounded `static` or singleton `Map` / cache** with no eviction/TTL (use Caffeine with maxSize/expireAfterWrite!).
2. **`ThreadLocal` not cleaned up** (`threadLocal.remove()` in `finally`) inside Tomcat/thread-pool threads — keeps request/tenant data alive for the lifetime of the thread!
3. **Listeners / callbacks / caches registered and never deregistered.**
4. **Unclosed resources** (`Connection`, `Stream`, native `Deflater`/direct buffers).
5. **Broken `equals()`/`hashCode()` or mutated keys** stranded inside a `HashMap`/`HashSet`.

---

## 3. JIT Compiler (C1 / C2 Tiered Compilation)
- **Interpreter (Tier 0)** starts fast with zero compile overhead.
- **C1 Client Compiler (Tiers 1–3)** compiles quickly with light optimization + collects branch/type profiling.
- **C2 Server Compiler (Tier 4)** runs aggressive optimizations on genuinely hot paths: **method inlining**, **loop unrolling**, **escape analysis**, **lock coarsening/elision**, and **monomorphic devirtualization**.

---

## 4. Sane Production JVM Flags (JDK 21 in Containers)
```bash
java \
  -XX:+UseContainerSupport \
  -XX:MaxRAMPercentage=70.0 \
  -XX:+HeapDumpOnOutOfMemoryError \
  -XX:HeapDumpPath=/tmp/heapdump.hprof \
  -Xlog:gc*:file=/tmp/gc.log:time,uptime,level,tags:filecount=5,filesize=20m \
  -jar app.jar
```
*(Measure first before tuning dozens of obscure flags — bad manual GC tuning frequently performs worse than G1GC defaults!)*

---

## 5. Production Diagnostic Toolkit (Built Into JDK 21)

| Symptom | Command / Tool | What to Look For |
|---|---|---|
| High CPU / hung request | `jcmd <pid> Thread.print > td.txt` (take 2 snapshots 5s apart) | `RUNNABLE` hot loops, `BLOCKED` monitor contention, deadlocks (`Found 1 Java-level deadlock`) |
| Rising memory / OOM | `jcmd <pid> GC.heap_info` or `-XX:+HeapDumpOnOutOfMemoryError` → **Eclipse MAT** | Top **Retained Heap** dominator tree objects & GC root reference chain |
| Pause / latency spikes | **GC logs** + **JDK Flight Recorder (`jcmd <pid> JFR.start`)** | Humongous allocations, long STW pauses, lock events, allocation hot spots |

## Self-Assessment
1. Why do `ThreadLocal` values leak inside Spring Boot Tomcat thread pools even after the HTTP request finishes?
2. Why does the JVM not collect two objects `A` and `B` that reference each other *only if* a GC root can reach one of them? (And what happens if neither is reachable?)
