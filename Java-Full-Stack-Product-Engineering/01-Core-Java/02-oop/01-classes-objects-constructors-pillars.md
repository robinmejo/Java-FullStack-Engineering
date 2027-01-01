# Classes, Constructors, OOP Pillars, Interfaces vs. Abstract Classes & Composition

## Learning Objectives
1. Master **classes, objects, constructors, encapsulation, inheritance, polymorphism, and abstraction**.
2. Explain **dynamic method dispatch**, **overloading vs. overriding**, and **composition vs. aggregation vs. association**.
3. Choose cleanly between an **interface**, an **abstract class**, and **composition** in real Java/Spring codebases.

---

## 1. The Four OOP Pillars (Mapped to Real Engineering Problems)

| Pillar | Concept | Problem It Solves | Java Mechanism |
|---|---|---|---|
| **Encapsulation** | Bundle state + invariant-enforcing behavior; hide raw fields | Stops callers from putting objects into illegal states (e.g., negative salary/balance) | `private` fields, validated constructors/methods, defensive copies |
| **Inheritance** | `IS-A` reuse of contract/base behavior | Avoids duplicating genuine subtype hierarchies | `extends` (single class inheritance) |
| **Polymorphism** | One interface/supertype, many runtime behaviors | Removes brittle `if/else`/`switch` chains when adding new types | Method overriding + dynamic dispatch; overloading (compile-time) |
| **Abstraction** | Expose *what* an object does, hide *how* | Decouples callers from volatile implementation details (DB, HTTP, payment provider) | Interfaces & abstract classes |

---

## 2. Dynamic Method Dispatch vs. Overloading

- **Method Overloading (Compile-time polymorphism):** Same name, different parameter list; chosen by **compile-time reference type**.
- **Method Overriding (Runtime polymorphism / Dynamic dispatch):** Subclass replaces instance method; chosen by **actual runtime object type** via the JVM's vtable (`invokevirtual` / `invokeinterface`).
- **Trap:** `private`, `static`, and `final` methods (and **fields!**) are **never** overridden — they bind at compile time.

```java
class Base {
    String label = "BASE_FIELD";
    static String kind() { return "BASE_STATIC"; }
    String role() { return "BASE_INSTANCE"; }
}

class Child extends Base {
    String label = "CHILD_FIELD"; // hides, does NOT override
    static String kind() { return "CHILD_STATIC"; } // hides, does NOT override
    @Override
    String role() { return "CHILD_INSTANCE"; } // overrides!
}

// Base ref = new Child();
// ref.label  -> "BASE_FIELD"      (reference type!)
// ref.kind() -> "BASE_STATIC"     (reference type!)
// ref.role() -> "CHILD_INSTANCE"  (runtime object type!)
```

---

## 3. Interface vs. Abstract Class

| Criterion | Interface | Abstract Class |
|---|---|---|
| Multiple inheritance | A class can implement **many** | Single `extends` only |
| Instance state (fields) | ❌ Only `public static final` constants | ✅ Mutable/immutable instance fields |
| Constructors | ❌ None | ✅ Yes (initialized via `super(...)`) |
| Methods (Java 8–21) | `abstract`, `default`, `static`, `private` (Java 9+) | Any visibility, abstract or concrete |
| Best for | **Capabilities / contracts** (`PaymentGateway`, `Comparable`, `Closeable`) | **Shared template state & invariants** across tightly related types (`AbstractQueuedSynchronizer`) |

---

## 4. Association, Aggregation & Composition

| Relationship | Strength | Lifecycle Ownership | Real Example |
|---|---|---|---|
| **Association** | Weak ("uses / knows") | Independent | `Teacher` ↔ `Student` |
| **Aggregation** | Whole-part ("has-a", shared) | Child outlives parent | `Department` ◇→ `Employee` (employee moves if dept closes) |
| **Composition** | Strong whole-part ("owns-a") | Child dies with parent | `Order` ◆→ `OrderLineItem` |

> **Production rule: Favor composition over inheritance.** Deep inheritance hierarchies create fragile base-class bugs (changing a parent method breaks hidden subclass invariants). Inject small interfaces into `final` classes instead!

---

## Progressive Real-World Example (Level 2–4: Payment Dispatch via Composition)
```java
import java.math.BigDecimal;
import java.util.Objects;

public interface PaymentStrategy {
    PaymentResult charge(String orderId, BigDecimal amount);
    String methodCode();
}

public record PaymentResult(boolean success, String referenceId, String message) {}

public final class CardPaymentStrategy implements PaymentStrategy {
    @Override
    public PaymentResult charge(String orderId, BigDecimal amount) {
        if (amount.signum() <= 0) {
            throw new IllegalArgumentException("Amount must be positive");
        }
        return new PaymentResult(true, "CARD-" + orderId, "Charged via card processor");
    }
    @Override public String methodCode() { return "CARD"; }
}

public final class CheckoutService {
    private final PaymentStrategy strategy; // composition + DI

    public CheckoutService(PaymentStrategy strategy) {
        this.strategy = Objects.requireNonNull(strategy);
    }

    public PaymentResult checkout(String orderId, BigDecimal amount) {
        return strategy.charge(orderId, amount);
    }
}
```
- **Why this scales:** Adding `UpiPaymentStrategy` requires **zero edits** to `CheckoutService` (Open/Closed Principle + Strategy Pattern!).

---

## Common Mistakes & Object Lifecycle
- **Common mistake:** Calling an **overridable method inside a constructor!** The subclass's fields are *still default zero/`null`* when the superclass constructor executes, causing baffling `NullPointerException`s.
- **Common mistake:** Returning a mutable internal `List` from a getter (`return this.roles;`). Return `List.copyOf(this.roles)` or `Collections.unmodifiableList(...)`.
- **Object lifecycle:** Allocation (TLAB/Eden) → field zeroing → constructor execution → reachable (live) → unreachable → finalization (deprecated! never rely on `finalize()` — use `try-with-resources`/`AutoCloseable`) → GC reclaimed.

## Self-Assessment
1. Why can't a constructor be `abstract`, `static`, or `final`?
2. Why does Spring prefer injecting interfaces/beans via constructors (composition) over extending framework base classes?
