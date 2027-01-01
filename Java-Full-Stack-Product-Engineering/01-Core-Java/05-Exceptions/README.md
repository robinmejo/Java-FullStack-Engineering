# Exception Handling

## Learning Objectives

- Distinguish checked exceptions, unchecked exceptions, and errors.
- Propagate meaningful failures.
- Use resources safely.
- Design APIs that do not leak implementation exceptions.

## Hierarchy

```text
Throwable
  -> Error
  -> Exception
       -> RuntimeException
       -> checked exceptions
```

Errors indicate serious JVM or system failures and should usually not be caught. Runtime exceptions indicate programming or invalid-state failures. Checked exceptions require explicit handling.

## Try-with-Resources

```java
try (BufferedReader reader = Files.newBufferedReader(path)) {
    return reader.readLine();
}
```

The JVM closes the resource in reverse creation order.

## Best Practices

- Catch the narrowest exception that can be handled.
- Do not catch and discard.
- Include context in exceptions.
- Use checked exceptions when the caller can realistically recover.
- Use unchecked exceptions for invalid arguments or impossible state.
- Preserve the original cause.
- Translate infrastructure exceptions at a boundary.

```java
try {
    return objectMapper.readValue(json, Order.class);
} catch (JsonProcessingException exception) {
    throw new InvalidOrderException("order JSON is invalid", exception);
}
```

## Transaction Boundary Example

Do not catch a database exception in a service and return success. Let a transaction boundary decide rollback and translate the failure into an API response.

## Common Mistakes

- `catch (Exception exception)` around unrelated operations.
- Empty catch blocks.
- Returning `null` when failure is ambiguous.
- Swallowing the root cause.
- Logging and rethrowing repeatedly.

## Exercises

1. Create a custom checked exception and a domain runtime exception.
2. Implement try-with-resources with two resources.
3. Translate a low-level I/O exception at an API boundary.
4. Test rollback and rollback-only behavior.
