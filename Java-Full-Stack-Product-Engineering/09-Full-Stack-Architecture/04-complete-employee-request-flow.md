# Complete 10-Stage Full-Stack Flow — Employee Management Feature

![Complete 10-Stage Full-Stack Request Flow](../assets/system-design/full-stack-employee-flow.svg)

*Figure 1: Exact journey of creating/searching an employee across Angular 19, HTTP/JWT, Spring Security 6, Spring Boot 3, JPA/Hibernate, and PostgreSQL 16.*

---

## Stage-by-Stage Code Trace

### Stages 1–3: Angular Component → Angular Service → HTTP Interceptor
```typescript
// Stage 2: Service (typed contract matching Java record DTOs!)
@Injectable({ providedIn: 'root' })
export class EmployeeApiService {
  private readonly http = inject(HttpClient);

  search(term: string, page = 0, size = 20): Observable<PageResponse<EmployeeResponse>> {
    const params = new HttpParams().set('search', term).set('page', page).set('size', size);
    return this.http.get<PageResponse<EmployeeResponse>>('/api/v1/employees', { params });
  }
}
```
- **Stage 1 (Component):** Signal `searchTerm` feeds RxJS `debounceTime(300)` → `distinctUntilChanged()` → `switchMap(q => api.search(q))` (cancels stale HTTP calls!).
- **Stage 3 (Interceptor):** Attaches `Authorization: Bearer <accessJwt>` header (and handles single-flight `/auth/refresh` on `401`).

### Stages 4–5: Spring Security → Controller
- **Stage 4:** `JwtAuthenticationFilter` validates signature/`exp`/`iss`, populates `SecurityContextHolder`; `AuthorizationFilter` verifies authenticated + `hasAuthority('employee:read')`.
- **Stage 5:** `EmployeeController.list(...)` binds validated query params + bounded `Pageable` (sort column allowlisted!).

### Stages 6–8: Service (`@Transactional`) → Repository → PostgreSQL
- **Stage 6:** `@Transactional(readOnly = true)` borrows connection from HikariCP, skips dirty-checking snapshots.
- **Stage 7:** DTO Projection JPQL query fetches **exact columns in 1 SQL query** (zero N+1!).
- **Stage 8:** PostgreSQL uses B-tree / trigram index on `full_name` (and `tenant_id` leftmost prefix in SaaS!) and MVCC snapshot read (readers don't block writers!).

### Stages 9–10: JSON Response → Angular UI Update
- **Stage 9:** Jackson serializes `Page<EmployeeResponse>` as clean JSON (`200 OK`, connection already returned to pool!).
- **Stage 10:** Component updates Signal (`employees.set(res.content)`), `@for (...; track emp.id)` surgically patches only changed DOM nodes under `OnPush`/Zoneless!
