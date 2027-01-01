# Angular Performance and Testing

## Performance

- Lazy-load routes and remove unused code.
- Use `OnPush` or signal-driven state deliberately.
- Avoid expensive template computations.
- Track list identity with stable keys.
- Paginate large datasets rather than rendering everything.
- Measure bundles, startup, interaction latency, and network waterfall.

```typescript
@Component({
  selector: 'app-employee-list',
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `
    @for (employee of employees(); track employee.id) {
      <app-employee-row [employee]="employee" />
    }
  `
})
export class EmployeeListComponent {
  readonly employees = input.required<readonly Employee[]>();
}
```

Stable tracking lets Angular reuse DOM nodes by employee ID. OnPush and Signals can reduce unnecessary checks, but performance should be measured with realistic list sizes and interactions. This snippet uses signal-based inputs from modern Angular; use `@Input` for older versions.

## Testing

Test services independently, components for visible behavior, forms for validation, and HTTP interactions with test utilities.

```typescript
it('renders one row for each employee', () => {
  const fixture = TestBed.createComponent(EmployeeListComponent);
  fixture.componentRef.setInput('employees', [
    { id: 'e-1', name: 'Asha', department: 'Platform' }
  ]);
  fixture.detectChanges();

  expect(fixture.nativeElement.querySelectorAll('app-employee-row').length)
    .toBe(1);
});
```

This checks user-visible component output, not the template's internal implementation. Configure the test module/imports according to the component's standalone or NgModule setup.

## Practical Measurement

Record baseline bundle size and a representative user journey. Optimize the actual bottleneck and compare the same measurement after the change.

## Exercises

1. Profile a long list and add stable tracking.
2. Lazy-load one feature route and compare initial bundle output.
3. Test a form's error and success states.
4. Add an HTTP test for an error response.
