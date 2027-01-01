# RBAC, Permissions & Method-Level Security

## 1. Roles vs. Fine-Grained Authorities (Permissions)
- **Role** (coarse group): `ROLE_ADMIN`, `ROLE_HR_MANAGER`, `ROLE_EMPLOYEE`
- **Permission / Authority** (atomic action): `employee:read`, `employee:write`, `payroll:approve`
- **Spring Security naming trap:**
  - `hasRole("ADMIN")` automatically checks for **`ROLE_ADMIN`**!
  - `hasAuthority("ROLE_ADMIN")` or `hasAuthority("employee:write")` checks the **exact string** (no prefix added!).

## 2. Method-Level Security (`@EnableMethodSecurity`)
Always enforce authorization **close to business logic** — never rely solely on hiding buttons in Angular!

```java
@PreAuthorize("hasAuthority('employee:write') or #id == authentication.principal.employeeId")
public EmployeeResponse updateProfile(long id, UpdateProfileRequest req) { ... }
```
- **Defense against IDOR (Broken Object-Level Auth):** Checking `hasRole('EMPLOYEE')` alone does NOT stop Employee #10 from calling `GET /api/v1/payslips/99`! Always verify **ownership or tenant ID** on every single object read/write (prefer scoping the SQL `WHERE` clause: `WHERE id = :id AND tenant_id = :tenantId`!).
- **Spring AOP caveat:** `@PreAuthorize` is proxy-based — same self-invocation trap as `@Transactional`!
