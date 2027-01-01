# Java 8: Lambdas, Functional Interfaces, Streams, `Optional` & `java.time`

## Learning Objectives
1. Master **lambda expressions**, the 4 core **functional interfaces** (`Predicate`, `Function`, `Consumer`, `Supplier`), and **method references**.
2. Explain **Stream API** intermediate vs. terminal operations, **lazy evaluation**, collectors, and parallel-stream pitfalls.
3. Use **`Optional`** and **`java.time`** idiomatically without introducing anti-patterns.

---

## 1. Functional Interfaces & Method References

A **functional interface** has **exactly one abstract method** (annotated `@FunctionalInterface` so the compiler guards the contract).

| Interface | Signature | Purpose | Common Use |
|---|---|---|---|
| `Predicate<T>` | `T -> boolean` | Test / filter | `stream.filter(e -> e.salary() > 80_000)` |
| `Function<T, R>` | `T -> R` | Transform | `stream.map(Employee::name)` |
| `Consumer<T>` | `T -> void` | Side effect | `list.forEach(log::info)` |
| `Supplier<T>` | `() -> T` | Lazy produce | `opt.orElseGet(() -> loadDefault())` |
| `BiFunction<T,U,R>` | `(T,U) -> R` | Combine 2 inputs | `map.merge(k, 1, Integer::sum)` |
| `UnaryOperator<T>` | `T -> T` | Same-type transform | `list.replaceAll(String::trim)` |

**Variable capture rule:** Lambdas can only capture local variables that are **`final` or effectively final** (because locals live on the thread stack, which may disappear before the lambda executes — Java copies the *value*).

---

## 2. Stream API Internals (Lazy, Single-Use Pipelines)

- **Intermediate operations** (`filter`, `map`, `flatMap`, `distinct`, `sorted`, `limit`, `peek`) are **lazy** — they only build a pipeline stage description and execute **zero** elements until a **terminal operation** runs.
- **Terminal operations** (`toList`, `collect`, `reduce`, `count`, `findFirst`, `anyMatch`, `forEach`) trigger execution and **close** the stream (reusing it throws `IllegalStateException`).
- **Execution order is vertical (element-by-element)** for stateless ops (`filter` → `map`), not creating whole intermediate lists! Stateful ops (`sorted`, `distinct`) must buffer.

```java
import java.math.BigDecimal;
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

public record Employee(long id, String name, String dept, BigDecimal salary) {}

public class StreamAnalyticsDemo {
    public static void main(String[] args) {
        List<Employee> staff = List.of(
                new Employee(1, "Arun", "ENG", new BigDecimal("95000")),
                new Employee(2, "Priya", "ENG", new BigDecimal("120000")),
                new Employee(3, "Rahul", "HR", new BigDecimal("65000")),
                new Employee(4, "Meera", "ENG", new BigDecimal("110000"))
        );

        // Highest-paid employee name per department
        Map<String, String> topByDept = staff.stream()
                .collect(Collectors.groupingBy(
                        Employee::dept,
                        Collectors.collectingAndThen(
                                Collectors.maxBy(Comparator.comparing(Employee::salary)),
                                opt -> opt.map(Employee::name).orElse("N/A"))));

        // Note: Stream.toList() (Java 16+) returns an unmodifiable list!
        List<String> highEarners = staff.stream()
                .filter(e -> e.salary().compareTo(new BigDecimal("100000")) >= 0)
                .map(Employee::name)
                .sorted()
                .toList();

        System.out.println("Top by dept: " + topByDept);   // {ENG=Priya, HR=Rahul}
        System.out.println("High earners: " + highEarners); // [Meera, Priya]
    }
}
```

### Common Stream Mistakes
- **Mutating external state** inside `.map()` / `.forEach()` (breaks `parallelStream()` with race conditions).
- Using **`parallelStream()` for blocking I/O (HTTP/DB calls)** — it shares the **global `ForkJoinPool.commonPool()`**, starving the entire JVM!
- Forgetting `flatMap` when mapping `Order -> List<Item>` (produces `Stream<List<Item>>` instead of `Stream<Item>`).

---

## 3. `Optional<T>` Best Practices

| Do ✅ | Don't ❌ |
|---|---|
| Return `Optional<T>` from repo/lookup methods that may find nothing | Use `Optional` as **entity fields**, **DTO fields**, or **method parameters** |
| `opt.orElseGet(() -> computeExpensive())` (lazy!) | `opt.orElse(computeExpensive())` (eager — runs even when present!) |
| `opt.orElseThrow(() -> new NotFoundException(id))` | Calling `opt.get()` blindly without checking (throws `NoSuchElementException`) |
| `opt.map(...).flatMap(...)` | Checking `if (opt.isPresent()) { return opt.get(); } else { return x; }` |

---

## 4. `java.time` (Date & Time API) & Default/Static Interface Methods
- **Why `java.time` replaced `Date`/`Calendar`:** Old classes were mutable, non-thread-safe, 0-indexed months (bug factory!), and implicitly timezone-coupled.
- **Pick the right type:**
  - `Instant` — exact UTC timestamp (DB `TIMESTAMPTZ`, logs, audit events)
  - `LocalDate` — birth date, holiday (no time, no zone)
  - `LocalDateTime` — wall-clock *without* zone (rarely right for distributed events!)
  - `ZonedDateTime` — calendar event tied to IANA region (`Asia/Kolkata`, DST-aware)
  - `Duration` (seconds/nanos) vs. `Period` (years/months/days)
- **Default & static interface methods:** Allowed evolving `List`/`Collection` in Java 8 (e.g., `Collection.stream()`) without breaking millions of existing implementations. If two interfaces define conflicting default methods, the implementing class **must override** and explicitly disambiguate via `InterfaceName.super.method()`.

## Self-Assessment
1. What is the difference between `orElse(expensive())` and `orElseGet(() -> expensive())` when `Optional` is **non-empty**?
2. Why does `stream.filter(...).findFirst()` avoid processing all 1,000,000 elements?
