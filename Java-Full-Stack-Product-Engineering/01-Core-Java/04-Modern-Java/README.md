# Modern Java

## Learning Objectives

- Use lambdas and functional interfaces correctly.
- Use Streams for transformations and aggregations.
- Use Optional as a return value, not a field or parameter.
- Understand records, sealed types, pattern matching, and virtual threads.

## Lambda Expressions

A lambda implements a functional interface: an interface with one abstract method.

```java
List<String> names = List.of("Ada", "Grace", "Linus");
names.stream()
     .filter(name -> name.startsWith("G"))
     .forEach(System.out::println);
```

## Streams

A stream pipeline describes transformation. Intermediate operations are lazy. Terminal operations consume or finalize the pipeline.

```java
Map<String, Long> countByTeam =
    employees.stream()
             .collect(Collectors.groupingBy(
                 Employee::team,
                 Collectors.counting()));
```

Avoid mutations of external state in stream operations. Prefer collectors for aggregation.

## Optional

```java
Optional<User> findById(String id);
```

Do not call `get()` without checking. `orElse` is eagerly evaluated; `orElseGet` is lazily evaluated.

```java
return findById(id).orElseThrow(
    () -> new UserNotFoundException(id));
```

## Records

Records provide immutable data carriers with generated constructor, accessors, equals, hashCode, and toString.

```java
public record PaymentRequest(String accountId, long amountMinor) {
    public PaymentRequest {
        Objects.requireNonNull(accountId);
        if (amountMinor <= 0) {
            throw new IllegalArgumentException("amount must be positive");
        }
    }
}
```

## Date and Time API

Prefer `Instant` for machine timestamps, `LocalDate` for date-only values, `LocalDateTime` only when a timezone is genuinely absent, and `ZonedDateTime` for zoned wall-clock operations.

## Virtual Threads

Virtual threads are suitable for many blocking I/O tasks. They do not remove lock contention or database bottlenecks. Pinning and platform-thread pools remain implementation and framework considerations in older or incompatible libraries.

Use virtual threads only in a JDK/runtime where project dependencies and container behavior have been tested.

## Java Version Decisions

Modern features must match the project's supported JDK. For Spring Boot, confirm the Spring Boot and JDK compatibility matrix before selecting records, pattern matching, or virtual threads.

## Common Mistakes

- Terminal operations more than once on one stream.
- Mutable state inside parallel streams.
- Optional as an entity field or method parameter.
- Parallel streams for small workloads or blocking I/O.
- Using `Instant.toString` when a local business time is needed.

## Exercises

1. Aggregate orders by status.
2. Convert a null-returning API to Optional.
3. Create a record with constructor validation.
4. Refactor imperative collection code to a readable stream pipeline.
