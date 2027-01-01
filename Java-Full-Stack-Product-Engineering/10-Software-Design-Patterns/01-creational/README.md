# Creational Patterns (5/5)

| Pattern | Problem Solved | Java / Spring Real-World Use | Trade-Off / Pitfall |
|---|---|---|---|
| **Singleton** | Ensure one instance & global access point | Spring `singleton` bean (per context!); `enum` singleton | Global mutable state hurts testing; **DCL needs `volatile`!** |
| **Factory Method** | Delegate object instantiation to subclasses/creators | `List.of()`, `Calendar.getInstance()`, `LoggerFactory.getLogger()` | Slight subclass proliferation if overused |
| **Abstract Factory** | Create families of related compatible objects | Spring `BeanFactory`, JDBC driver factories (`DataSource`), UI themes | Adding new product type edits the factory interface |
| **Builder** | Construct complex objects with optional params cleanly | `StringBuilder`, `UriComponentsBuilder`, `HttpRequest.newBuilder()`, Lombok `@Builder` | Extra boilerplate (use Java `record` when few mandatory fields!) |
| **Prototype** | Clone existing configured object cheaper than rebuilding | `Object.clone()` (avoid!), copy constructors, Spring `prototype` scope | Deep vs. shallow copy bugs |

## Thread-Safe Singleton & Clean Builder (Java 21)
```java
// Preferred Singleton in pure Java (serialization + reflection safe!):
public enum AppClock {
    INSTANCE;
    public long nowEpochMs() { return System.currentTimeMillis(); }
}

// Double-Checked Locking (only if lazy init with args required):
public final class ConfigHolder {
    private static volatile ConfigHolder instance; // MUST be volatile!
    private ConfigHolder() {}
    public static ConfigHolder getInstance() {
        ConfigHolder local = instance;
        if (local == null) {
            synchronized (ConfigHolder.class) {
                local = instance;
                if (local == null) instance = local = new ConfigHolder();
            }
        }
        return local;
    }
}
```
