# Structural Patterns (7/7)

| Pattern | Problem Solved | Java / Spring Real-World Use | Key Distinction |
|---|---|---|---|
| **Adapter** | Bridge incompatible interfaces | `Arrays.asList()`, Spring `HandlerAdapter`, wrapping Stripe/Razorpay SDK behind `PaymentPort` | Converts interface A → B |
| **Decorator** | Dynamically layer responsibilities without subclass explosion | `BufferedInputStream(new FileInputStream(...))`, `Collections.synchronizedList` | Same interface, adds behavior |
| **Facade** | Provide one simple API hiding complex subsystems | `JdbcTemplate`, `RestClient`, `CheckoutFacade` coordinating stock+pay+order | Simplifies multi-class subsystem |
| **Proxy** | Control access, lazy-load, or add AOP cross-cutting logic | **Spring AOP / `@Transactional` / `@PreAuthorize` proxies**, Hibernate lazy proxies | Same interface, gates/intercepts |
| **Composite** | Treat individual items and trees uniformly | File systems, org charts, Swing/DOM trees, menu categories | Part-whole recursion |
| **Bridge** | Split abstraction from implementation so both vary independently | JDBC API ↔ vendor drivers, `Notification(Channel)` | Prevents `M × N` subclasses |
| **Flyweight** | Share immutable intrinsic state to cut memory | **`Integer.valueOf(-128..127)` cache**, **String Pool**, font glyphs | Externalizes mutable state |

```java
// Adapter example: isolate third-party payment SDK behind our clean domain port!
public interface PaymentPort {
    String charge(String orderId, long amountCents);
}

final class LegacySdkAdapter implements PaymentPort {
    private final ExternalSdk sdk;
    LegacySdkAdapter(ExternalSdk sdk) { this.sdk = sdk; }

    @Override
    public String charge(String orderId, long amountCents) {
        return sdk.executeTransaction(amountCents / 100.0, "ORD-" + orderId);
    }
}
```
