# Serialization, File I/O (NIO.2), JDBC, Networking, Modules & Profiling

## Learning Objectives
1. Explain why classic **Java Serialization is dangerous** and when to use JSON/Protobuf/Avro instead.
2. Perform safe, leak-free **file I/O (`java.nio.file`)** and **JDBC (`PreparedStatement`, try-with-resources, connection pools)**.
3. Understand modern **HTTP networking (`java.net.http.HttpClient`)**, **JPMS modules**, and **JVM profiling basics**.

---

## 1. Java Serialization (`Serializable`) — Know the Risks
- **How it works:** Writes/reads object graphs to bytes via `ObjectOutputStream` / `ObjectInputStream`. Always declare `private static final long serialVersionUID = 1L;` if you ever implement `Serializable`.
- **Security Warning (Critical!):** **Deserializing untrusted Java bytes is a top Remote Code Execution (RCE) vector** (gadget chains invoking `readObject()`!).
- **Production recommendation:** Avoid Java native serialization for APIs, caches, or cross-service messages. Use **JSON (Jackson)**, **Protobuf (gRPC)**, or **Avro** — explicit, schema-versioned, polyglot, and safe.

---

## 2. File Handling (Modern NIO.2 — `java.nio.file`)
- Always specify **`StandardCharsets.UTF_8`** explicitly for portable text I/O.
- Always **stream** large files (`Files.lines`, `BufferedReader`, `InputStream`) instead of `Files.readAllBytes()` (which causes OOM on multi-GB uploads!).
- **Security (Path Traversal):** Before reading/writing a user-supplied filename, normalize and verify `resolved.startsWith(baseDir)` so `../../etc/passwd` is rejected!

```java
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;

public final class SafeFileLoader {
    public static String readInsideBase(Path baseDir, String relativeName) throws IOException {
        Path normalizedBase = baseDir.toAbsolutePath().normalize();
        Path target = normalizedBase.resolve(relativeName).normalize();
        if (!target.startsWith(normalizedBase)) {
            throw new SecurityException("Path traversal blocked: " + relativeName);
        }
        return Files.readString(target, StandardCharsets.UTF_8);
    }
}
```

---

## 3. JDBC Fundamentals (Foundation Beneath JPA & Hibernate)
Every ORM (Hibernate, jOOQ, Spring `JdbcTemplate`) eventually executes JDBC calls:
`DataSource (HikariCP pool)` → `Connection` → `PreparedStatement` → `ResultSet`.

```java
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.Optional;

public final class EmployeeJdbcDao {
    private static final String FIND_NAME_SQL =
            "SELECT full_name FROM employees WHERE employee_id = ?";

    public Optional<String> findNameById(Connection conn, long employeeId) throws SQLException {
        // ALWAYS PreparedStatement (prevents SQL injection + enables plan caching!)
        try (PreparedStatement ps = conn.prepareStatement(FIND_NAME_SQL)) {
            ps.setLong(1, employeeId);
            try (ResultSet rs = ps.executeQuery()) {
                return rs.next() ? Optional.of(rs.getString("full_name")) : Optional.empty();
            }
        }
    }
}
```
> **Never concatenate user input into SQL strings**, and **never create a raw TCP `DriverManager.getConnection()` per HTTP request** — always use a bounded pool (like **HikariCP**, Spring Boot's default).

---

## 4. Networking APIs (JDK 11+ `HttpClient`)
```java
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Duration;

HttpClient client = HttpClient.newBuilder()
        .connectTimeout(Duration.ofSeconds(3))
        .build();

HttpRequest request = HttpRequest.newBuilder()
        .uri(URI.create("https://api.example.com/health"))
        .timeout(Duration.ofSeconds(5)) // ALWAYS set request timeout!
        .GET()
        .build();
// HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
```

---

## 5. Java Platform Module System (JPMS — Java 9+)
- Defined via `module-info.java` (`requires`, `exports`, `opens` for reflection).
- Benefits: strong encapsulation of internal JDK APIs (`sun.misc.*`, `java.base` internals) and custom minimal runtime images via **`jlink`**.
- **Enterprise reality:** Most Spring Boot apps stay on the classpath (due to ecosystem reflection/scanning), while libraries and JDK itself enforce module encapsulation (explaining `--add-opens` flags when legacy libs reflect into JDK internals).

---

## 6. Profiling Workflow (Measure, Don't Guess)
1. **Define symptom:** High p99 latency? Rising heap? CPU spike?
2. **Capture low-overhead profile:** **JDK Flight Recorder (JFR)** (`jcmd <pid> JFR.start duration=60s filename=app.jfr`) or **async-profiler** (flame graphs!).
3. **Read top-down:** Fix the **widest flame** first (often a single DB query, regex, JSON serialization loop, or lock contention — not a `StringBuilder` micro-tweak).

## Self-Assessment
1. Why does `PreparedStatement` defend against SQL injection *even when* user input contains `' OR '1'='1`?
2. What is the difference between `exports` and `opens` in `module-info.java`?
