# Full-Stack Architecture

## Learning Objectives

- Trace a browser request from Angular through Spring and the database.
- Design API contracts, DTOs, authentication, validation, and errors.
- Integrate pagination, uploads, CORS, testing, deployment, and troubleshooting.

## End-to-End Request

![Angular to database request flow](../assets/system-design/full-stack-request-flow.svg)

*Figure: Browser request lifecycle across Angular, Spring, JPA, and the database.*

```text
Angular component/service
-> HTTP interceptor
-> REST API
-> security filter and authorization
-> controller DTO validation
-> service and transaction
-> JPA repository
-> SQL and database
-> entity/DTO mapping
-> JSON response
-> Angular state/template
```

## API Contract

Use DTOs at controller boundaries. Do not expose persistence entities directly. Define status codes, validation messages, pagination metadata, sort fields, and error shape.

Angular service:

```typescript
listEmployees(page: number, size: number): Observable<Page<Employee>> {
  return this.http.get<Page<Employee>>('/api/v1/employees', {
    params: { page, size }
  });
}
```

The service owns the HTTP contract; the component subscribes or uses the `async` pipe. The server must enforce a maximum page size even if the UI sends a smaller value.

Spring request DTO:

```java
public record CreateEmployeeRequest(
    @NotBlank @Size(max = 30) String employeeNumber,
    @NotBlank @Size(max = 100) String name) {}
```

With `@Valid @RequestBody`, bean validation rejects invalid fields before the service runs. The UI may repeat these checks for usability, but the backend is authoritative.

Example error response:

```json
{
  "timestamp": "2027-01-01T12:42:48Z",
  "status": 409,
  "code": "EMPLOYEE_ALREADY_EXISTS",
  "message": "An employee already exists for this employee number.",
  "correlationId": "6a2c..."
}
```

## Authentication Flow

For a browser application, consider backend-for-frontend or secure cookie/session patterns and OAuth2/OIDC as appropriate. A JWT in JavaScript storage increases token-theft impact. The chosen flow must address CSRF, XSS, refresh, logout, revocation, and CORS.

## Production Troubleshooting

Correlate:

- frontend request ID;
- backend access log;
- application log;
- security event;
- database trace;
- downstream trace;
- deployed revision.

## Exercises

1. Add employee pagination and sorting.
2. Trace an unauthorized request.
3. Add file upload with size and content validation.
4. Implement a contract test for one API.
