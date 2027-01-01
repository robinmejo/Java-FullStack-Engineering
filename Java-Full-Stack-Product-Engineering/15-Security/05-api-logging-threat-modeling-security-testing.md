# API Security, Logging Security, Threat Modeling & Testing

![Threat Modeling Trust Boundaries](../assets/security/threat-model-trust-boundaries.svg)

- **Logging safety:** Redact `Authorization`, `Cookie`, passwords, OTPs, PANs/cards, and PII; neutralize CRLF (`\r`, `\n`) before plain-text logging (prefer JSON logging!).
- **Threat modeling (15 min per feature):** Draw data flow + trust boundaries → ask **STRIDE** at every boundary crossing → add explicit test for each high-risk threat!
- **Security testing:** Automated negative authorization tests (user A trying user B's ID → `403`/`404`!), SAST (SonarQube/Semgrep), SCA (Trivy/Dependabot), periodic DAST/pentest.
