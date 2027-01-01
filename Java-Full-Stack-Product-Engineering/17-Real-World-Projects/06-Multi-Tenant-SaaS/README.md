# SaaS Multi-Tenant Application

## Scope

Tenant registration, authentication, authorization, subscriptions, usage tracking, billing concepts, tenant admin, monitoring, and isolation.

## Isolation Strategies

Compare:

- Shared database and tenant discriminator
- Schema per tenant
- Database per tenant

Selection depends on scale, data governance, migration, cost, and noisy-neighbor isolation.

## Technical Slice: Tenant-Scoped Query

```java
Page<Project> findByTenantIdAndArchivedFalse(
    TenantId tenantId, Pageable pageable);
```

Pass the tenant from authenticated server-side context, not from a caller-controlled query parameter. Include the tenant predicate in reads and writes, and consider composite indexes such as `(tenant_id, id)` for actual access patterns. Add cross-tenant tests for lookup, update, delete, and background jobs; one missed query can break isolation.

## Mandatory Controls

- Tenant derived from authenticated context
- Default tenant filter on every tenant-owned query
- Cross-tenant test matrix
- Idempotent subscription transitions
- Usage limits and quota handling
- Tenant and super-admin separation
- Audit and billing reconciliation
