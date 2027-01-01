# JWT: Access Tokens, Refresh Rotation, Validation & Revocation

![JWT Login, Refresh Rotation & Revocation](../assets/spring/jwt-auth-refresh-flow.svg)

---

## 1. JWT Structure (Signed, NOT Encrypted!)
`header.payload.signature` (Base64URL-encoded!)
- **Header:** `alg` (`RS256`/`ES256` asymmetric preferred for microservices, or strong `HS256` 256-bit+ secret for monoliths), `typ: "JWT"`.
- **Payload (Claims):** `sub`, `iss`, `aud`, `iat`, `exp`, `jti` (unique ID), `roles`/scopes.
- **CRITICAL:** Anyone can Base64-decode a JWT payload! **Never put passwords, PII, SSNs, or secrets inside JWT claims.**

## 2. Mandatory Validation Checklist
Always verify ALL of these on every request:
1. Cryptographic signature using pinned algorithm (reject `"alg": "none"` & prevent HS/RS algorithm confusion!).
2. `exp` (expiration) + small clock skew tolerance (e.g., 30s).
3. `iss` (issuer) and `aud` (audience).
4. Optional `jti` revocation check (Redis denylist) for high-security logout/compromise scenarios.

## 3. Refresh Token Rotation & Reuse Detection (Production Pattern)
- **Access token:** Short-lived (**5–15 min**), kept in **Angular memory** (never `localStorage`!).
- **Refresh token:** Random opaque high-entropy string (e.g., 256-bit CSPRNG), sent in **`HttpOnly; Secure; SameSite=Strict/Lax; Path=/api/v1/auth/refresh`** cookie. Store **only its SHA-256 hash** in PostgreSQL (`refresh_tokens` table with `family_id`, `expires_at`, `revoked_at`).
- **On refresh:** Mark old token used, issue **new access JWT + new refresh token** inside the same `family_id`.
- **If an already-used refresh token is presented again** → possible token theft! **Immediately revoke the entire `family_id`**, forcing re-login on both attacker and victim devices!
