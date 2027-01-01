# Application Security Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **#1 API risk** | A01 Broken Access Control / IDOR — enforce ownership/tenant in SQL. |
| **Passwords** | Argon2id or BCrypt (10–12). Never plain SHA-256 / AES. |
| **Webhooks** | HMAC-SHA256 + timestamp window + `MessageDigest.isEqual` constant-time check. |
| **SSRF** | Allowlist domains, block private/link-local/IMDS (`169.254.169.254`), enforce IMDSv2. |

- **Deep Dive Reference:** [Open Full Domain Guide](../15-Security/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
