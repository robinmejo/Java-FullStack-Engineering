# Advanced Java

This section covers language and runtime features used to build reusable libraries and robust application code.

## Generics

Generics provide compile-time type safety and avoid many casts:

```java
List<String> names = new ArrayList<>();
names.add("Ada");
String first = names.get(0);
```

`List<? extends Number>` is useful when reading numbers; `List<? super Integer>` is useful when writing integers. This is the producer-extends, consumer-super (PECS) rule. Generic types are invariant: `List<Integer>` is not a subtype of `List<Number>`.

## Annotations and Reflection

Annotations attach metadata to declarations. Frameworks can inspect runtime-retained annotations using reflection to configure behavior. Reflection trades compile-time visibility and directness for dynamic discovery; validate reflected metadata at startup and avoid making it the default application design.

## I/O and NIO

Use `Path` and `Files` for filesystem operations. Prefer buffered streams for large data and try-with-resources for deterministic closure. For network and file work, consider asynchronous or channel APIs only when the workload and framework justify the complexity.

## Serialization

Java native serialization couples data to implementation details and can create security risks when deserializing untrusted input. Prefer explicit formats such as JSON or Protocol Buffers with schemas, validation, and compatibility rules.

## Exercises

1. Write a generic method with an upper-bounded wildcard.
2. Inspect a runtime-retained annotation on a class.
3. Copy a file with `Files` and test error handling.
4. Explain why native deserialization of untrusted input is unsafe.
