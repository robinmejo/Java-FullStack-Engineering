# Problem ANG-01: Race-Free Typeahead Search & Single-Flight JWT Refresh Interceptor

- **Difficulty:** Intermediate → Real-World Angular SDE-2
- **Concepts Tested:** RxJS (`debounceTime`, `distinctUntilChanged`, `switchMap`, `catchError`, `BehaviorSubject`/`filter`/`take`), Signals, functional `HttpInterceptorFn`
- **Prerequisite:** [Forms & HTTP](../../08-Angular/04-forms-and-http/README.md) & [RxJS & Signals](../../08-Angular/05-rxjs-and-signals/README.md)

## Problem Statement
1. **Typeahead Search:** Build an Angular search stream querying `/api/v1/employees?search=<q>` that waits 300ms after typing stops, skips duplicate queries, **cancels stale slow HTTP requests**, keeps the stream alive if a single API call fails, and cleans up automatically on destroy.
2. **Single-Flight JWT Refresh:** Suppose **5 parallel API calls** fail simultaneously with `401 Unauthorized` because the short-lived access JWT expired. Write a functional `HttpInterceptorFn` that issues **only ONE** `POST /api/v1/auth/refresh` call, queues the other 4 requests until the new token arrives, retries all 5 cleanly, and logs out only if refresh itself fails (avoiding infinite `401` retry loops!).

## Progressive Hints
- **Hint 1:** For search, put `catchError` **inside** the `switchMap` inner Observable — putting it outside kills the entire outer input stream after the first error!
- **Hint 2:** For refresh, track `isRefreshing` boolean + `refreshTokenSubject = new BehaviorSubject<string | null>(null)` and gate queued requests with `filter(t => t !== null), take(1)`.
- **Hint 3:** Never intercept `/auth/login` or `/auth/refresh` for retry — instant infinite loop!

---
> When done attempting independently: [Solution ANG-01](../solutions/angular/01-typeahead-and-jwt-interceptor-solution.md)
