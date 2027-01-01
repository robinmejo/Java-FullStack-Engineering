# Angular Routing

## Routes

Routes map URL paths to components and can load feature code lazily. Route configuration should keep URLs stable and encode navigable state where appropriate.

## Guards

Guards control navigation UX, not backend security. The server must independently authorize every protected operation.

## Lazy Loading

Lazy loading reduces initial JavaScript work by loading route features on demand. It can improve startup but adds network requests and should be measured.

```typescript
export const routes: Routes = [
  {
    path: 'employees',
    loadComponent: () => import('./employee-list.component')
      .then(module => module.EmployeeListComponent)
  },
  {
    path: 'employees/:id',
    loadComponent: () => import('./employee-detail.component')
      .then(module => module.EmployeeDetailComponent)
  },
  { path: '', pathMatch: 'full', redirectTo: 'employees' }
];
```

The dynamic import lets the build split the employee feature into a separate chunk. Use `RouterLink` for navigation and `ActivatedRoute` to read the ID. Confirm the exact component setup and routing APIs against the installed Angular version.

## Parameters and Resolvers

Path parameters identify resources; query parameters often encode filters, sorting, and pagination. Resolvers may load required data before activation but can delay navigation.

An authentication guard can redirect for usability, but the backend must still authorize every request:

```typescript
export const signedInGuard: CanActivateFn = () => {
  const auth = inject(AuthService);
  const router = inject(Router);
  return auth.isSignedIn() ? true : router.parseUrl('/login');
};
```

The guard assumes `isSignedIn()` is synchronous. If authentication restoration is asynchronous, return an `Observable` or `Promise` of the guard result.

## Exercises

1. Add a lazy admin route.
2. Preserve search and page state in query parameters.
3. Add an authentication-aware navigation guard.
4. Test unknown route and redirect behavior.
