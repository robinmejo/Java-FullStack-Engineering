# SSRF, Broken Access Control, Misconfiguration & Dependency Hygiene

- **SSRF Defense:** Resolve DNS, reject loopback (`127.0.0.0/8`), RFC1918 private ranges, and cloud metadata (`169.254.169.254`), disable HTTP redirects to internal hosts, and enforce **AWS IMDSv2**.
- **IDOR / Tenant Leak Defense:** Never rely on sequential integer IDs alone as "secrecy" — check `tenant_id` & owner explicitly in **every** endpoint + write negative integration tests!
- **Dependency Hygiene:** Lockfiles committed, automated CVE scanning in CI, rapid patching policy for Critical/High CVEs.
