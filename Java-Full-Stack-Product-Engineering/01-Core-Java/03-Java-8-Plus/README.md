# Java 8 and Later

This section covers functional programming features introduced in Java 8 and language/runtime improvements added in later releases. Use only APIs supported by the application's target JDK.

## Functional Interfaces and Lambdas

```java
Predicate<String> nonBlank = value -> !value.isBlank();
Function<String, Integer> length = String::length;
```

A lambda is an implementation of a functional interface's single abstract method. Keep lambdas short enough to read; move complex business logic into named methods.

## Stream Pipeline

```java
List<String> activeNames = employees.stream()
    .filter(Employee::isActive)
    .map(Employee::name)
    .sorted()
    .toList();
```

Intermediate operations are lazy; the terminal operation executes the pipeline. Streams should not be reused after a terminal operation. Avoid side effects in `map` and `filter`.

## Optional

Use `Optional<T>` to represent a possibly absent return value. Avoid `Optional` fields and parameters in ordinary Java APIs.

```java
Employee employee = repository.findById(id)
    .orElseThrow(() -> new EmployeeNotFoundException(id));
```

## Date and Time

Use `LocalDate` for calendar dates, `Instant` for timestamps, and `ZonedDateTime` for zone-aware user schedules. Do not silently treat a local date-time as UTC.

## Later Java Features

Records model transparent data carriers; sealed types constrain permitted subtypes; switch expressions return values; pattern matching can reduce type-test boilerplate. Virtual threads support high-concurrency blocking workflows but do not increase database capacity.

## Exercises

1. Group employees by department with a collector.
2. Replace nested null checks with a clear Optional flow.
3. Convert a local business time to an `Instant` using an explicit zone.
4. Identify which JDK features are available in your deployment target.
