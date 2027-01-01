# Data Types, Casting, Operators, Control Flow, Arrays, Wrappers & Modifiers

## Learning Objectives
1. Differentiate **primitive types** vs. **reference types** in memory and semantics.
2. Predict **widening/narrowing casts**, **integer overflow**, **floating-point precision bugs**, and **autoboxing traps**.
3. Apply **packages, access modifiers, `static`, and `final`** accurately with zero ambiguity.

---

## 1. Primitive vs. Reference Types

| Primitive | Size (Spec) | Default (Field Only!) | Range / Note | Wrapper |
|---|---:|---|---|---|
| `byte` | 8-bit | `0` | `-128` to `127` | `Byte` |
| `short` | 16-bit | `0` | `-32,768` to `32,767` | `Short` |
| `int` | 32-bit | `0` | `-2^31` to `2^31 - 1` (~2.1B) | `Integer` |
| `long` | 64-bit | `0L` | `-2^63` to `2^63 - 1` | `Long` |
| `float` | 32-bit | `0.0f` | IEEE-754 — **never for money** | `Float` |
| `double` | 64-bit | `0.0d` | IEEE-754 — **never for money** | `Double` |
| `char` | 16-bit | `'\u0000'` | Unsigned UTF-16 code unit (`0..65535`) | `Character` |
| `boolean` | Logical true/false | `false` | Size is JVM-dependent (often 1 byte in arrays) | `Boolean` |

**Local variables have NO default values** — the compiler rejects reading an uninitialized local variable. Object fields receive the defaults above.

- **Pass-by-value invariant (always!):** Java is **strictly pass-by-value**. For primitives, the value is copied. For references, the *reference address* is copied — reassigning the parameter inside a method never changes the caller's variable, though mutating the target object's fields *is* visible to the caller.

---

## 2. Type Casting, Overflow & Precision Traps

```java
// 1. Widening (implicit, safe except precision loss int->float, long->double)
int count = 42;
long wideCount = count;

// 2. Narrowing (explicit, truncates/overflows silently!)
int big = 130;
byte wrapped = (byte) big; // -126 (two's complement wrap!)

// 3. Binary numeric promotion
byte a = 10, b = 20;
// byte sum = a + b;      // Compile error: a + b promoted to int!
int sum = a + b;          // 30

// 4. Financial bug with double vs BigDecimal
System.out.println(0.1 + 0.2); // 0.30000000000000004
// Always construct BigDecimal from String (or integer minor units like paise/cents)
```

**Production consideration:** Use `Math.addExact` / `Math.multiplyExact` when overflow must fail loudly instead of silently wrapping negative (common in binary search midpoint `(low + high) / 2` — use `low + (high - low) / 2`!).

---

## 3. Wrapper Classes, Autoboxing & Cache Pitfall

- **Integer cache (JLS §5.1.7):** `Integer.valueOf(int)` is **guaranteed** to cache values from **`-128` to `127`** (upper bound configurable via `-XX:AutoBoxCacheMax`).

```java
Integer x = 127, y = 127;
Integer p = 128, q = 128;
System.out.println(x == y);      // true  (cached instance)
System.out.println(p == q);      // false (distinct heap objects!)
System.out.println(p.equals(q)); // true  (value equality)

// Unboxing null throws NullPointerException at runtime!
Integer nullable = null;
// int crash = nullable; // NPE inside nullable.intValue()
```

**Performance consideration:** Summing `10_000_000` numbers into a boxed `Long sum = 0L;` inside a loop allocates ~10M short-lived `Long` objects! Use primitive `long sum = 0L;` in hot loops and DSA solutions.

---

## 4. Operators, Control Flow, Methods & Arrays

- **Operators to watch:** Short-circuit `&&` / `||` vs. bitwise/non-short-circuit `&` / `|`; signed right shift `>>` vs. unsigned `>>>` (critical in `HashMap` perturbation and binary search!).
- **Enhanced `for-each`:** Clean for reading, cannot modify array slots directly or structurally remove from a `Collection` (use `Iterator.remove()` or `removeIf`).
- **Arrays:** Fixed length, contiguous memory, zero-indexed, covariant (`String[]` is a subtype of `Object[]` — assigning an `Integer` into it via `Object[]` throws `ArrayStoreException` at runtime!). Use `Arrays.equals()` / `Arrays.deepEquals()`, never `==` or `.equals()`.
- **Method overloading:** Resolved at **compile time** based on reference type and parameter list (return type alone cannot overload).

---

## 5. Packages, Access Modifiers, `static` & `final`

| Modifier | Same Class | Same Package | Subclass (other pkg) | Everywhere |
|---|---|---|---|---|
| `private` | ✅ | ❌ | ❌ | ❌ |
| *(package-private / default)* | ✅ | ✅ | ❌ | ❌ |
| `protected` | ✅ | ✅ | ✅ *(via subclass ref)* | ❌ |
| `public` | ✅ | ✅ | ✅ | ✅ |

- **`static`:** Belongs to the **class** (initialized once when the class initializes), not any instance. *Never* keep per-request mutable state in `static` fields (race conditions + memory leaks!). Static methods are **hidden**, not overridden (resolved by compile-time reference type).
- **`final`:**
  - `final` variable: Reference/primitive value **cannot be reassigned** (does *not* make a referenced `List` immutable!).
  - `final` method: Cannot be overridden.
  - `final` class: Cannot be subclassed (e.g., `String`, `Integer`, `record`).

---

## Progressive Enterprise Example (Level 3–4: Safe Money & Config Constants)
```java
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.Objects;

public final class Money {
    private final BigDecimal amount;
    private final String currency;

    public Money(BigDecimal amount, String currency) {
        Objects.requireNonNull(amount, "amount must not be null");
        if (currency == null || currency.length() != 3) {
            throw new IllegalArgumentException("ISO-4217 3-letter currency required");
        }
        this.amount = amount.setScale(2, RoundingMode.HALF_EVEN); // Banker's rounding
        this.currency = currency.toUpperCase();
    }

    public Money add(Money other) {
        if (!this.currency.equals(other.currency)) {
            throw new IllegalArgumentException("Currency mismatch: " + currency + " vs " + other.currency);
        }
        return new Money(this.amount.add(other.amount), this.currency);
    }

    public BigDecimal amount() { return amount; }
    public String currency() { return currency; }

    @Override
    public String toString() { return currency + " " + amount; }
}
```
*(In Java 21, this maps even more concisely to a `record` with a compact constructor — covered in Modern Java!)*

---

## Common Mistakes & Interview Insights
- **Common mistake:** Using `==` on boxed wrappers (`Integer`/`Long`) or `String`. Always use `.equals()` or `Objects.equals()`.
- **Common mistake:** Declaring `public static final List<String> ROLES = new ArrayList<>();` thinking it is immutable. Use `List.of("USER", "ADMIN")`.
- **Interview insight:** `a == b` where `Integer` is compared against primitive `int` *unboxes* the wrapper (value comparison — and throws NPE if `null`!).

## Self-Assessment
1. Why is `private static final` safe for `List.of(...)` but dangerous for `new HashMap<>()` in Spring services?
2. What prints for `Integer a = 200; int b = 200; System.out.println(a == b);`?
3. Why does Java allow `(Object[]) new String[2]` and throw `ArrayStoreException` at runtime instead of failing at compile time?
