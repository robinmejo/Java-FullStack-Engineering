# Strings, Immutability, String Pool, StringBuilder & StringBuffer

## Learning Objectives
1. Explain **why `String` is immutable** (security, hash caching, thread safety, String Pool sharing).
2. Trace **heap vs. String Pool** allocation, `intern()`, and **JDK 9+ Compact Strings**.
3. Choose accurately between `String`, `StringBuilder`, and `StringBuffer` — and spot `O(n²)` loop concatenation bugs immediately.

---

## Internal Working & Visual Reference

![Stack Frame, Heap and String Pool](../../assets/java/heap-stack-string-pool.svg)

*Figure 1: String literals resolve to a shared interned instance in the String Pool (Heap since JDK 7); `new String(...)` forces a distinct wrapper object on the Heap.*

### Key JDK Facts
- **String Pool location:** Moved from PermGen to the **main Heap in JDK 7** (GC-eligible!).
- **Compact Strings (JDK 9+, JEP 254):** Internally stores `private final byte[] value` + `byte coder` (`LATIN1` = 1 byte/char, `UTF16` = 2 bytes/char) instead of always `char[]` (2 bytes/char) — cutting typical ASCII string memory nearly in half!
- **Cached `hash` field:** `String` lazily caches `hashCode()` once computed — ideal for `HashMap` keys.
- **Immutability:** `String` is `final`, has private internal `byte[]`, and exposes zero mutating methods. Any operation (`toUpperCase()`, `replace()`, `concat()`) returns a **new** `String` (or `this` if unchanged).

---

## Why Immutability Matters (4 Concrete Reasons)
1. **String Pool Sharing:** Multiple variables safely share `"ROLE_ADMIN"` without one caller corrupting another's text.
2. **Thread Safety:** Immutable objects require zero synchronization across threads.
3. **Security:** Class names, JDBC URLs, file paths, and permissions cannot be mutated between validation and use (TOCTOU prevention).
4. **Reliable `HashMap` Keys:** Hash code never changes after insertion.

---

## `String` vs. `StringBuilder` vs. `StringBuffer`

| Type | Mutable? | Thread-Safe? | Performance | Best Use |
|---|---|---|---|---|
| `String` | No | Yes (immutable) | `O(n)` copy per concat in loop (`O(n²)` total!) | Constants, keys, return values, simple single-line concat |
| `StringBuilder` | Yes | **No** | Amortized `O(1)` append (`O(n)` total) | Loops, JSON/CSV builders, local variables (**default choice!**) |
| `StringBuffer` | Yes | Yes (`synchronized` methods) | Slightly slower due to lock overhead | Rare legacy shared-mutable-buffer cases |

> **Compiler Note:** Single-expression concat like `"Hi " + name + "!"` is compiled efficiently (`invokedynamic` `StringConcatFactory` since JDK 9), so don't replace readable 1-line expressions with `StringBuilder`. **Inside loops**, ALWAYS use `StringBuilder`!

---

## Progressive Examples

### Level 1 — Beginner: Pool vs. Heap
```java
String a = "java";
String b = "java";
String c = new String("java");
String d = c.intern();

System.out.println(a == b);      // true  (same pool entry)
System.out.println(a == c);      // false (c is a separate heap object)
System.out.println(a == d);      // true  (intern returns pooled ref)
System.out.println(a.equals(c)); // true  (same character sequence)
```

### Level 2 — Practical: Avoiding `O(n²)` Loop Concatenation
```java
import java.util.List;

public class CsvFormatter {
    // BAD: creates N intermediate String copies -> O(totalChars^2)
    public static String formatSlow(List<String> items) {
        String result = "";
        for (int i = 0; i < items.size(); i++) {
            if (i > 0) result += ",";
            result += items.get(i);
        }
        return result;
    }

    // GOOD: pre-sized StringBuilder or String.join -> O(totalChars)
    public static String formatFast(List<String> items) {
        StringBuilder sb = new StringBuilder(items.size() * 12);
        for (int i = 0; i < items.size(); i++) {
            if (i > 0) sb.append(',');
            sb.append(items.get(i));
        }
        return sb.toString();
    }
}
```

### Level 3 — Enterprise: Constant-Time Comparison & Log Redaction
```java
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;

public final class SecretCheck {
    // Avoid naive equals() short-circuit timing leaks for API tokens/HMACs
    public static boolean constantTimeEquals(String a, String b) {
        if (a == null || b == null) return false;
        return MessageDigest.isEqual(
                a.getBytes(StandardCharsets.UTF_8),
                b.getBytes(StandardCharsets.UTF_8));
    }
}
```

### Level 4 — Production & Security Considerations
- **Passwords:** Prefer `char[]` (and zero it with `Arrays.fill(pw, '\0')`) over `String` for in-memory password handling where frameworks allow — `String` lingers in the Heap/Pool until GC and shows up in heap dumps.
- **`intern()` abuse:** Calling `.intern()` on unbounded user input can fill the intern table and hurt GC pause times / hash bucket contention. Only intern small, bounded vocabularies (or prefer a bounded cache / `enum`).
- **Locale bug:** `str.toLowerCase()` uses the JVM default locale! In Turkish locale, `"I".toLowerCase()` produces dotless `'ı'`, breaking header/SQL checks! **Always pass `Locale.ROOT`** (`str.toLowerCase(Locale.ROOT)`).

### Level 5 — Interview Insight
- **Q:** *How many String objects are created by `String s = new String("abc");` assuming `"abc"` is not yet in the pool?*
- **A:** **Two** — one literal `"abc"` placed in the String Pool when the class loads/resolves, and one separate `String` wrapper object allocated on the Heap by `new`. (If `"abc"` was already pooled, only **one** new Heap object.)

## Self-Assessment
1. Why is `String.toLowerCase(Locale.ROOT)` mandatory for HTTP headers and enum lookups?
2. What is the time complexity difference between `s += word` vs `sb.append(word)` inside a loop of 100,000 words?
3. When can `String` actually become a *memory leak* when calling `.substring()` in JDK 6 vs JDK 7+? *(Research check: JDK 7u6 stopped sharing the giant backing `char[]` across substrings!)*
