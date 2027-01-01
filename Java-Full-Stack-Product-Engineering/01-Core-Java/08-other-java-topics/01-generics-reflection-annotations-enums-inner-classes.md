# Generics, Reflection, Annotations, Enums & Inner Classes

## Learning Objectives
1. Apply **Generics** safely — understanding **type erasure**, **invariance**, and **PECS** (`? extends` / `? super`).
2. Understand **Reflection** & **Annotations** (the exact foundation behind Spring, JPA, Jackson, and JUnit!).
3. Use **`enum`** and **static nested vs. inner classes** without memory-leak traps.

---

## 1. Generics & Type Erasure

**Concept:** Generics catch type mismatches at **compile time** and eliminate unsafe casts.

- **Type Erasure:** `javac` strips generic type arguments after checking them and inserts casts in bytecode. At runtime, `List<String>` and `List<Integer>` are **both** raw `List`!
  - Consequences: cannot do `new T()`, `new T[10]`, `instanceof List<String>`, or overload two methods differing only by `List<String>` vs `List<Integer>`.
- **Generics are invariant** (unlike covariant arrays!): `List<Dog>` is **NOT** a subtype of `List<Animal>`.
- **PECS Rule (Effective Java — Producer `extends`, Consumer `super`):**
  - Reading *from* a structure (it **produces** `T`) → `List<? extends Number>` (cannot add anything except `null`!).
  - Writing *into* a structure (it **consumes** `T`) → `List<? super Integer>` (can only read back as `Object`).

```java
import java.util.List;

public final class GenericsUtil {
    public static <T> void copy(List<? extends T> src, List<? super T> dest) {
        dest.addAll(src); // src produces T, dest consumes T
    }
}
```

---

## 2. Reflection & Custom Annotations (How Spring Works Under the Hood)

Frameworks scan `@Component`, `@RestController`, `@Entity`, and `@Transactional` at startup via **Reflection** (or build-time indexes).

```java
import java.lang.annotation.ElementType;
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.annotation.Target;

@Retention(RetentionPolicy.RUNTIME) // Must be RUNTIME for reflection!
@Target(ElementType.METHOD)
public @interface AuditAction {
    String value();
}
```
- **Retention policies:** `SOURCE` (discarded by compiler, e.g., `@Override`, Lombok), `CLASS` (in bytecode, ignored at runtime), `RUNTIME` (readable via reflection — Spring/Jackson/JPA).
- **Production trade-off:** Reflection carries minor startup/invocation overhead and weakens encapsulation (especially under JPMS strong encapsulation in JDK 17+). Cache `Method`/`Field` lookups or prefer Spring AOP / constructor injection / `MethodHandle`s. Never pass untrusted user strings to `Class.forName(...)`!

---

## 3. Enums (Full-Featured Type-Safe Singletons)
Every `enum` implicitly extends `java.lang.Enum` (so cannot extend another class, though it *can* implement interfaces!).
- **Best practice:** Store stable business codes (`code`), **never** rely on `.ordinal()` in database columns (reordering enum constants silently corrupts historical rows!).
- `EnumSet` and `EnumMap` use compact bit-vectors / arrays — blazingly fast and minimal memory!

---

## 4. Inner Classes vs. Static Nested Classes (Memory Leak Trap!)

| Type | Holds hidden ref to outer instance? | Best Use |
|---|---|---|
| `static class Node` (Static Nested) | **No** | Builders, helper DTOs, `LinkedList.Node` — **default choice!** |
| `class Inner` (Non-static Inner) | **Yes (`Outer.this`)** | Only when genuine access to outer instance state is required |
| Anonymous class / Lambda | Captures outer `this` *if referenced* | Callbacks (prefer lambdas for single-method interfaces) |

> **Common mistake:** Returning a long-lived non-static inner object or anonymous `Runnable` keeps the entire enclosing `Outer` object pinned in the Heap! Default to **`static class`**.

## Self-Assessment
1. Why does `Collections.copy(dest, src)` declare `List<? super T> dest, List<? extends T> src`?
2. Why is storing `Enum.ordinal()` in PostgreSQL dangerous during refactors?
