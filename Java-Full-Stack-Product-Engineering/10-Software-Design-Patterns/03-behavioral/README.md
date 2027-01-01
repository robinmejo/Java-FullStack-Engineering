# Behavioral Patterns (9/9)

| Pattern | Problem Solved | Java / Spring Real-World Use |
|---|---|---|
| **Strategy** | Swap algorithms cleanly at runtime without `if/else` chains | `Comparator`, `PricingStrategy`, `PasswordEncoder`, Spring `List<Handler>` |
| **Observer** | Notify multiple subscribers when state changes (pub-sub) | **Spring `ApplicationEventPublisher` / `@EventListener`**, **RxJS `Observable`**, Angular Signals |
| **Command** | Encapsulate request as an object (queue, undo/redo, audit) | `Runnable`/`Callable`, job queues, undo stack |
| **Template Method** | Fix skeleton algorithm; subclasses customize specific steps | **`JdbcTemplate`**, `RestTemplate`, `AbstractList`, `OncePerRequestFilter` |
| **State** | Replace giant status `switch` blocks with state objects | `OrderState`, `PaymentState`, Circuit Breaker (`CLOSED`/`OPEN`/`HALF_OPEN`) |
| **Chain of Responsibility** | Pass request through ordered handlers that process/short-circuit | **`SecurityFilterChain`**, Servlet `FilterChain`, logging pipeline |
| **Iterator** | Traverse aggregate sequentially without exposing internals | `java.util.Iterator`, `ListIterator`, `Stream` |
| **Mediator** | Centralize many-to-many object interaction | Spring `DispatcherServlet`, air-traffic controller / chat room hub |
| **Visitor** | Add new operations over stable element hierarchies | AST compilers, file-tree scanners (`Files.walkFileTree` `FileVisitor`) |

```java
public interface DiscountStrategy {
    String tier();
    long applyDiscount(long cents);
}

final class RegularDiscount implements DiscountStrategy {
    public String tier() { return "REGULAR"; }
    public long applyDiscount(long cents) { return cents; }
}

final class VipDiscount implements DiscountStrategy {
    public String tier() { return "VIP"; }
    public long applyDiscount(long cents) { return Math.round(cents * 0.85); }
}
```
> **Interview insight:** **Strategy** swaps *how* a task runs; **State** changes behavior as lifecycle transitions; **Template Method** fixes the skeleton via inheritance (prefer Strategy composition!).
