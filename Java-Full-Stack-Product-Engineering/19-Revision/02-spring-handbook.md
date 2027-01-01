# Spring Framework Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **`BeanFactory` vs `ApplicationContext`** | Lazy minimal vs eager singletons + events + AOP + i18n. |
| **Injection choice** | **Constructor injection** (immutable `final`, testable) — never field `@Autowired`. |
| **Bean scopes** | `singleton` (default — NO mutable request state!) vs `prototype` (no `@PreDestroy`). |
| **Proxy wrapping phase** | `BeanPostProcessor.postProcessAfterInitialization()` (JDK Dynamic Proxy vs CGLIB). |
| **Self-invocation trap** | `this.method()` bypasses proxy — `@Transactional`, `@Async`, `@PreAuthorize` silently skipped! |

- **Deep Dive Reference:** [Open Full Domain Guide](../04-Spring-Framework/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
