# JPA & Hibernate 6 Internals: Lifecycle, Relationships, Caching, Dirty Checking & N+1

![JPA / Hibernate Entity Lifecycle](../../assets/spring/jpa-entity-lifecycle.svg)

---

## 1. JPA vs. Hibernate
- **JPA (`jakarta.persistence.*`):** Standard Java **specification** (annotations, `EntityManager`, JPQL).
- **Hibernate:** Leading **implementation** (dirty checking, L1/L2 cache, dialect SQL generation, batching, bytecode enhancement). Spring Data JPA sits cleanly on top removing repository boilerplate.

## 2. Entity Relationships, Fetch & Cascade Defaults (Memorize!)

| Relationship | Default Fetch | Recommended Fetch | Cascade Warning |
|---|---|---|---|
| `@ManyToOne` | `EAGER` ⚠️ | **Override to `LAZY`!** | Never `CascadeType.REMOVE` on parent! |
| `@OneToOne` | `EAGER` ⚠️ | `LAZY` (owning side) | OK if strictly owned |
| `@OneToMany` | `LAZY` | `LAZY` | Only `ALL`/`orphanRemoval` for true composition |
| `@ManyToMany` | `LAZY` | Prefer **explicit junction `@Entity`** (extra cols!) | **Never `CascadeType.REMOVE`!** (Deletes shared tags/roles!) |

## 3. Persistence Context, L1 Cache, L2 Cache & Dirty Checking
- **L1 Cache (Persistence Context):** Scoped per transaction/`EntityManager`. Always enabled. Calling `findById(1L)` twice inside one tx returns the **exact same Java object** with only 1 SQL `SELECT`.
- **Dirty Checking:** When loading a managed entity, Hibernate stores a snapshot. On flush/commit, it compares current fields against the snapshot and automatically emits `UPDATE` for changed rows — no explicit `save()` call required (though calling `save()` is harmless & explicit).
- **L2 Cache (Optional — e.g., Ehcache/Redis):** Shared across transactions for **rarely-changing read-heavy reference data** (countries, config codes). High invalidation risk if external apps/SQL touch the same tables!

## 4. The N+1 Query Problem — Diagnosis & 4 Clean Fixes
Fetching 50 `Employee`s (1 query) and accessing `e.getDepartment().getName()` inside a loop triggers **50 extra `SELECT`s** = **51 queries**!

| Fix | When to Use | Caveat |
|---|---|---|
| **1. DTO Projection** (`SELECT new ...EmployeeResponse(...)`) | **Default for read/list APIs!** | Zero entity overhead, exact columns selected, pagination-safe! |
| **2. `JOIN FETCH` (JPQL)** | Need full managed entity graph | Never combine with `Pageable` on a **collection** (`@OneToMany`) — Hibernate loads ALL rows into memory (`HHH90003004`)! |
| **3. `@EntityGraph`** | Declarative alternative to `JOIN FETCH` | Same collection-pagination warning |
| **4. `@BatchSize(size = 50)`** | Fallback for lazy loading collections | Turns 50 queries into 1 `WHERE id IN (?, ?, ...)` query |

## 5. JPQL vs. Criteria API vs. Native SQL & Batching
- **JPQL:** Entity-oriented, portable across DBs.
- **Criteria API / Spring Data `Specification`:** Safe dynamic filter queries (search screens with optional filters).
- **Native SQL:** When you need PostgreSQL-specific power (`WITH RECURSIVE`, `JSONB`, window functions, `FOR UPDATE SKIP LOCKED`, `ON CONFLICT`).
- **Batch Inserts:** Set `spring.jpa.properties.hibernate.jdbc.batch_size=50` + `order_inserts=true`. **Note:** `GenerationType.IDENTITY` **disables Hibernate JDBC insert batching!** Use `GenerationType.SEQUENCE` with `allocationSize = 50` in PostgreSQL for fast bulk inserts!
