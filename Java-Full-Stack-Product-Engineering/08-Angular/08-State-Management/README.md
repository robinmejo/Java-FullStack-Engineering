# Angular State Management

## State Categories

- Server state: fetched, cached, refreshed, and invalidated data.
- UI state: selected tab, open dialog, local form draft.
- Shared client state: cross-route session or workflow state.

## Start Simple

Use component state or a focused service for local needs. Introduce NgRx when explicit actions, reducers, effects, tooling, and consistent cross-feature workflows justify its complexity.

```typescript
@Injectable({ providedIn: 'root' })
export class EmployeeSelectionStore {
  private readonly selectedIdState = signal<string | null>(null);
  readonly selectedId = this.selectedIdState.asReadonly();
  readonly hasSelection = computed(() => this.selectedId() !== null);

  select(id: string): void {
    this.selectedIdState.set(id);
  }

  clear(): void {
    this.selectedIdState.set(null);
  }
}
```

The private writable signal protects updates behind named operations. Consumers can read `selectedId` but cannot directly set it. This small state belongs in a service; a global action/reducer framework is not automatically required.

## NgRx Concepts

- Actions describe events.
- Reducers compute immutable state.
- Selectors derive views.
- Effects coordinate side effects.

Do not duplicate server truth in several stores without a synchronization strategy.

Conceptual NgRx flow:

```text
component dispatches LoadEmployees
-> effect calls API
-> effect emits LoadEmployeesSuccess or LoadEmployeesFailure
-> reducer stores the result
-> selector derives the visible list
```

Reducers should remain pure; network calls belong in effects.

## Exercises

1. Model a local editor state in a service.
2. Define actions and reducer for a cart.
3. Design loading, success, empty, and error states.
4. Decide whether a feature needs NgRx and explain why.
