# Exception Handling: Hierarchy, Try-With-Resources & Best Practices

## Learning Objectives
1. Navigate the complete **`Throwable` → `Error` / `Exception` → `RuntimeException`** hierarchy.
2. Trace **`try`/`catch`/`finally`**, **try-with-resources** (including suppressed exceptions!), **propagation**, and **Spring rollback implications**.
3. Design clean, informative **custom exception hierarchies** without log-and-rethrow spam or swallowed errors.

---

## 1. Exception Hierarchy

| Branch | Checked by Compiler? | Meaning | Examples | How to Handle |
|---|---|---|---|---|
| `Error` | No | Serious JVM/environment failures | `OutOfMemoryError`, `StackOverflowError`, `NoClassDefFoundError` | Almost never catch; fix root cause / let process restart |
| `Exception` (non-`RuntimeException`) | **Yes (Checked)** | Recoverable external condition | `IOException`, `SQLException`, `TimeoutException` | Handle meaningfully or wrap with domain context |
| `RuntimeException` | No (**Unchecked**) | Programming bugs or domain violations | `NullPointerException`, `IllegalArgumentException`, `IllegalStateException` | Validate inputs, fail fast, handle centrally (`@RestControllerAdvice`) |

**Critical Spring note:** By default, Spring `@Transactional` rolls back **only on `RuntimeException` and `Error` — NOT checked exceptions!** (You must specify `rollbackFor = Exception.class` if throwing checked exceptions.)

---

## 2. `try-with-resources` & Suppressed Exceptions (Always Prefer Over Manual `finally`)

Any resource implementing `AutoCloseable` (JDBC `Connection`, `PreparedStatement`, `ResultSet`, `InputStream`, `Files.lines(...)`) closes **in reverse declaration order** even when an exception occurs.

```java
import java.io.BufferedReader;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

public class FileReaderUtil {
    public static String firstLine(Path path) throws IOException {
        try (BufferedReader reader = Files.newBufferedReader(path)) {
            return reader.readLine();
        }
        // If body AND close() BOTH throw:
        // - Body exception is the PRIMARY thrown exception
        // - close() exception is attached via getSuppressed() (never masked!)
    }
}
```
> **Why `try-with-resources` beats manual `finally`:** In a manual `try`/`finally`, an exception thrown inside `finally` (or a `return` inside `finally`!) **silently destroys** the original exception from `try`. Never write `return` inside `finally`!

---

## 3. Custom Exceptions (Enterprise Pattern)

```java
public abstract class DomainException extends RuntimeException {
    private final String errorCode;

    protected DomainException(String errorCode, String message, Throwable cause) {
        super(message, cause); // ALWAYS preserve cause for stack traces!
        this.errorCode = errorCode;
    }

    public String getErrorCode() { return errorCode; }
}

public final class InsufficientFundsException extends DomainException {
    public InsufficientFundsException(String accountRef, String details) {
        super("INSUFFICIENT_FUNDS", "Account " + accountRef + ": " + details, null);
    }
}
```

---

## 4. Production Best Practices & Common Mistakes

| Anti-Pattern ❌ | Better Engineering Practice ✅ |
|---|---|
| `catch (Exception e) {}` (swallowing silently) | Log with context OR handle explicitly; never hide failures |
| `catch (Exception e) { log.error(e); throw e; }` (log **and** rethrow → 5× duplicate log noise!) | Throw upward and **log once** at the boundary (`@RestControllerAdvice` / job runner) |
| Throwing `new RuntimeException("failed")` (losing original `cause`) | Wrap with `new OrderException("...", cause)` preserving root stack trace |
| Using exceptions for normal control flow (e.g., `Integer.parseInt` in hot loop) | Validate or return `Optional`/result type — stack-trace capture is expensive! |
| Returning `e.getMessage()` / stack trace directly in HTTP JSON | Return safe structured error code + trace ID; keep raw trace server-side (security!) |

## Self-Assessment
1. What happens when `try` throws `IOException` and `close()` throws `SQLException` inside `try-with-resources`?
2. Why can a subclass overriding a method throw a *narrower* checked exception (or none), but never a *broader* checked exception?
