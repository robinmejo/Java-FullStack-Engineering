# Angular Quick Revision

- Components bind state to templates.
- Services own shared application operations.
- Interceptors apply cross-cutting HTTP behavior.
- RxJS models asynchronous event streams.
- Signals model reactive state.
- OnPush limits change detection.
- `switchMap` cancels prior inner emissions.
- Lazy routes split application bundles.
- Server authorization is mandatory.

```typescript
readonly results = toSignal(
  this.searchControl.valueChanges.pipe(
    debounceTime(250),
    distinctUntilChanged(),
    switchMap(term => this.searchService.search(term))
  ),
  { initialValue: [] }
);
```

`switchMap` makes the newest search authoritative; configure `toSignal` and lifecycle behavior for the installed Angular version.
