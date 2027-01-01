# TypeScript Fundamentals

## Static Types

TypeScript checks types before JavaScript execution; types are erased from generated JavaScript and do not validate network payloads at runtime.

```typescript
type Result<T> =
  | { ok: true; value: T }
  | { ok: false; message: string };

function unwrap<T>(result: Result<T>): T {
  if (result.ok) return result.value;
  throw new Error(result.message);
}
```

The discriminant `ok` narrows the union in each branch.

## Interfaces and Types

Use interfaces for object contracts when extension/implementation is useful. Use type aliases for unions, intersections, and mapped types. Neither is a runtime validator.

## Generics

Generics preserve relationships between input and output types:

```typescript
function first<T>(values: readonly T[]): T | undefined {
  return values[0];
}
```

## External Data

Treat JSON as untrusted. Parse from `unknown`, validate its shape, and only then use it as an application model.

## Exercises

1. Model API success and failure as a discriminated union.
2. Add a generic page response type.
3. Narrow an `unknown` JSON value safely.
4. Refactor `any` usage to explicit types.
