# RxJS

## Observable

An Observable represents a stream that may emit zero or more values over time. A subscription starts or connects to execution depending on the source.

## Operators

- `map`: transform each value.
- `filter`: keep matching values.
- `switchMap`: replace the prior inner subscription.
- `mergeMap`: run inner operations concurrently.
- `concatMap`: queue operations sequentially.
- `catchError`: recover or rethrow.
- `shareReplay`: share and replay emissions; configure lifecycle deliberately.

## Search Example

```typescript
const results$ = terms$.pipe(
  debounceTime(250),
  distinctUntilChanged(),
  switchMap(term => api.search(term))
);
```

`switchMap` is useful when only the newest search result matters. It is not suitable for operations that must all complete, such as ordered writes.

## Subscription Lifetime

Prefer `async` pipe or lifecycle-aware operators. A forgotten subscription to a long-lived source can retain component state.

## Exercises

1. Compare `switchMap`, `mergeMap`, and `concatMap` for HTTP calls.
2. Add retry only for retryable failures.
3. Prevent duplicate submit clicks.
4. Test cancellation and error recovery.
