# Spring Interview Guide

## Explain Spring IoC

Spring owns object construction and dependency resolution through the IoC container. Beans are registered by configuration or component scanning. Constructor injection keeps required dependencies explicit.

```java
@Service
class InvoiceService {
    private final InvoiceRepository repository;

    InvoiceService(InvoiceRepository repository) {
        this.repository = repository;
    }
}
```

The container resolves the repository when creating the service; a unit test can inject a fake or mock without starting Spring.

## Bean Lifecycle

The context loads definitions, instantiates beans, applies dependency injection and post-processors, invokes initialization callbacks, uses beans, and executes destruction callbacks.

## Proxies

Spring transaction, security, and caching behavior is commonly implemented through proxies. Self-invocation bypasses proxy advice, and final methods or private calls may not receive proxy interception.

## JPA N+1

N+1 occurs when one query loads N parents and N additional queries load their association. Fix by join fetch, entity graph, batch fetch, or projection, and verify the generated SQL.

## Transaction Boundaries

A transaction should cover one database unit of work. External I/O should generally occur outside or after commit. Use propagation deliberately and test rollback behavior.

```java
@Transactional
public void rename(long id, String newName) {
    Invoice invoice = repository.findById(id)
        .orElseThrow(InvoiceNotFoundException::new);
    invoice.rename(newName);
}
```

If `invoice` is managed, JPA dirty checking can persist the changed state at flush. No explicit `save` is required for a managed entity in the active transaction.

## Security Filter Chain

Describe `SecurityContext`, authentication manager/providers, authentication filters, authorization managers, and unauthenticated/unauthorized outcomes.

An authorization check should include resource scope, not only a role:

```java
@PreAuthorize("hasAuthority('INVOICE_READ') "
    + "and @invoiceAccess.canRead(#id, authentication)")
public InvoiceView find(long id) {
    return service.findView(id);
}
```

Test both an allowed ID and an ID owned by another tenant/user.
