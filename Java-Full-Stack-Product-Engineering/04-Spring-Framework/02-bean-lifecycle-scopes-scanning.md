# Bean Lifecycle, Scopes & Component Scanning

![Spring Bean Lifecycle](../assets/spring/spring-bean-lifecycle.svg)

---

## 1. Bean Scopes (Classic Production Traps!)

| Scope | Instances | Common Trap |
|---|---|---|
| **`singleton`** *(default)* | 1 per `ApplicationContext` (**NOT** 1 per JVM!) | **NEVER store mutable per-request user/tenant state in instance fields** — race conditions & cross-user data leaks! |
| **`prototype`** | New instance per injection/lookup | Spring **does NOT invoke `@PreDestroy`** on prototype beans! Injecting a prototype into a singleton captures only **ONE** instance unless you use `ObjectProvider<T>` or `@Lookup` |
| `request` / `session` / `application` / `websocket` | Web-bound scopes | Uses scoped proxy when injected into singletons |

## 2. Exact Lifecycle Order (Where Proxies Wrap Beans)
1. **Instantiation** (constructor call)
2. **Dependency Population** (DI)
3. **Aware callbacks** (`BeanNameAware`, `ApplicationContextAware`)
4. **`BeanPostProcessor.postProcessBeforeInitialization()`**
5. **Initialization callbacks** (`@PostConstruct` → `InitializingBean.afterPropertiesSet()` → `@Bean(initMethod=...)`)
6. **`BeanPostProcessor.postProcessAfterInitialization()`** ← **Spring wraps the bean with AOP / `@Transactional` / `@Async` proxy here!**
7. **Bean ready** inside the singleton registry
8. **Destruction on graceful shutdown** (`@PreDestroy` → `DisposableBean.destroy()` → `@Bean(destroyMethod=...)`)

- **Circular dependency note:** Spring Boot 2.6+ **disables circular references by default** (`allow-circular-references=false`). Constructor circularity (`A → B → A`) fails immediately — fix by refactoring the shared responsibility into a third service `C` (or publishing an event!).

## 3. Component Scanning
`@SpringBootApplication` includes `@ComponentScan` starting from **its own package downward**.
- **Common mistake:** Placing `@SpringBootApplication` in `com.acme.app` while placing controllers in `com.acme.web` — Spring silently ignores `com.acme.web` and returns 404 on every endpoint!
