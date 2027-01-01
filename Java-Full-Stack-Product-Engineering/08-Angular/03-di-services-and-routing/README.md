# Services, Hierarchical DI, Routing, Functional Guards & Lazy Loading

![Angular Hierarchical DI](../../assets/angular/di-injector-hierarchy.svg)

![Angular Routing and Lazy Guards](../../assets/angular/routing-lazy-loading-guards.svg)

---

## 1. Hierarchical Dependency Injection
- **`providedIn: 'root'`:** App-wide tree-shakable singleton (default for API services, auth store).
- **Route/Component `providers: [...]`:** Scoped instance created per lazy route or component subtree (e.g., complex multi-step wizard draft state destroyed automatically when leaving the route!).
- **Modern `inject()` function:** Cleaner than constructor boilerplate, works seamlessly in functional guards and HTTP interceptors.

## 2. Lazy Loading & Functional Route Guards (`app.routes.ts`)
```typescript
import { inject } from '@angular/core';
import { CanActivateFn, Router, Routes } from '@angular/router';
import { AuthService } from './core/auth.service';

export const authGuard: CanActivateFn = () => {
  const auth = inject(AuthService);
  const router = inject(Router);
  return auth.isAuthenticated() ? true : router.createUrlTree(['/login']);
};

export const roleGuard = (allowed: ReadonlyArray<string>): CanActivateFn => () => {
  const auth = inject(AuthService);
  const router = inject(Router);
  return auth.hasAnyRole(allowed) ? true : router.createUrlTree(['/forbidden']);
};

export const routes: Routes = [
  {
    path: 'login',
    loadComponent: () => import('./features/auth/login.component').then(m => m.LoginComponent),
  },
  {
    path: 'employees',
    canActivate: [authGuard, roleGuard(['ADMIN', 'HR'])],
    loadComponent: () =>
      import('./features/employees/employee-list.component').then(m => m.EmployeeListComponent),
  },
  { path: '', redirectTo: 'employees', pathMatch: 'full' },
  { path: '**', redirectTo: 'employees' },
];
```
- **`canMatch` vs. `canActivate`:** Use `canMatch` when unauthorized users shouldn't even **download** the lazy JS feature bundle!
- **Security reminder:** Guards protect UX only — **Spring Security MUST enforce every rule server-side!**
