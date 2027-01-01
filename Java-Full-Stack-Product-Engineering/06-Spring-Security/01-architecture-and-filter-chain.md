# Architecture & `SecurityFilterChain`

![Spring Security 6 Filter Chain](../assets/spring/spring-security-filter-chain.svg)

---

## Key Components & Exact Execution Flow
1. **`DelegatingFilterProxy`** (Servlet container hook) delegates to Spring's **`FilterChainProxy`**.
2. **`FilterChainProxy`** matches the request URL against ordered `@Bean SecurityFilterChain` beans.
3. Inside the chain:
   - CORS & security headers filters
   - Your **`JwtAuthenticationFilter` (`OncePerRequestFilter`)** parses `Authorization: Bearer <token>`, verifies signature/issuer/expiration, and populates **`SecurityContextHolder`**.
   - **`ExceptionTranslationFilter`** converts `AuthenticationException` → **`401 Unauthorized`** and `AccessDeniedException` → **`403 Forbidden`** (using custom JSON handlers!).
   - **`AuthorizationFilter`** enforces `.requestMatchers(...)` rules (`deny-by-default` via `.anyRequest().authenticated()`!).
4. After the response finishes, **`SecurityContextHolderFilter`** clears the `ThreadLocal` so pooled threads never leak identity across requests!

- **`401` vs. `403`:** `401 Unauthorized` = *"Who are you?"* (missing/invalid/expired auth). `403 Forbidden` = *"I know who you are, and you're not allowed."*
- **Rule order trap:** `.requestMatchers(...)` evaluates **top-to-bottom, first match wins**! Always put `.anyRequest().authenticated()` **last**.
