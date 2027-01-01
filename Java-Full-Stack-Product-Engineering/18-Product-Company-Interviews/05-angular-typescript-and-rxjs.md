# Angular, TypeScript & RxJS Interviews

### Q1. Compare `switchMap`, `mergeMap`, `concatMap`, and `exhaustMap` with real UI scenarios.
- **What the interviewer evaluates:** Practical RxJS fluency beyond memorizing names.
- **Fundamental explanation:** All four flatten nested inner Observables — they differ in how they handle overlapping emissions.
- **Detailed answer:** `switchMap` cancels old (typeahead search); `exhaustMap` ignores new while busy (login/payment submit!); `concatMap` queues strictly in order; `mergeMap` runs all concurrently.
- **Practical example:** Using `switchMap` for search ensures a slow response for `"ja"` never overwrites fresh results for `"java"`!
- **Follow-up questions:** Where must `catchError` sit so the outer stream stays alive? How do you avoid subscription leaks?
- **Common answer mistakes:** Nesting `.subscribe()` inside `.subscribe()` or using `mergeMap` on a Pay button!
- **SDE-2-level discussion:** Contrast RxJS for async event coordination vs Angular **Signals** (`computed`, `effect`) for synchronous UI state.

### Q2. How do `Default`, `OnPush`, and Zoneless change detection differ — and why does `items.push()` break `OnPush`?
- **What the interviewer evaluates:** Angular runtime internals.
- **Fundamental explanation:** `OnPush` skips checking a subtree unless input references change, an event fires inside it, an `async` pipe emits, or a read Signal updates.
- **Detailed answer:** `items.push(x)` mutates the existing array **reference**, so Angular sees `oldRef === newRef` and skips re-rendering! Always assign a new reference (`[...items, x]`) or update a Signal (`items.update(...)`).
- **Practical example:** Moving to `OnPush` + Signals removes unnecessary DOM checks and prepares cleanly for **Zoneless** Angular (dropping Zone.js!).
- **Follow-up questions:** Why avoid heavy method calls inside HTML templates? When should you use `track item.id` in `@for`?
- **Common answer mistakes:** Calling `ChangeDetectorRef.detectChanges()` blindly everywhere as a band-aid.
- **SDE-2-level discussion:** Discuss bundle savings, cleaner async/await stack traces, and keeping Signal stores immutable.
