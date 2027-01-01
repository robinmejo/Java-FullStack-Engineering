# Angular Performance, Security & Testing

## 1. Performance Checklist
- **Lazy-load every feature route** (`loadComponent` / `loadChildren`) + inspect bundle size with `ng build`.
- **Use `@for (...; track item.id)`** — never `track $index` for reorderable/filterable lists!
- **`@defer (on viewport)`** (Angular 17+) for heavy charts/editors below the fold.
- **`ChangeDetectionStrategy.OnPush` + Signals** — zero heavy functions inside HTML templates!
- **Pagination / virtual scrolling (`@angular/cdk/scrolling`)** — never render 10,000 DOM rows at once!
- **`NgOptimizedImage` (`ngSrc`)** for lazy loading, LCP priority, and preventing layout shift.

## 2. Angular Security Essentials
- **XSS:** Angular **auto-escapes** `{{ expr }}` and sanitizes `[innerHTML]`. **Flag every `bypassSecurityTrustHtml/Url/Script` in PR reviews** as high risk!
- **Tokens:** Keep short-lived access JWT in **memory** (Signal); store refresh token in **`HttpOnly; Secure; SameSite` cookie** — never `localStorage`.
- **Authorization:** Route guards and `*ngIf` / `@if` role checks are **UX only** — Spring Security enforces real access control!
- **Open redirects & SSRF:** Validate any `?returnUrl=` parameter starts with `/` (not `https://evil.com`).
- **CSP & Dependencies:** Ship strict `Content-Security-Policy` headers and run `npm audit` / Dependabot in CI.

## 3. Angular Unit Testing (Component + Service)
```typescript
import { TestBed } from '@angular/core/testing';
import { provideHttpClient } from '@angular/common/http';
import { HttpTestingController, provideHttpClientTesting } from '@angular/common/http/testing';
import { EmployeeApiService } from './employee-api.service';

describe('EmployeeApiService', () => {
  it('fetches employee list via GET', () => {
    TestBed.configureTestingModule({
      providers: [EmployeeApiService, provideHttpClient(), provideHttpClientTesting()],
    });
    const service = TestBed.inject(EmployeeApiService);
    const httpMock = TestBed.inject(HttpTestingController);

    let resultCount = 0;
    service.list().subscribe(res => (resultCount = res.content.length));

    const req = httpMock.expectOne('/api/v1/employees?page=0&size=20');
    expect(req.request.method).toBe('GET');
    req.flush({ content: [{ id: 1, fullName: 'Arun' }], totalElements: 1 });

    expect(resultCount).toBe(1);
    httpMock.verify();
  });
});
```
*(Illustrative test pattern — test frameworks vary: Jasmine/Karma legacy vs. Jest/Vitest modern Angular setups; verify against your workspace `package.json`.)*
