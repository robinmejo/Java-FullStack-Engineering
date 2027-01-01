# Cryptography, Hashing, Encryption, TLS & Secrets

![OAuth 2.0 PKCE Sequence](../assets/security/oauth2-pkce-sequence.svg)

- **Password Hashing (One-Way + Slow + Salted):** **Argon2id** (preferred) or **BCrypt (cost 10–12)**.
- **Message Integrity / Webhooks:** **HMAC-SHA256** verified with **constant-time comparison** (`MessageDigest.isEqual`) + timestamp replay window!
- **Encryption at Rest:** **AES-256-GCM** (authenticated encryption!) managed via KMS envelope encryption — never invent custom crypto or reuse IVs/nonces!
- **In Transit:** TLS 1.3 (or 1.2+ strong ciphers), HSTS, certificate auto-renewal.
- **Secrets:** Never commit `.env`, private keys, or credentials to Git. Use Vault / AWS Secrets Manager + rotation.
