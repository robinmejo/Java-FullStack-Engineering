# Spring, Boot, Security, REST & JPA/Hibernate Interviews

### Q1. Why did `@Transactional(REQUIRES_NEW)` silently fail when called from another method in the same `@Service`?
- **What the interviewer evaluates:** Understanding Spring AOP proxy mechanics.
- **Fundamental explanation:** Spring wraps beans in CGLIB/JDK proxies; advice executes only when calls enter **through the proxy**.
- **Detailed answer:** Calling `this.innerMethod()` jumps directly into the target instance, bypassing `TransactionInterceptor` completely!
- **Practical example:** Extract `innerMethod()` into a separate `AuditLogService` bean injected via constructor.
- **Follow-up questions:** Why do `private`/`final` methods also ignore `@Transactional`? Why doesn't `@Transactional` roll back checked exceptions by default?
- **Common answer mistakes:** Adding `@EnableAspectJAutoProxy` randomly or blaming Hibernate.
- **SDE-2-level discussion:** Discuss the hidden HikariCP **2-connection deadlock risk** of `REQUIRES_NEW` under pool saturation and compare with Transactional Outbox.

### Q2. How do you detect and fix the Hibernate N+1 query problem in a paginated REST API?
- **What the interviewer evaluates:** Production ORM competence.
- **Fundamental explanation:** Lazy `@ManyToOne`/`@OneToMany` associations trigger 1 parent query + N extra child queries inside loops/mappers.
- **Detailed answer:** For read APIs with pagination, prefer a **JPQL DTO Projection** (`SELECT new ...`) or `@EntityGraph` on to-one relations — never `JOIN FETCH` on a `@OneToMany` collection with `Pageable` (loads whole table into memory!).
- **Practical example:** Assert exact SQL statement count in Testcontainers integration tests and disable `spring.jpa.open-in-view=false`!
- **Follow-up questions:** Difference between L1 and L2 cache? Why does `GenerationType.IDENTITY` disable Hibernate JDBC insert batching?
- **Common answer mistakes:** Setting every relationship to `FetchType.EAGER` (causes massive Cartesian joins & worse performance!).
- **SDE-2-level discussion:** Explain OSIV masking N+1 bugs while holding pooled connections open through Jackson JSON serialization.

### Q3. How do you design secure JWT authentication with logout/revocation in an Angular + Spring Boot app?
- **What the interviewer evaluates:** End-to-end AppSec maturity.
- **Fundamental explanation:** JWTs are signed stateless tokens — once issued, they stay valid until `exp` unless rotated/revoked.
- **Detailed answer:** Use **short-lived Access JWT (5–15 min)** kept in Angular memory (Signal) + **opaque rotating Refresh Token** in `HttpOnly; Secure; SameSite` cookie whose SHA-256 hash lives in PostgreSQL (`family_id` reuse detection!).
- **Practical example:** On `401`, Angular's single-flight interceptor calls `/auth/refresh` once, queuing parallel requests.
- **Follow-up questions:** Why not store JWTs in `localStorage`? How do you protect `/auth/refresh` from CSRF? OAuth2 Authorization Code + PKCE?
- **Common answer mistakes:** Saying 'Just put a 7-day JWT in localStorage and delete it on logout.'
- **SDE-2-level discussion:** Address compromised-token revocation (`jti` Redis denylist for high-security domains), JWKS key rotation (`kid`), and IDOR enforcement inside SQL queries.
