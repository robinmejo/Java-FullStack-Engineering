# Modern Java (Java 9 → Java 21 LTS)

## Learning Objectives
1. Write clean, expressive modern Java using **`record`**, **`sealed` classes**, **pattern matching**, **switch expressions**, **text blocks**, and **`var`**.
2. Track **version compatibility** (when features became standard/GA vs. preview) so your code builds safely on Java 17 or Java 21 LTS.

---

## Feature & Version Matrix (GA / Standard Releases)

| Feature | Standard (GA) Version | Replaces / Solves |
|---|---|---|
| `List.of` / `Set.of` / `Map.of`, private interface methods, JShell, JPMS | **Java 9** | Boilerplate immutable factories & module boundaries |
| Local variable `var` (type inferred at compile time, still statically typed!) | **Java 10** | Verbose redundant local types |
| `HttpClient`, `String.isBlank/strip/repeat`, `Files.readString`, single-file launch | **Java 11 LTS** | Legacy `HttpURLConnection` & Apache Commons helpers |
| Switch expressions (`->`, `yield`, exhaustive) | **Java 14** | Fall-through `break;` bugs |
| Text blocks (`"""..."""`) | **Java 15** | Escaped JSON/SQL string concatenation hell |
| `record` (immutable data carrier), pattern matching for `instanceof`, `Stream.toList()` | **Java 16** | Verbose DTO boilerplate & redundant casts |
| **Sealed classes/interfaces** (`sealed ... permits`) | **Java 17 LTS** | Unbounded inheritance hierarchies |
| `HashMap.newHashMap(int)` / `HashSet.newHashSet(int)` | **Java 19** | Manual `cap / 0.75 + 1` pre-sizing math |
| **Pattern matching for `switch`**, **Record patterns**, **Virtual Threads**, **Sequenced Collections** | **Java 21 LTS** | Verbose `if/else instanceof` chains & platform-thread I/O limits |

*(Note: Unnamed patterns `_`, flexible constructor bodies, and stream gatherers evolved post-JDK 21 in JDK 22–25 — check your target runtime JDK before using them.)*

---

## Practical Enterprise Example: Algebraic Data Types (Sealed + Record + Exhaustive Switch)

Modeling a payment outcome with **compile-time exhaustiveness** — if someone adds a new result type later, the compiler flags every `switch` that forgets to handle it!

```java
import java.math.BigDecimal;
import java.time.Instant;

public sealed interface PaymentOutcome permits PaymentApproved, PaymentDeclined, PaymentPending {}

public record PaymentApproved(String txnId, BigDecimal amount, Instant settledAt) implements PaymentOutcome {
    public PaymentApproved {
        if (amount == null || amount.signum() <= 0) {
            throw new IllegalArgumentException("Approved amount must be positive");
        }
    }
}

public record PaymentDeclined(String reasonCode, String message) implements PaymentOutcome {}
public record PaymentPending(String txnId, int retryAfterSeconds) implements PaymentOutcome {}

public final class PaymentResponseMapper {
    public static String toUserMessage(PaymentOutcome outcome) {
        // Exhaustive switch with record deconstruction — NO default needed!
        return switch (outcome) {
            case PaymentApproved(var txnId, var amt, var ignoredSettledAt) ->
                "Payment " + txnId + " succeeded for " + amt;
            case PaymentDeclined(var code, var msg) ->
                "Declined (" + code + "): " + msg;
            case PaymentPending(var txnId, var retrySec) ->
                "Pending (" + txnId + "). Check again in " + retrySec + "s.";
        };
    }
}
```
> **Exact JDK 21 catch!** Unnamed pattern `_` was a **preview** feature in JDK 21 (finalized in **JDK 22**, JEP 456). In strict JDK 21 without `--enable-preview`, replace `_` with `var ignored` (or `Instant settledAt`)! Always verify preview vs. GA against your `pom.xml` `<java.version>`.

---

## Text Blocks for Clean SQL / JSON
```java
String sql = """
        SELECT e.employee_id, e.full_name, d.dept_name
        FROM employees e
        JOIN departments d ON d.department_id = e.department_id
        WHERE e.status = 'ACTIVE'
        ORDER BY e.employee_id
        LIMIT :limit
        """;
```

---

## `record` Limitations (Know Before Using With JPA!)
- Records are **`final`**, shallowly immutable, and extend `java.lang.Record` — **never use `record` as a JPA `@Entity`** (Hibernate needs non-final proxyable classes + mutable fields/no-arg constructors).
- Records are **ideal** for: REST request/response DTOs, value objects (`Money`, `EmployeeKey`), Spring Data interface/class projections, Kafka event payloads, and configuration `@ConfigurationProperties`.
- Remember: if a `record` holds a mutable `List`, make a defensive copy in the **compact constructor**: `roles = List.copyOf(roles);`.

## Self-Assessment
1. Why is `var` in Java **not** the same as `any` or dynamic typing in JavaScript?
2. What advantage do `sealed` interfaces + exhaustive `switch` have over adding an abstract `default` branch?
