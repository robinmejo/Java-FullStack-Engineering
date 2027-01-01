# RxJS & Angular Signals — When to Use Each

![RxJS Async Search Pipeline](../../assets/angular/rxjs-operator-pipeline.svg)

![Angular Signals Reactive Graph](../../assets/angular/signals-reactive-graph.svg)

---

## 1. RxJS Essentials (`Observable`, `Subject`, `BehaviorSubject`, Flattening Operators)
- **`Observable`:** Lazy, unicast stream (each subscriber triggers its own execution — e.g., HTTP request!).
- **`Subject`:** Multicast event emitter (no initial value; late subscribers miss past events).
- **`BehaviorSubject`:** Holds a **current value** and replays it immediately to new subscribers (classic pre-Signal store!).

| Higher-Order Operator | Behavior on New Outer Emission | Real Use Case |
|---|---|---|
| **`switchMap`** | **Cancels** previous inner Observable | Typeahead search, route-param fetch (kills stale HTTP races!) |
| **`exhaustMap`** | **Ignores** new emissions while busy | Login / payment submit button (prevents double clicks!) |
| **`concatMap`** | **Queues** sequentially in exact order | Sequential ordered updates / uploads |
| **`mergeMap`** | Runs **all concurrently** | Parallel independent deletes / fetches (watch concurrency limit!) |

### Leak-Free Cleanup Rule
- Prefer the **`async` pipe** in templates (auto-subscribes & auto-unsubscribes!).
- In TypeScript, use **`takeUntilDestroyed()`** (from `@angular/core/rxjs-interop`) or **`toSignal()`** — never leave raw `.subscribe()` dangling!

## 2. Angular Signals (`signal`, `computed`, `effect`)
```typescript
import { computed, effect, signal } from '@angular/core';

const employees = signal([
  { id: 1, name: 'Arun', dept: 'ENG' },
  { id: 2, name: 'Priya', dept: 'HR' },
]);
const query = signal('');

// Lazy, memoized, synchronous — zero subscribe/unsubscribe leaks!
const filtered = computed(() => {
  const q = query().trim().toLowerCase();
  return employees().filter(e => e.name.toLowerCase().includes(q));
});

// Side effects ONLY (logging, localStorage, canvas sync) — NEVER mutate other state inside effect unnecessarily!
effect(() => {
  console.log(`Visible employees: ${filtered().length}`);
});
```

## 3. Interop Rule of Thumb
- **Signals:** Synchronous UI/component/derived state (`loading`, `selectedId`, `filteredList`, `isFormValid`).
- **RxJS:** Asynchronous event coordination over time (HTTP pipelines, debouncing, cancellation, WebSockets, retries).
- **Bridge cleanly:** `toSignal(obs$, { initialValue: [] })` and `toObservable(mySignal)`.
