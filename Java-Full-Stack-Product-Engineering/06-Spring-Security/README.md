# Spring Security

## Learning Objectives

- Explain authentication and authorization.
- Trace requests through the security filter chain.
- Implement JWT and OAuth2 boundaries.
- Configure RBAC, method security, CORS, CSRF, and API controls.

## Authentication vs Authorization

Authentication establishes identity. Authorization determines whether that identity may perform an action or access a resource.

## Filter Chain

![Spring Security request processing flow](../assets/spring/spring-security-filter-chain.svg)

*Figure: Request processing through Spring Security.*

```text
request -> security filters -> authentication
-> SecurityContext -> authorization filters
-> dispatcher/controller -> response
```

Common components include authentication filter, `AuthenticationManager`, provider, `SecurityContext`, and authorization manager.

## Resource-Server Configuration Example

This example assumes Spring Security 6+, an OAuth2 resource-server dependency, and bearer-token-only stateless API authentication. It is not suitable unchanged for cookie/session authentication.

```java
@Bean
SecurityFilterChain apiSecurity(HttpSecurity http) throws Exception {
    return http
        .csrf(csrf -> csrf.disable())
        .sessionManagement(session -> session
            .sessionCreationPolicy(SessionCreationPolicy.STATELESS))
        .authorizeHttpRequests(authorize -> authorize
            .requestMatchers("/actuator/health").permitAll()
            .requestMatchers(HttpMethod.GET, "/api/v1/employees/**")
                .hasAuthority("SCOPE_employee.read")
            .anyRequest().authenticated())
        .oauth2ResourceServer(resourceServer ->
            resourceServer.jwt(Customizer.withDefaults()))
        .build();
}
```

`csrf` is disabled here only because the API is configured to authenticate with explicit bearer headers rather than ambient browser cookies. The decoder must validate trusted issuer and audience, and the server must still check resource ownership/tenant access. Configure the trusted issuer from externalized, non-secret configuration.

## Stateless JWT Architecture

```text
login -> validate credentials -> issue short-lived access token
request -> bearer token -> validate signature/issuer/expiry
-> load authorities -> authorize
```

JWT validation must check signature or cryptographic verification, issuer, audience, expiration, and required claims. Revocation of access tokens requires a strategy such as short lifetime, deny list, key rotation, or session-based state.

## Password Storage

Store a password with a strong adaptive hash such as BCrypt or Argon2. Never store plaintext or a plain SHA hash as a password credential.

## Authorization

Use role or authority checks for coarse boundaries and resource-based checks for ownership or tenant data. Example:

```java
@PreAuthorize("hasAuthority('EMPLOYEE_READ') "
    + "and @employeeAccess.canRead(#id, authentication)")
EmployeeResponse get(String id);
```

## CORS and CSRF

CORS controls browser cross-origin read/write behavior. CSRF protection is relevant to cookie-authenticated state-changing requests; a pure bearer-token API may configure stateless CSRF differently, but this must be reviewed as a security boundary.

## Threat Checklist

- Broken object-level authorization
- Missing tenant filtering
- Long-lived JWT
- Sensitive data in logs
- Permissive CORS
- Weak password validation
- Overbroad method authorities
- Unprotected actuator endpoints
