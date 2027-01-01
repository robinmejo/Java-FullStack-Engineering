# Configuration, Profiles, Externalized Config & Application Events

## 1. Profiles (`@Profile`, `spring.profiles.active`)
- Activate environment-specific beans (`@Profile("dev")`, `@Profile("!prod")`) and config files (`application-dev.yml`, `application-prod.yml`).
- **Rule:** Never hardcode credentials, URLs, or secrets in `application.yml`! Use environment variables (`${DB_PASSWORD}`) injected by Kubernetes Secrets / AWS Secrets Manager.
- Prefer **type-safe `@ConfigurationProperties(prefix = "app.jwt")`** (Java `record` + `@Validated`!) over scattering `@Value("${...}")` strings everywhere.

## 2. Application Events & Listeners (In-Process Decoupling)
```java
import org.springframework.context.ApplicationEventPublisher;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.transaction.event.TransactionPhase;
import org.springframework.transaction.event.TransactionalEventListener;

public record EmployeeHiredEvent(long employeeId, String email) {}

@Service
public class OnboardingService {
    private final ApplicationEventPublisher publisher;
    public OnboardingService(ApplicationEventPublisher publisher) { this.publisher = publisher; }

    @Transactional
    public void hire(long id, String email) {
        // ... save employee ...
        publisher.publishEvent(new EmployeeHiredEvent(id, email));
    }
}

@Service
class WelcomeEmailListener {
    // Runs ONLY AFTER the DB transaction commits! (Prevents emailing for rolled-back hires!)
    @TransactionalEventListener(phase = TransactionPhase.AFTER_COMMIT)
    public void onHired(EmployeeHiredEvent event) {
        // Dispatch email (or enqueue to async worker)
    }
}
```
- **Production warning:** `@TransactionalEventListener(AFTER_COMMIT)` is **in-memory** — if the JVM crashes between DB commit and email dispatch, that event is lost! For critical events, use the **Transactional Outbox** pattern (Domain 07).
