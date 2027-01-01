# Spring AOP, Advice, Pointcuts, Proxies & Cross-Cutting Concerns

![Spring AOP Proxy and Self-Invocation Trap](../assets/spring/spring-aop-proxy.svg)

---

## 1. Core AOP Terminology
- **Cross-Cutting Concern:** Behavior shared across many modules (transactions, logging, timing metrics, security checks, audit).
- **Join Point:** Method execution on a Spring bean (Spring AOP supports *method execution* join points only).
- **Pointcut:** Expression matching join points (e.g., `@annotation(AuditAction)` or `execution(* com.acme.service..*(..))`).
- **Advice:** Code running at the join point — `@Before`, `@AfterReturning`, `@AfterThrowing`, `@After`, **`@Around`** (most powerful: can measure duration, short-circuit, or transform args/return!).
- **Aspect (`@Aspect`):** Class combining pointcuts + advice.

## 2. JDK Dynamic Proxy vs. CGLIB
| Aspect | JDK Dynamic Proxy | CGLIB Subclass Proxy *(Spring Boot default)* |
|---|---|---|
| Requirement | Target must implement an interface | Works on concrete classes too |
| Mechanism | Generates `$ProxyN implements MyInterface` | Generates `MyService$$SpringCGLIB extends MyService` |
| Limitation | Only interface methods proxied | **Cannot proxy `final` classes or `final`/`private` methods!** |

## 3. Production `@Around` Timing Example
```java
import org.aspectj.lang.ProceedingJoinPoint;
import org.aspectj.lang.annotation.Around;
import org.aspectj.lang.annotation.Aspect;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Component;

@Aspect
@Component
public class ExecutionTimeAspect {
    private static final Logger log = LoggerFactory.getLogger(ExecutionTimeAspect.class);

    @Around("@annotation(com.acme.audit.TimedOperation)")
    public Object measure(ProceedingJoinPoint pjp) throws Throwable {
        long start = System.nanoTime();
        try {
            return pjp.proceed(); // MUST call proceed() or target method never runs!
        } finally {
            long ms = (System.nanoTime() - start) / 1_000_000;
            log.info("method={} elapsedMs={}", pjp.getSignature().toShortString(), ms);
        }
    }
}
```
- **Classic trap (Self-Invocation):** Calling `this.doWork()` from inside the same bean jumps straight past the proxy — `@Transactional`, `@Async`, `@Cacheable`, and custom `@Aspect`s **silently do nothing**! Extract into another bean.
