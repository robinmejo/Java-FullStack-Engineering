# How to Ask Better Questions: Spring Security

## Prompt Examples

- **Request flow:** "Trace this request through the configured Spring Security filter chain. Identify where credentials are parsed, authentication is established, and authorization is enforced."
- **Threat review:** "Review this sanitized security configuration for authentication, object-level authorization, CSRF, CORS, token handling, and actuator exposure. State assumptions and prioritize risks."
- **JWT debugging:** "Given token claims, issuer/audience configuration, clock information, and sanitized logs, explain validation failure possibilities without printing or requesting a live token."
- **Authorization design:** "Ask who may access which resource and tenant before proposing role/authority checks. Include negative tests for IDOR."
- **Secure implementation:** "Give me a hint-first task to implement [security behavior], then review my code for bypasses and test gaps."
- **Interview:** "Quiz me on authentication versus authorization and OAuth2/OIDC; probe browser and API threat boundaries."

Share configuration with credentials, keys, tokens, identifiers, and production endpoints removed. Include framework version and authentication mechanism.
