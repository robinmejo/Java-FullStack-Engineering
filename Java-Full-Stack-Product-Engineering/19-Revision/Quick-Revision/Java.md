# Java Quick Revision

## Fundamentals

- JDK contains compiler/tools, JRE-related runtime components, and JVM executes bytecode.
- Primitive assignment copies values; reference assignment copies references.
- `equals` compares content; `==` compares primitive values or reference identity.
- `String` is immutable.
- Arrays have fixed length.

## Collections

- List: ordered collection with index access.
- Set: unique elements under equals/hash contract.
- Queue/Deque: FIFO and double-ended/stack operations.
- Map: separate key-value API.
- HashMap: hash bucket and key equality.

```java
Map<String, Integer> counts = new HashMap<>();
for (String value : values) {
    counts.merge(value, 1, Integer::sum);
}
```

## Exceptions and Resources

```java
try (BufferedReader reader = Files.newBufferedReader(path)) {
    return reader.readLine();
}
```

Try-with-resources closes the reader even when reading fails.

## OOP

- Composition is usually more flexible than inheritance.
- SOLID describes responsibility and abstraction boundaries.
- Encapsulation protects invariants.

## JVM

- Heap stores objects.
- Stack stores frames and references.
- Metaspace stores class metadata.
- GC reclaims unreachable objects.
- JIT optimizes hot bytecode.

## Concurrency

- Synchronization provides exclusion and visibility.
- Atomics provide atomic operations on a value.
- Locks provide acquisition flexibility.
- Thread pools require bounded queues and lifecycle shutdown.
- CompletableFuture represents and composes async results.

```java
CompletableFuture<User> user = users.findAsync(id);
CompletableFuture<List<Order>> orders = ordersApi.findAsync(id);
return user.thenCombine(orders, UserSummary::new);
```

Handle exceptional completion and ensure the chosen executor is appropriate for blocking versus CPU-bound work.
