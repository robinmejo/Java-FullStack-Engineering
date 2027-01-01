# SOLID Principles in Java & Spring Engineering

## Learning Objectives
Apply all five **SOLID** principles pragmatically — improving testability and extensibility **without** creating bloated over-abstracted "interface-per-class" noise.

---

## Summary Table

| Letter | Principle | Core Rule | Smell When Violated |
|---|---|---|---|
| **S** | Single Responsibility (SRP) | One cohesive reason to change | 1,000-line `GodService` doing validation, tax math, DB writes, PDF, and email |
| **O** | Open / Closed (OCP) | Open for extension, closed for modification | Giant `if/else` or `switch` edited every time a new payment/discount type arrives |
| **L** | Liskov Substitution (LSP) | Subtypes must honor every behavioral promise of the parent | `ReadOnlyAccount extends Account` throwing `UnsupportedOperationException` on `withdraw()` |
| **I** | Interface Segregation (ISP) | Small role-focused interfaces over fat ones | `Worker` forcing `Robot` to implement `eat()` and `takeLeave()` |
| **D** | Dependency Inversion (DIP) | High-level policies depend on abstractions, not concrete infra | `OrderService` doing `new StripeHttpClient()` or `new MySqlOrderDao()` internally |

---

## Before & After Refactors (Practical Java 21)

### OCP + DIP Together: Notification Dispatch
```java
// BAD: every new channel forces editing NotificationService + re-testing everything
class BadNotificationService {
    void send(String channel, String to, String msg) {
        if ("EMAIL".equals(channel)) { /* SMTP code */ }
        else if ("SMS".equals(channel)) { /* Twilio code */ }
        else throw new IllegalArgumentException("Unknown: " + channel);
    }
}

// GOOD: Spring injects List<NotificationSender> automatically!
public interface NotificationSender {
    String channel();
    void send(String recipient, String message);
}

public final class NotificationService {
    private final java.util.Map<String, NotificationSender> senders;

    public NotificationService(java.util.List<NotificationSender> senderList) {
        this.senders = senderList.stream()
                .collect(java.util.stream.Collectors.toUnmodifiableMap(
                        NotificationSender::channel, s -> s));
    }

    public void notify(String channel, String recipient, String message) {
        NotificationSender sender = senders.get(channel);
        if (sender == null) {
            throw new IllegalArgumentException("Unsupported channel: " + channel);
        }
        sender.send(recipient, message);
    }
}
```
- **Bonus:** Zero reflection, trivially unit-testable with fake `NotificationSender`s, and adding `WhatsAppSender` leaves `NotificationService` **untouched**.

### Classic LSP Violation: Rectangle / Square (and ReadOnly Collections!)
If a test expects `rect.setWidth(5); rect.setHeight(4); assert area == 20;`, substituting a `Square` (where setting height also overwrites width to 4) breaks the contract! Fix by modeling immutable `Shape` (`area()`) instead of forcing mutable inheritance.

---

## Production Balance (When *Not* to Over-Apply SOLID)
- **Common mistake:** Creating `EmployeeService` + `EmployeeServiceImpl` for every single CRUD class that will only ever have one implementation, adding indirection without real flexibility. Add an interface when you have **multiple implementations, an external I/O boundary (port/adapter), or a real polymorphism need**.
- **Remember:** SOLID serves *changeability and clarity*, not dogma. Combine with KISS and YAGNI.

## Self-Assessment
1. Spot an SRP violation in the last Spring service you wrote at work — how would you split it into 2–3 cohesive collaborators?
2. Why does Java's `Collections.unmodifiableList(...)` technically exhibit a pragmatic LSP trade-off on `.add()`?
