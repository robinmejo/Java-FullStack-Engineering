# Production REST APIs: Controllers, DTOs, Validation, Errors, Filters & Pagination

## 1. Never Expose `@Entity` Directly in Controllers!
Always separate **DTOs (`record`)** from `@Entity` classes:
- Prevents **mass-assignment vulnerabilities** (attacker sending `"role": "ADMIN"` in JSON!).
- Prevents `LazyInitializationException` and infinite JSON recursion (`Employee → Department → List<Employee>`!).
- Decouples DB schema refactors from public API contracts.

## 2. Clean Controller + Validation + `ResponseEntity`
```java
import jakarta.validation.Valid;
import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Positive;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.web.PageableDefault;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.math.BigDecimal;
import java.net.URI;

public record CreateEmployeeRequest(
        @NotBlank String fullName,
        @Email @NotBlank String email,
        @Positive BigDecimal salary,
        @Positive Long departmentId) {}

public record EmployeeResponse(long id, String fullName, String email, String departmentName) {}

@RestController
@RequestMapping("/api/v1/employees")
public class EmployeeController {
    private final EmployeeService service;
    public EmployeeController(EmployeeService service) { this.service = service; }

    @PostMapping
    public ResponseEntity<EmployeeResponse> create(@Valid @RequestBody CreateEmployeeRequest req) {
        EmployeeResponse created = service.create(req);
        return ResponseEntity.created(URI.create("/api/v1/employees/" + created.id())).body(created);
    }

    @GetMapping
    public Page<EmployeeResponse> list(
            @RequestParam(required = false) String search,
            @PageableDefault(size = 20, sort = "id") Pageable pageable) {
        return service.search(search, pageable); // enforce max page size & sort allowlist in service!
    }
}
```
> **Pagination security/perf trap:** Always cap `spring.data.web.pageable.max-page-size=100` and **allowlist sortable property names** — letting clients pass `?size=1000000` causes OOM!

## 3. Global Exception Handling (`@RestControllerAdvice` + RFC 7807 `ProblemDetail`)
```java
import org.springframework.http.HttpStatus;
import org.springframework.http.ProblemDetail;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import java.util.Map;
import java.util.stream.Collectors;

@RestControllerAdvice
public class GlobalExceptionHandler {
    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ProblemDetail handleValidation(MethodArgumentNotValidException ex) {
        Map<String, String> fieldErrors = ex.getBindingResult().getFieldErrors().stream()
                .collect(Collectors.toMap(
                        f -> f.getField(),
                        f -> f.getDefaultMessage() == null ? "invalid" : f.getDefaultMessage(),
                        (a, b) -> a));
        ProblemDetail pd = ProblemDetail.forStatusAndDetail(HttpStatus.BAD_REQUEST, "Validation failed");
        pd.setProperty("errors", fieldErrors);
        return pd;
    }

    @ExceptionHandler(ResourceNotFoundException.class)
    public ProblemDetail handleNotFound(ResourceNotFoundException ex) {
        return ProblemDetail.forStatusAndDetail(HttpStatus.NOT_FOUND, ex.getMessage());
    }
}
```

## 4. Filters vs. Interceptors vs. File Uploads / Versioning / OpenAPI
| Mechanism | Layer | Best For |
|---|---|---|
| **Servlet `Filter`** (`OncePerRequestFilter`) | Container (before `DispatcherServlet`) | Correlation ID (MDC), CORS, JWT auth, request timing |
| **`HandlerInterceptor`** | Spring MVC (knows `HandlerMethod`) | MVC handler annotations, tenant header checks |
| **API Versioning** | URI `/api/v1/...` (most explicit & cache-friendly) vs Header/Accept | Keep additive changes backward-compatible; deprecate old versions with `Sunset` header |
| **File Uploads** | `MultipartFile` with `max-file-size` + MIME/magic-byte check + store in S3 (never local pod disk!) | Never trust client filename or `Content-Type` header! |
| **OpenAPI** | `springdoc-openapi-starter-webmvc-ui` | Live contract driving Angular TypeScript client models |
