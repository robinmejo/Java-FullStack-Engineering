# Complete Browser-to-Database Request Flow (Spring Boot)

![Spring Boot Request-to-Database Flow](../assets/spring/spring-mvc-request-flow.svg)

---

## Step-by-Step Trace: `POST /api/v1/employees`

1. **TCP / TLS / HTTP Parse:** Embedded Tomcat (worker thread or Virtual Thread) parses HTTP/1.1 or HTTP/2 request.
2. **Servlet Filters (`OncePerRequestFilter`):**
   - Adds `correlationId` to SLF4J `MDC` (cleared in `finally`!).
   - Evaluates CORS headers & `OPTIONS` preflight.
   - `SecurityFilterChain` verifies JWT signature, expiration, issuer, builds `Authentication`, stores in `SecurityContextHolder`, checks route & role rules.
3. **`DispatcherServlet` (Front Controller):** Matches `POST /api/v1/employees` via `RequestMappingHandlerMapping` to `EmployeeController.create(...)`.
4. **`HandlerInterceptor.preHandle()`:** Runs optional MVC cross-cutting checks.
5. **Deserialization & Bean Validation:** Jackson parses JSON → `CreateEmployeeRequest` record; `@Valid` triggers Jakarta Validation (`@NotBlank`, `@Email`, `@Positive`). Any violation jumps straight to `@RestControllerAdvice` (`400 Bad Request` `ProblemDetail`).
6. **Controller → Service Proxy:** Controller delegates to `EmployeeService$$SpringCGLIB.create(req)`.
7. **`@Transactional` Proxy Opens Transaction:** Borrows PostgreSQL connection from HikariCP (`autoCommit = false`), binds Hibernate `EntityManager`/L1 cache to thread.
8. **Business Rules & Repository Call:** Verifies department exists, checks email uniqueness (backed by DB unique index!), saves entity (`INSERT INTO employees ...`).
9. **Commit & Flush:** Transaction flushes SQL, commits atomically, releases JDBC connection **back to HikariCP pool**.
10. **JSON Response:** Controller maps entity → `EmployeeResponse` record (zero lazy entities exposed!), returns `201 Created` + `Location` header.
11. **Cleanup:** `SecurityContextHolder` cleared, `MDC` cleared, access log + latency histogram emitted to Micrometer.

> **Next Step:** See this exact flow extended all the way to **Angular UI → HTTP Interceptor → Backend → Angular Signals** in Domain 09 (Batch 7).
