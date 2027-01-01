# Java Interview Guide

## String

**Short answer:** `String` is immutable and can compare content with `equals`.

**Detailed:** Immutability improves safety and enables sharing and caching of the value. Use `StringBuilder` for repeated mutations. `String.intern()` should not be used casually as a cache.

```java
String first = "Java";
String second = new String("Java");
boolean sameContent = first.equals(second); // true
boolean sameReference = first == second;    // false
```

`equals` checks content; `==` checks reference identity for objects.

**Follow-ups:** string pool, character encoding, hash code, and concatenation.

## HashMap

**Short answer:** HashMap maps keys to values using hashing and key equality.

**Detailed:** It derives a bucket, handles collisions, compares equal keys, and may replace a value. It is not synchronized and requires stable equal/hash contracts for keys.

```java
Map<String, Integer> counts = new HashMap<>();
for (String word : words) {
    counts.merge(word, 1, Integer::sum);
}
```

`merge` updates a frequency without a separate contains/get/put sequence. This map is still not thread-safe for concurrent mutation.

**Follow-up questions:**

- Why must equal keys have equal hash codes?
- What happens with a mutable key?
- How does ConcurrentHashMap differ?
- How does iteration behave during mutation?

## Interface vs Abstract Class

An interface expresses a capability or API contract and a class may implement multiple interfaces. An abstract class provides a reusable implementation base and an inheritance relationship. Modern Java interfaces can contain default and static methods, but default methods can complicate implementation inheritance.

## `synchronized` vs `Lock`

`synchronized` is simple and scope-based. `Lock` supports timed and interruptible acquisition and more complex implementations. Neither automatically makes a whole business workflow atomic.

```java
private final AtomicInteger requests = new AtomicInteger();
int recordRequest() {
    return requests.incrementAndGet();
}
```

An atomic counter protects this single update; it does not make a check-then-act sequence across multiple fields atomic.

## CompletableFuture vs Thread

Threads execute work; `CompletableFuture` represents and composes an asynchronous result. Futures do not create useful parallelism for CPU-bound work if the pool is not larger or are unsuitable for blocking dependencies.

## GC Follow-Up

Explain GC roots, reachability, generational assumptions, stop-the-world or concurrent phases, and container limits. Diagnose rather than recommending a collector immediately.
