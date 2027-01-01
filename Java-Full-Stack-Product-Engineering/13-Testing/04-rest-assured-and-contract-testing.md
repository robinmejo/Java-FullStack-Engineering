# REST Assured & Contract Testing

- **REST Assured:** Readable fluent DSL verifying live HTTP APIs (status, JSON path, headers, cookies, auth flows) against staging or Testcontainers random port.
```java
given()
    .contentType(ContentType.JSON)
    .body(Map.of("email", "bad", "fullName", ""))
.when()
    .post("/api/v1/employees")
.then()
    .statusCode(400)
    .body("errors.email", notNullValue());
```
- **Contract Testing (Consumer-Driven — Pact / Spring Cloud Contract / OpenAPI diff):** Catches breaking field renames/removals between Angular/OrderService and EmployeeService **in milliseconds during CI**, instead of exploding inside fragile shared staging E2E environments!
