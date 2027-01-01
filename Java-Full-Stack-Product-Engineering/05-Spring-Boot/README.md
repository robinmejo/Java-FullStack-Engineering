# Spring Boot

## Learning Objectives

- Build REST APIs with validation and error handling.
- Configure persistence with Spring Data JPA and Hibernate.
- Understand transactions and persistence-context behavior.
- Expose health, metrics, logs, and configuration safely.

## REST Example

```java
@RestController
@RequestMapping("/api/v1/employees")
@Validated
public class EmployeeController {
    private final EmployeeService service;

    public EmployeeController(EmployeeService service) {
        this.service = service;
    }

    @GetMapping("/{id}")
    public EmployeeResponse get(@PathVariable String id) {
        return service.findById(id);
    }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public EmployeeResponse create(
            @Valid @RequestBody CreateEmployeeRequest request) {
        return service.create(request);
    }
}
```

## Request Lifecycle

```text
HTTP request -> filters -> DispatcherServlet -> argument resolution
-> validation -> controller -> service -> repository -> database
-> response mapping -> exception handling -> HTTP response
```

## JPA

An entity has states: transient, managed, detached, and removed. A managed entity is associated with a persistence context. Changes may be automatically detected at transaction flush, while lazy associations can fail outside an open persistence context.

### N+1 Example

Loading 100 orders and accessing `order.customer` separately can produce 101 queries. Solutions include join fetch, entity graphs, projections, or explicit batch fetching where appropriate.

For a paginated screen that only needs a few fields, project directly into a DTO:

```java
public record OrderSummary(Long id, String customerName, BigDecimal total) {}

public interface OrderRepository extends JpaRepository<Order, Long> {
    @Query("""
        select new com.example.orders.OrderSummary(
            o.id, c.name, o.total)
        from Order o join o.customer c
        where o.status = :status
        """)
    Page<OrderSummary> findSummaries(
        @Param("status") OrderStatus status,
        Pageable pageable);
}
```

This selects the data the view needs without initializing every entity association. The DTO package name must match the actual project; inspect generated SQL and count queries when paging.

## Transactions

`@Transactional` is proxy-driven by default. The transaction begins before the proxied method and commits or rolls back afterward. Self-invocation bypasses the proxy and can skip transactional configuration.

| Propagation | Behavior |
|---|---|
| REQUIRED | Join existing or create |
| REQUIRES_NEW | Suspend existing and create new |
| SUPPORTS | Join existing but no transaction if none |
| MANDATORY | Require existing |

Use transactions around a unit of work, not an entire controller or external I/O call.

```java
@Service
class EmployeeService {
    private final EmployeeRepository repository;

    @Transactional
    public EmployeeResponse create(CreateEmployeeRequest request) {
        Employee employee = Employee.create(
            request.employeeNumber(), request.name());
        Employee saved = repository.save(employee);
        return EmployeeResponse.from(saved);
    }
}
```

The transaction covers the database unit of work. Mapping the saved entity to a response inside the transaction avoids leaking a lazy entity to the web layer; avoid calling a slow remote provider from this method.

## Production Concerns

- Configure a bounded connection pool.
- Return stable API errors without exposing internals.
- Protect health endpoints.
- Add correlation IDs.
- Configure graceful shutdown.
- Paginate unbounded collections.
- Test database and HTTP behavior with Testcontainers or mocks as appropriate.
