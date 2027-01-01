# JVM Architecture, ClassLoaders, Heap, Stack & Metaspace

## Learning Objectives
1. Explain every subsystem of the **JVM architecture** — separating **shared** vs. **per-thread** memory areas.
2. Trace **ClassLoader parent delegation** (`Bootstrap → Platform → Application → Custom`) and diagnose `ClassNotFoundException` vs. `NoClassDefFoundError`.
3. Explain **TLAB object allocation**, **Heap vs. Stack vs. Metaspace**, and **JVM spec guarantees vs. HotSpot details**.

---

## JVM Architecture (HotSpot Overview)

![JVM Architecture — HotSpot Overview](../../assets/java/jvm-architecture.svg)

*Figure 1: Shared memory areas (`Heap`, `Metaspace`) cause `OutOfMemoryError` under retention/leak pressure; per-thread areas (`JVM Stack`, `Native Stack`) trigger `StackOverflowError` on unbounded recursion.*

| Runtime Area | Scope | Stores | Typical Failure |
|---|---|---|---|
| **Heap** | Shared | All object instances, arrays, String Pool, TLABs | `OutOfMemoryError: Java heap space` / `GC overhead limit exceeded` |
| **Metaspace** *(replaced PermGen in JDK 8)* | Shared (native OS memory) | Class metadata, method bytecode, runtime constant pool | `OutOfMemoryError: Metaspace` (dynamic class generation / classloader leak!) |
| **JVM Stack** | Per-thread | Stack frames: local variables, operand stack, return address | `StackOverflowError` |
| **PC Register** | Per-thread | Current bytecode instruction address (undefined for native methods) | — |
| **Native Method Stack** | Per-thread | C/C++/JNI call frames | `StackOverflowError` / `OOM` |

> **Container Memory Reality (Huge Production Trap!):** JVM total RSS memory = **Heap (`-Xmx`) + Metaspace + Thread Stacks (`threads × -Xss`, default ~1 MB each) + Code Cache + Direct ByteBuffers (Netty/NIO) + GC overhead**. Never set `-Xmx` equal to the Docker container RAM limit — the Linux OOM-killer will kill your pod silently (exit code `137`)!

---

## ClassLoader Hierarchy & Parent Delegation

![JVM ClassLoader Parent Delegation Hierarchy](../../assets/java/classloader-hierarchy.svg)

*Figure 2: Delegation flows UP before attempting to load locally, protecting core JDK classes from spoofing and duplicate definitions.*

### Three Phases of Class Loading
1. **Loading:** Read `.class` bytes into memory and create `java.lang.Class<?>` object.
2. **Linking:**
   - *Verify:* Ensures bytecode cannot forge types or corrupt stack frames.
   - *Prepare:* Allocates `static` fields with **default zero/null values**.
   - *Resolve:* Replaces symbolic references in the constant pool with direct pointers (often lazy).
3. **Initialization:** Runs `static` field assignments and `static { ... }` blocks **once** in source order (thread-safe via JVM init lock!).

### `ClassNotFoundException` vs. `NoClassDefFoundError`

| Error | Type | When It Happens |
|---|---|---|
| `ClassNotFoundException` | Checked `Exception` | Dynamic lookup (`Class.forName(...)`, `loadClass(...)`) cannot find the class on the classpath |
| `NoClassDefFoundError` | `Error` | Class existed at **compile time** (or failed earlier during `static` init!), but is missing/failed at **runtime** |

---

## Fast Object Allocation: TLAB & Escape Analysis
- **TLAB (Thread-Local Allocation Buffer):** HotSpot gives each thread a small private slice of Eden so `new Employee()` is usually a **lock-free pointer bump** (almost as fast as stack allocation!).
- **Escape Analysis (JIT C2):** If an object never escapes a method, HotSpot can **scalar-replace** its fields straight into CPU registers or the stack — eliminating heap allocation entirely!

**Spec vs. Implementation:**
- *JVM Spec guarantees:* Class uniqueness = `(binaryName, definingClassLoader)`, initialization happens-before visibility, runtime data area semantics.
- *HotSpot details:* Exact TLAB sizing, compressed OOPs (`-XX:+UseCompressedOops` for heaps < ~32 GB), Metaspace chunking, and escape analysis.

## Self-Assessment
1. Why can a 1 GB `-Xmx` Java app inside a 1.1 GB Kubernetes container still get OOM-killed (`exit 137`)?
2. What causes `OutOfMemoryError: Metaspace` in Spring Boot / Hibernate apps that run dynamic proxies?
