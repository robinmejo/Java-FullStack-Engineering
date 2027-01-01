# Angular Services and Dependency Injection

## Service

Services encapsulate shared operations such as HTTP access, domain transformations, and cross-component state.

```typescript
@Injectable({ providedIn: 'root' })
export class EmployeeService {
  constructor(private readonly http: HttpClient) {}

  list(): Observable<Employee[]> {
    return this.http.get<Employee[]>('/api/v1/employees');
  }
}
```

The generic response type is a compile-time assertion, not runtime validation of server JSON.

## Provider Scope

Root providers are application-wide. Component providers create a scoped instance. Choose scope intentionally because it affects state sharing and lifetime.

## Testing

Use `HttpTestingController` to assert request method, URL, body, response mapping, and error behavior. Verify no outstanding requests after the test.

## Exercises

1. Implement a typed service for paginated employees.
2. Provide a component-scoped wizard state service.
3. Test success and HTTP failure.
