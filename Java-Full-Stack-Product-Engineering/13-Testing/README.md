# Testing and Quality Engineering

## Learning Objectives

- Select unit, integration, contract, E2E, performance, and security tests.
- Use JUnit 5, Mockito, Spring test slices, Testcontainers, and Angular testing tools.
- Debug failed tests and avoid brittle assertions.

## Test Pyramid

Use many isolated unit tests, fewer integration/API tests, and a small set of E2E tests for critical journeys.

## JUnit and Mockito

```java
@Test
void createRejectsDuplicateEmployeeNumber() {
    when(repository.existsByEmployeeNumber("EMP-1"))
        .thenReturn(true);

    assertThrows(DuplicateEmployeeException.class,
        () -> service.create(new CreateEmployeeRequest("EMP-1", "A")));
}
```

Mocks should isolate the subject, not assert implementation trivia. Verify side-effect boundaries only when behavior requires it.

The test has three steps: arrange repository behavior, act through the service, then assert the domain result. A second test should assert the successful create path; add a controller test for HTTP validation rather than trying to prove MVC binding in this unit test.

## Spring Boot Test Slices

- `@WebMvcTest`: controller and MVC behavior.
- `@DataJpaTest`: JPA mapping and repository queries.
- `@SpringBootTest`: application wiring and integration.

Testcontainers can run real databases or broker dependencies. Keep container startup and network usage in appropriately scoped integration suites.

## API Test

Verify status, content type, JSON shape, validation, authorization, and database side effect. Test an invalid request without relying on a mock database to prove validation.

## Angular Tests

Test component behavior and HTTP service mapping separately. Use async utilities supported by the chosen Angular version and verify subscriptions and cancellation where relevant.

## Common Mistakes

- Mocking every dependency.
- Asserting exact SQL text.
- Sharing mutable test fixtures.
- Sleeping instead of synchronization.
- Tests dependent on execution order.
- Coverage without correctness.
