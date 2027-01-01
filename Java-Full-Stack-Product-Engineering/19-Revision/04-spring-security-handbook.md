# Spring Security 6 Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **`401` vs `403`** | Unauthenticated vs authenticated-but-forbidden. |
| **`hasRole` vs `hasAuthority`** | `hasRole('ADMIN')` checks `ROLE_ADMIN`; `hasAuthority` matches exact string. |
| **JWT + Refresh** | Short access JWT in memory + opaque rotating refresh token in `HttpOnly; Secure; SameSite` cookie (SHA-256 hashed in DB!). |
| **OAuth2 SPA flow** | Authorization Code + **PKCE** (never Implicit Flow!). |
| **IDOR defense** | Verify owner / `tenant_id` inside SQL query — role checks alone are NOT enough! |

- **Deep Dive Reference:** [Open Full Domain Guide](../06-Spring-Security/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
