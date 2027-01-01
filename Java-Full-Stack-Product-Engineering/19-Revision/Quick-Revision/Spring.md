# Spring Quick Revision

## IoC

The container creates and wires beans. Constructor injection makes dependencies explicit.

## Lifecycle

Definition -> instantiation -> injection -> post-processors -> initialization -> use -> destruction.

## Transaction

`@Transactional` is proxy-driven. A self-call may bypass transaction behavior.

```java
@Transactional
public void updateName(long id, String name) {
    Employee employee = repository.findById(id)
        .orElseThrow(EmployeeNotFoundException::new);
    employee.rename(name);
}
```

The managed entity's dirty state is flushed with the transaction. Keep remote network calls outside this transaction where practical.

## JPA

Managed entities belong to a persistence context. Lazy loading requires a context and transaction. Fetch joins and projections reduce N+1 risk.

```java
@Query("select new com.example.EmployeeView(e.id, e.name) "
     + "from Employee e where e.active = true")
List<EmployeeView> findActiveViews();
```

A projection avoids loading entity fields and associations the caller does not need.

## Security

Authentication proves identity. Authorization decides access. Security filters apply identity and authorization to requests.
