# Angular Forms

## Reactive Forms

Reactive forms represent controls and validation in TypeScript. They are suitable for dynamic or complex forms.

```typescript
readonly form = new FormGroup({
  name: new FormControl('', {
    nonNullable: true,
    validators: [Validators.required, Validators.maxLength(100)]
  })
});
```

Client validation improves usability; the server must repeat validation.

## Validation UX

Show errors after a control is touched or the form is submitted. Keep server validation errors distinguishable from local field validation.

## Template-Driven Forms

Template-driven forms are suitable for simpler forms with less dynamic control composition.

## Exercises

1. Add cross-field password confirmation.
2. Map a server validation error to a control.
3. Disable submit while invalid or submitting.
4. Test valid, invalid, and server-failure flows.
