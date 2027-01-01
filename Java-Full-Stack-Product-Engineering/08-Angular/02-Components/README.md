# Angular Components

## Responsibility

A component coordinates presentation state and user events. Move reusable data access and business operations into services.

## Data Flow

- Property binding sends state to a child.
- Event binding sends a user action to component logic.
- Two-way binding combines property and event flow.
- Content projection inserts caller-provided template content.

```typescript
@Component({
  selector: 'app-employee-row',
  template: `
    <button type="button" (click)="selected.emit(employee.id)">
      {{ employee.name }}
    </button>
  `
})
export class EmployeeRowComponent {
  @Input() employee!: Employee;
  @Output() selected = new EventEmitter<string>();
}
```

The parent supplies `employee` through property binding and listens with `(selected)="open($event)"`. `!` only satisfies TypeScript's initialization check; the parent must actually provide a valid employee.

## Lifecycle

Common hooks include `ngOnInit`, `ngOnChanges`, and `ngOnDestroy`. Use destruction cleanup for subscriptions and listeners; newer Angular versions provide lifecycle-aware interop such as `takeUntilDestroyed`.

## Change Detection

Use immutable input updates and Signals or `OnPush` to make state changes explicit. Avoid expensive functions in template expressions.

## Exercises

1. Build a searchable employee table component.
2. Split a page into parent and presentational child.
3. Emit a typed selection event.
4. Clean up a manually created subscription.
