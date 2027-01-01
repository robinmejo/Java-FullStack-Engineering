# Spring Boot Test, `MockMvc` & Testcontainers (Real PostgreSQL!)

## Pick the Narrowest Slice First (Fast CI!)
- **`@WebMvcTest(EmployeeController.class)`:** Web layer only — routing, `@Valid`, JSON serialization, `ProblemDetail`, Security filters (`MockMvc`).
- **`@DataJpaTest` + Testcontainers PostgreSQL:** **Never trust H2 to test PostgreSQL!** H2 ignores PG partial unique indexes, `JSONB`, `FOR UPDATE SKIP LOCKED`, `ON CONFLICT`, and PG-specific SQL!
- **`@SpringBootTest` + Testcontainers:** Full context smoke + critical end-to-end transaction/security/concurrency flows.

```java
// Illustrative Testcontainers PG 16 pattern (Spring Boot 3.1+ @ServiceConnection):
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@Testcontainers
class EmployeeApiIT {
    @Container
    @ServiceConnection
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16-alpine");

    @Autowired MockMvc mockMvc; // (with @AutoConfigureMockMvc)

    @Test
    void unauthenticatedListReturns401() throws Exception {
        mockMvc.perform(get("/api/v1/employees"))
               .andExpect(status().isUnauthorized());
    }
}
```
