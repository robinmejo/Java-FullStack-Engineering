# Angular and TypeScript

## Learning Objectives

- Build typed Angular applications with standalone components or compatible modules.
- Manage HTTP, forms, routing, RxJS, Signals, state, and lifecycle safely.
- Explain change detection and performance.
- Test components, services, templates, and HTTP behavior.

## TypeScript

```typescript
interface Employee {
  id: string;
  name: string;
  department: string;
}

type EmployeeForm = Pick<Employee, 'name' | 'department'>;
```

Use `unknown` for untrusted external values and narrow or validate before use.

## Component Example

```typescript
@Component({
  selector: 'app-employees',
  templateUrl: './employees.component.html'
})
export class EmployeesComponent implements OnInit {
  readonly employees = signal<Employee[]>([]);

  constructor(private employeeService: EmployeeService) {}

  ngOnInit(): void {
    this.employeeService.list().subscribe({
      next: employees => this.employees.set(employees),
      error: () => this.employees.set([])
    });
  }
}
```

## RxJS

Use `takeUntilDestroyed` or explicit subscription cleanup for long-lived streams. `switchMap` cancels the previous HTTP subscription for a search, while `mergeMap` allows concurrent requests.

```typescript
search.valueChanges.pipe(
  debounceTime(300),
  distinctUntilChanged(),
  switchMap(term => this.searchService.search(term))
).subscribe();
```

## Signals

Signals provide synchronous reactive state and `computed` derived values. RxJS remains useful for event streams and HTTP composition.

## Change Detection

OnPush components update for input identity changes, state signals, async pipe emissions, or explicit notifications. Mutating an object in place may not trigger identity-dependent rendering.

## HTTP Flow

```text
component -> service -> interceptor -> HTTP -> backend
-> observable emission -> state update -> template update
```

## Security

Angular sanitizes dangerous HTML by context, but it does not replace server authorization. Never rely on hidden UI controls as an authorization boundary.

## Exercises

1. Build an employee search with cancellation.
2. Convert a component field to a Signal.
3. Add a bearer-token and error interceptor.
4. Add unit and HTTP tests.
