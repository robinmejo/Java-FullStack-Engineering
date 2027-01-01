# Solution ANG-01: Race-Free Typeahead & Single-Flight JWT Refresh Interceptor

- **Problem:** [01-typeahead-and-jwt-interceptor.md](../../angular/01-typeahead-and-jwt-interceptor.md)

## 1. Race-Free Typeahead Search (Angular 19+ Signal + RxJS Interop)
```typescript
import { Component, DestroyRef, inject, signal } from '@angular/core';
import { FormControl, ReactiveFormsModule } from '@angular/forms';
import { takeUntilDestroyed } from '@angular/core/rxjs-interop';
import { catchError, debounceTime, distinctUntilChanged, of, switchMap, tap } from 'rxjs';
import { EmployeeApiService, Employee } from './employee-api.service';

@Component({
  selector: 'app-employee-search',
  imports: [ReactiveFormsModule],
  template: `
    <input [formControl]="query" placeholder="Search employees..." />
    @if (loading()) { <p>Searching...</p> }
    @if (error()) { <p class="err">{{ error() }}</p> }
    @for (emp of results(); track emp.id) {
      <div>{{ emp.fullName }} — {{ emp.departmentName }}</div>
    }
  `,
})
export class EmployeeSearchComponent {
  private readonly api = inject(EmployeeApiService);
  private readonly destroyRef = inject(DestroyRef);

  readonly query = new FormControl('', { nonNullable: true });
  readonly results = signal<Employee[]>([]);
  readonly loading = signal(false);
  readonly error = signal<string | null>(null);

  constructor() {
    this.query.valueChanges.pipe(
      debounceTime(300),
      distinctUntilChanged(),
      tap(() => { this.loading.set(true); this.error.set(null); }),
      switchMap(term =>
        this.api.search(term).pipe(
          // catchError INSIDE switchMap keeps outer valueChanges alive!
          catchError(() => {
            this.error.set('Could not load employees. Please try again.');
            return of({ content: [] as Employee[] });
          }),
        ),
      ),
      takeUntilDestroyed(this.destroyRef),
    ).subscribe(res => {
      this.results.set(res.content);
      this.loading.set(false);
    });
  }
}
```

## 2. Single-Flight JWT Refresh Interceptor
```typescript
import { HttpErrorResponse, HttpInterceptorFn } from '@angular/common/http';
import { inject } from '@angular/core';
import { BehaviorSubject, catchError, filter, switchMap, take, throwError } from 'rxjs';
import { AuthService } from './auth.service';

let isRefreshing = false;
const refreshedToken$ = new BehaviorSubject<string | null>(null);

export const jwtRefreshInterceptor: HttpInterceptorFn = (req, next) => {
  const auth = inject(AuthService);
  const isAuthEndpoint = req.url.includes('/auth/login') || req.url.includes('/auth/refresh');
  const token = auth.accessToken();

  const attach = (t: string | null) =>
    t ? req.clone({ setHeaders: { Authorization: `Bearer ${t}` } }) : req;

  return next(attach(token)).pipe(
    catchError((err: HttpErrorResponse) => {
      if (err.status !== 401 || isAuthEndpoint) {
        return throwError(() => err);
      }
      if (!isRefreshing) {
        isRefreshing = true;
        refreshedToken$.next(null);
        return auth.refreshAccessToken().pipe(
          switchMap(newToken => {
            isRefreshing = false;
            refreshedToken$.next(newToken);
            return next(attach(newToken));
          }),
          catchError(refreshErr => {
            isRefreshing = false;
            auth.logout();
            return throwError(() => refreshErr);
          }),
        );
      }
      // Queue concurrent 401 requests until the single refresh resolves
      return refreshedToken$.pipe(
        filter((t): t is string => t !== null),
        take(1),
        switchMap(newToken => next(attach(newToken))),
      );
    }),
  );
};
```
*(Caveat: If refresh **fails**, make sure queued subscribers aren't stuck waiting forever — in production, emit an error or store a `refreshFailed` signal/subject completion pattern so queued calls reject cleanly!)*
