# Enterprise & Architectural Patterns (10/10)

![Hexagonal / Clean Architecture](../../assets/patterns/hexagonal-clean-architecture.svg)

| Pattern | Core Idea | Spring / Full-Stack Use | Watch Out For |
|---|---|---|---|
| **Dependency Injection (DI)** | Supply collaborators externally (constructor!) | Spring IoC container, Angular `inject()` | Hidden field injection |
| **Repository** | Collection-like abstraction over persistence | `JpaRepository`, port interfaces | Leaking JPA quirks into domain |
| **Unit of Work** | Track changes and commit atomically together | **Hibernate Persistence Context** + `@Transactional` | Long-running open sessions |
| **Specification** | Composable reusable query predicates | Spring Data `Specification<T>` | Dynamic criteria readability |
| **DTO** | Separate wire/API contract from DB entity | Java `record` DTOs + TS interfaces | Accidental 1:1 boilerplate churn |
| **MVC** | Separate Model, View, Controller | Spring Web MVC (`DispatcherServlet`) | Bloated "Fat Controllers" |
| **Layered Architecture** | Controller → Service → Repository → DB | Classic Spring Boot structure | Anemic domain + DB-driven design |
| **Hexagonal (Ports & Adapters)** | Pure domain core behind port interfaces; adapters on edge | High-value core services (Payments, Banking) | Overkill for tiny throwaway CRUD |
| **Clean Architecture** | Concentric inward dependency rule | Enterprise long-lived systems | Mapping overhead if dogmatic |
| **Domain-Driven Design (DDD)** | Bounded contexts, aggregates, entities, value objects, domain events | Microservices & complex business rules | Wrong aggregate size (contention!) |

> **Pragmatic SDE-2 advice:** Simple CRUD → **Clean Layered Architecture** with DTOs + `@Service` + `JpaRepository`. Complex money/booking domain → **Hexagonal / DDD** with pure domain tests running in milliseconds.
