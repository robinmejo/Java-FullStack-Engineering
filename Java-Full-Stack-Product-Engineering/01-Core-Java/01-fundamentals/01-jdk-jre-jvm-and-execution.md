# JDK, JRE, JVM & Java Compilation/Execution Pipeline

## Learning Objectives
1. Distinguish **JDK**, **JRE**, and **JVM** accurately (including how modern JDK 11+ packaging changed).
2. Trace how **source code** becomes **bytecode** and then **native machine code**.
3. Handle **command-line arguments** cleanly and explain why Java achieves *Write Once, Run Anywhere* — and where platform differences still leak in.

---

## Concept & Why It Matters
- **Concept:** Java splits compilation and execution into two steps: `javac` compiles human-readable `.java` source into platform-neutral **bytecode** (`.class`), and a platform-specific **JVM** executes that bytecode by interpreting and JIT-compiling hot paths to native CPU machine instructions.
- **Why it matters:** Every Spring Boot deployment, Docker image (`eclipse-temurin:21-jre-alpine` vs `jdk`), `NoClassDefFoundError`, and startup-latency issue traces straight back to what lives in the JDK vs. runtime and how bytecode loads.

| Component | Contains | When You Need It |
|---|---|---|
| **JVM** (Java Virtual Machine) | ClassLoader, Runtime Data Areas, Interpreter, JIT, GC | Specification implemented by HotSpot, OpenJ9, GraalVM |
| **JRE** *(legacy standalone packaging removed after JDK 8; concept still used in Docker base images)* | JVM + standard core libraries (`java.base`, etc.) | Production runtime container (`jre` image) — smaller attack surface |
| **JDK** (Java Development Kit) | Runtime + `javac`, `javadoc`, `jshell`, `jcmd`, `jstack`, `jmap`, `jfr` | Development, CI builds (and note: lightweight `jcmd` diagnostics are handy!) |

---

## Internal Working & Architecture

![Java Compilation and Execution Pipeline](../../assets/java/java-compilation-execution.svg)

*Figure 1: Compile-time bytecode generation (`javac`) vs. runtime loading, tiered JIT compilation (C1/C2), and execution on HotSpot.*

1. **Source → Bytecode (`javac`):** Parses syntax, checks static types, erases generic type parameters into casts/bridges, desugars records/lambdas/string concat (`invokedynamic` since JDK 9), and writes a `.class` file with magic header `0xCAFEBABE`.
2. **Bytecode → Execution (JVM):**
   - **ClassLoader** loads, verifies (prevents forged stack/type operations), links, and initializes the class.
   - **Interpreter** runs bytecode immediately for fast startup while collecting invocation/branch profiles.
   - **JIT Compiler (HotSpot C1 + C2):** Compiles "hot" methods/loops into optimized native machine code (inlining, escape analysis, dead-code elimination). If a speculative assumption later fails, **deoptimization** safely drops back to the interpreter.

**Spec vs. Implementation:**
- *JVM Spec guarantees:* `.class` format, bytecode verification, IEEE-754 floating point, exception/stack semantics.
- *HotSpot implementation details:* Tiered C1/C2 thresholds, exact native code emitted, G1GC/ZGC ergonomics.

---

## Progressive Examples

### Level 1 — Beginner: Compiling, Running & Command-Line Args
```java
public class GreetingCli {
    public static void main(String[] args) {
        String name = args.length > 0 ? args[0] : "Engineer";
        System.out.println("Hello, " + name + "!");
    }
}
```
```bash
javac GreetingCli.java
java GreetingCli Robin
# Expected output:
# Hello, Robin!
```
- **Line-by-line note:** `args` is **never `null`** when launched by the JVM — with no arguments, `args.length == 0`. Notice Java 11+ also supports single-file source launch (`java GreetingCli.java Robin`) for quick scripts.

### Level 2 — Practical: Parsing CLI Flags Safely
```java
import java.util.HashMap;
import java.util.Map;

public class CliArgsParser {
    public static Map<String, String> parse(String[] args) {
        Map<String, String> options = new HashMap<>();
        for (String arg : args) {
            if (!arg.startsWith("--") || !arg.contains("=")) {
                throw new IllegalArgumentException("Expected --key=value, got: " + arg);
            }
            int eq = arg.indexOf('=');
            String key = arg.substring(2, eq).trim();
            String value = arg.substring(eq + 1);
            if (key.isEmpty()) {
                throw new IllegalArgumentException("Empty flag name in: " + arg);
            }
            options.put(key, value);
        }
        return options;
    }

    public static void main(String[] args) {
        System.out.println(parse(new String[]{"--env=prod", "--port=8080"}));
    }
}
```
**Expected output:** `{env=prod, port=8080}` (map iteration order is unspecified).

### Level 3 — Enterprise: Production Container Packaging Choice
```dockerfile
# Build stage uses JDK; runtime uses smaller JRE image (reduced CVE surface)
FROM eclipse-temurin:21-jdk-alpine AS build
WORKDIR /app
COPY pom.xml src ./
RUN ./mvnw -q package -DskipTests

FROM eclipse-temurin:21-jre-alpine
WORKDIR /app
COPY --from=build /app/target/app.jar app.jar
ENTRYPOINT ["java", "-XX:+UseContainerSupport", "-XX:MaxRAMPercentage=75.0", "-jar", "app.jar"]
```
*(Illustrative Dockerfile — not built in this step.)*

### Level 4 — Production Consideration: Inspecting Generated Bytecode
Run `javap -c -v GreetingCli.class` when debugging **why** `String` concatenation, lambdas, or `synchronized` behaves unexpectedly. That removes guesswork completely.

### Level 5 — Interview Insight
**Q:** *"Is Java compiled or interpreted?"*
**Strong SDE-2 answer:** *Both.* `javac` compiles source to bytecode ahead of time; the JVM initially interprets bytecode for fast startup and then JIT-compiles hot paths to native machine code using runtime profiling (tiered C1/C2 in HotSpot), which can even outperform naive static C/C++ in polymorphic call sites thanks to speculative devirtualization and inlining — at the cost of warm-up time and extra memory.

---

## Common Mistakes & Security Considerations
- **Common mistake:** Treating `args[0]` without checking `args.length > 0` → `ArrayIndexOutOfBoundsException`.
- **Common mistake:** Saying "Java is 100% platform-independent." File separators, default charset (UTF-8 by default only since JDK 18 via JEP 400!), OS signals, native libs, and clock/TZ differ across environments.
- **Security consideration:** Never pass secrets (`--db.password=...`) as CLI args — they are visible in `ps aux` / `/proc/<pid>/cmdline` on Linux hosts. Use environment variables or secret managers.

---

## Revision Summary & Self-Assessment
- **Remember:** `javac` → `.class` bytecode → ClassLoader → Interpreter + JIT (C1/C2) → Native CPU.
- **Self-check:** (1) Why does `java MyClass` take the class name while `javac MyClass.java` takes the file path? (2) What is one downside of JIT warm-up in serverless/auto-scaled services, and how do CDS/CRaC/GraalVM Native address it?
