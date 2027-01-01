# Employee Management Platform

## Business Problem

Provide authorized HR and operations users with a reliable platform for employee, department, and role administration.

## Features

- Authentication and JWT or OAuth2 integration
- Employee CRUD and search
- Department management
- Role and permission assignment
- Pagination and sorting
- Validation and audit fields
- Global exception handling

## Architecture

Angular communicates with a Spring Boot REST API. Spring Data JPA persists domain entities in PostgreSQL. Spring Security applies authentication and authority checks.

## Acceptance Criteria

- Users cannot access resources above their authority.
- Employee numbers are unique.
- Invalid requests return a stable error response.
- Pagination is bounded.
- Audit fields record creation and modification.
- Search and CRUD operations have unit and integration tests.

## Implementation Plan

1. Create the employee, department, and role model.
2. Add Flyway or Liquibase migrations.
3. Implement repositories and services.
4. Add controller validation and error mapping.
5. Add authentication and RBAC.
6. Build Angular views and shared API services.
7. Add Docker and CI/CD.

## Technical Slice: Enforce Uniqueness in the Database

```sql
ALTER TABLE employee
    ADD CONSTRAINT uk_employee_number UNIQUE (employee_number);
```

An application-level “does this number exist?” check improves the error message but cannot prevent two concurrent requests from both passing the check. The unique constraint is the final invariant. Catch only the specific persistence conflict at the service/API boundary and map it to a stable `409 Conflict`; do not leak SQL details.

```java
public record CreateEmployeeRequest(
    @NotBlank @Size(max = 30) String employeeNumber,
    @NotBlank @Size(max = 100) String name,
    @NotNull Long departmentId) {}
```

`@Valid` checks request shape before business logic. The service must still verify that the department exists and that the caller may create employees in it.

## Failure Scenarios

- Duplicate employee number
- Missing department
- Unauthorized role assignment
- Database unavailable
- Invalid or expired token

## Interview Explanation

Explain entity relationships, transaction boundaries, N+1 prevention, authorization, API compatibility, testing, deployment, and observability.
