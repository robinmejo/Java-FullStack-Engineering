# Forms (Template-Driven & Reactive), `HttpClient`, Interceptors & Error Handling

## 1. Template-Driven vs. Reactive Forms
| Aspect | Template-Driven (`ngModel`) | Reactive Forms (`FormBuilder` / `FormGroup`) |
|---|---|---|
| Logic lives in | HTML template | TypeScript class (typed!) |
| Best for | Tiny login/search inputs | **Complex enterprise forms**, cross-field & async validation, dynamic arrays (`FormArray`) |
| Testability | Harder | **Unit-testable directly without DOM!** |

```typescript
import { Component, inject } from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';

@Component({
  selector: 'app-employee-form',
  imports: [ReactiveFormsModule],
  template: `
    <form [formGroup]="form" (ngSubmit)="submit()">
      <input formControlName="fullName" placeholder="Full Name" />
      <input formControlName="email" type="email" placeholder="Work Email" />
      <button type="submit" [disabled]="form.invalid">Save</button>
    </form>
  `,
})
export class EmployeeFormComponent {
  private readonly fb = inject(FormBuilder);

  // NonNullableFormBuilder guarantees strict string types (not string | null)!
  readonly form = this.fb.nonNullable.group({
    fullName: ['', [Validators.required, Validators.minLength(2)]],
    email: ['', [Validators.required, Validators.email]],
  });

  submit(): void {
    if (this.form.invalid) {
      this.form.markAllAsTouched();
      return;
    }
    const payload = this.form.getRawValue();
    // call EmployeeApiService.create(payload)
    console.log(payload);
  }
}
```

## 2. `HttpClient` + Functional JWT Interceptor
```typescript
import { HttpInterceptorFn, HttpErrorResponse } from '@angular/common/http';
import { inject } from '@angular/core';
import { catchError, throwError } from 'rxjs';
import { AuthService } from './auth.service';

export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const auth = inject(AuthService);
  const token = auth.accessToken(); // stored in memory Signal (NOT localStorage!)

  const authReq = token
    ? req.clone({ setHeaders: { Authorization: `Bearer ${token}` } })
    : req;

  return next(authReq).pipe(
    catchError((err: HttpErrorResponse) => {
      // Production: coordinate single-flight /auth/refresh on 401 (see coding-practice/angular/!)
      if (err.status === 401) {
        auth.handleUnauthorized();
      }
      return throwError(() => err);
    }),
  );
};
```
- **Provide in `app.config.ts`:** `provideHttpClient(withFetch(), withInterceptors([authInterceptor]))`.
- **Error contract:** Map Spring Boot RFC 7807 `ProblemDetail` (`err.error?.detail`, `err.error?.errors`) to friendly field/banner messages — never dump raw stack traces or JSON!
