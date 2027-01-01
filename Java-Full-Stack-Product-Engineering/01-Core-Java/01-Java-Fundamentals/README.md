# Java Fundamentals

## Learning Objectives

- Explain compilation and execution.
- Use types, operators, control flow, arrays, strings, and packages correctly.
- Understand primitive and reference semantics.
- Avoid common null, casting, and mutability mistakes.

## JDK, JRE, and JVM

The JDK contains tools such as the compiler and runtime components. The JVM executes platform-independent bytecode. A Java source file is compiled to `.class` bytecode, and the JVM loads, verifies, interprets, and may JIT-compile that bytecode.

## Primitive and Reference Types

Primitive variables hold values directly; reference variables hold references to objects. Assignment of primitive values copies the value. Assignment of reference values copies the reference, not the object.

```java
int a = 10;
int b = a;
b = 20;

StringBuilder first = new StringBuilder("A");
StringBuilder second = first;
second.append("B");

System.out.println(a); // 10
System.out.println(b); // 20
System.out.println(first); // AB
System.out.println(second); // AB
```

The two `StringBuilder` variables refer to the same mutable object, so mutating through `second` is visible through `first`.

## Strings

`String` is immutable. Concatenation that creates a new value does not modify an existing object. The string pool may reuse literals, but application code should not depend on identity comparisons.

```java
String left = "Java";
String right = new String("Java");

System.out.println(left.equals(right)); // true
System.out.println(left == right);      // false
```

Use `equals` for content. Use `StringBuilder` for repeated string changes in a loop.

## Arrays

Arrays are fixed-size, contiguous reference or primitive storage structures. They can be efficient but require resizing logic in application code.

```java
int[] scores = {90, 80, 70};
for (int i = 0; i < scores.length; i++) {
    System.out.println(scores[i]);
}
```

Use collections when size and behavior must be managed beyond fixed indexed access.

## Wrapper Classes

Wrappers represent primitives as objects and are required by Java APIs that operate on generic object types.

```java
List<Integer> values = new ArrayList<>();
values.add(10); // boxing
int first = values.get(0); // unboxing
```

Unboxing can throw `NullPointerException` if a wrapper is `null`:

```java
Integer count = null;
int value = count; // runtime NullPointerException
```

## Execution Flow Example

```java
public class AccountClassifier {
    public static String classify(long balance) {
        if (balance < 0) {
            return "OVERDRAWN";
        }
        if (balance == 0) {
            return "ZERO";
        }
        return "POSITIVE";
    }
}
```

Dry run for `balance = 0`:

| Step | Condition | Result |
|---|---|---|
| 1 | `0 < 0` | false |
| 2 | `0 == 0` | true |
| 3 | Return | `ZERO` |

## Common Mistakes

- Using `==` to compare objects.
- Calling methods on a nullable reference.
- Exposing mutable arrays or collections.
- Using floating-point values for money.
- Ignoring integer overflow.
- Relying on string pooling identity.

## Hands-On Exercises

1. Implement a method that reverses a string without changing its input.
2. Implement an array insertion that creates a larger array.
3. Compare primitive, wrapper, mutable, and immutable behavior.
4. Detect overflow for a sum of two `int` values.

## Revision Summary

- Compile source to bytecode and execute it with the JVM.
- Primitive assignment copies values; reference assignment copies references.
- Strings are immutable; use `equals` for content.
- Arrays are fixed size and indexed.
- Boxed primitives can be null.
- Use `StringBuilder` for repeated mutation.
