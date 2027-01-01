# Application and Software Security

## Learning Objectives

- Identify OWASP risks in application code.
- Apply authentication, authorization, input, cryptography, and secret controls.
- Threat-model features and remediate vulnerabilities.

## OWASP Security Review

At minimum review broken access control, cryptographic failures, injection, insecure design, security misconfiguration, vulnerable components, authentication failures, integrity failures, logging failures, and SSRF.

## Secure Coding Rules

- Authorize every sensitive object operation.
- Parameterize SQL.
- Validate size, type, format, and business rules.
- Escape output according to its context.
- Use framework-safe APIs.
- Encrypt private data with appropriate key management.
- Never log passwords, tokens, account numbers, or secrets.
- Keep dependencies and images patched.

## SQL Injection

```java
PreparedStatement statement =
    connection.prepareStatement(
        "select * from employee where employee_number = ?");
statement.setString(1, employeeNumber);
```

Never concatenate untrusted values into SQL.

For password storage, delegate to an adaptive encoder instead of implementing a hash:

```java
String encoded = passwordEncoder.encode(rawPassword);
boolean matches = passwordEncoder.matches(
    submittedPassword, encoded);
```

Store only `encoded`; never log either password. During login, use `matches` rather than hashing the submitted password and comparing strings manually, since encoders may use a salt.

## CSRF and CORS

CSRF protects state-changing cookie-authenticated actions. CORS determines browser cross-origin network behavior and must not be confused with server authorization.

## Secrets

Use a secret manager or runtime platform secret. Avoid source control, Docker layers, and logs. Rotate after exposure.

## Threat Modeling

For each feature, identify assets, entry points, trust boundaries, actors, abuse cases, control failures, and mitigations. Rank risk by impact and likelihood.

## Security Testing

Add authorization tests, negative validation tests, dependency scans, secret scans, DAST or authenticated SAST as applicable, and regression tests for fixed vulnerabilities.
