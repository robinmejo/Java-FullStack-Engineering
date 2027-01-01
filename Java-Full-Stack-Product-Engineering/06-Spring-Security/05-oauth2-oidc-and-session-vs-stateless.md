# Session vs. Stateless Auth, OAuth 2.0 & OpenID Connect (OIDC)

## 1. Session-Based vs. Stateless JWT
| Criterion | Server-Side Session (Redis/Cookie) | Stateless JWT + Refresh Cookie |
|---|---|---|
| Instant revocation | Trivial (delete session in Redis) | Harder for access JWT (keep TTL 5–15 min or check `jti` denylist) |
| Server lookup per request | Yes (tiny ~1ms Redis hit) | No (CPU signature check only) |
| Best for | Traditional web apps, **BFF (Backend-for-Frontend)** pattern | Mobile apps, APIs, microservices |
| CSRF protection | **Required** (with cookie sessions) | Required on **cookie-backed refresh endpoint**! |

## 2. OAuth 2.0 vs. OpenID Connect (OIDC)
- **OAuth 2.0** = **Delegated Authorization** (grants an `access_token` to call a Resource Server on a user's behalf).
- **OIDC** = **Authentication layer on top of OAuth 2.0** (adds `id_token` JWT proving *who* signed in + `/userinfo` endpoint).
- **Modern flow for Angular SPAs:** **Authorization Code Flow + PKCE** (`code_verifier` → SHA-256 `code_challenge`) — **NEVER use the deprecated Implicit Flow** (`response_type=token`)!
- **Spring Security roles:**
  - **Resource Server:** `spring-boot-starter-oauth2-resource-server` validates incoming JWTs against the Authorization Server's **JWKS** public-key endpoint (supports seamless key rotation!).
  - **Authorization Server:** Keycloak, Auth0, Cognito, Okta, or Spring Authorization Server (prefer battle-tested IdPs over hand-rolling OAuth servers!).
