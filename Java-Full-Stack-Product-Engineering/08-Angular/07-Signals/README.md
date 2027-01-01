# Angular Signals

## Signal Basics

A signal stores a value that consumers can read reactively. `computed` derives state and updates when its dependencies change.

```typescript
readonly employees = signal<Employee[]>([]);
readonly activeEmployees = computed(
  () => this.employees().filter(employee => employee.active)
);
```

## Effects

Use effects for synchronizing signal state to an external side effect, not for values that can be expressed as `computed`. Avoid creating feedback loops.

## Signals and RxJS

Signals are convenient for synchronous state and derived values. RxJS is suited to event streams, cancellation, timing, and asynchronous composition. Interop APIs should be selected for the installed Angular version.

## Exercises

1. Derive filtered and counted state with `computed`.
2. Replace a manually synchronized derived field.
3. Explain when an effect is appropriate.
4. Convert an Observable to a signal with lifecycle-aware interop.
