# IoC, Dependency Injection, Containers & Injection Styles

![Spring IoC Container and Dependency Injection](../assets/spring/spring-ioc-di-container.svg)

---

## 1. Inversion of Control (IoC) & Dependency Injection (DI)
- **Concept:** Instead of `OrderService` calling `new PostgresOrderRepository()`, the **Spring IoC container** creates, configures, wires, and manages the lifecycle of objects (**beans**).
- **`BeanFactory` vs. `ApplicationContext`:**
  - `BeanFactory`: Core lightweight container; **lazy** bean creation on `getBean()`.
  - `ApplicationContext` *(extends `BeanFactory`, used everywhere)*: **Eagerly instantiates singleton beans at startup** (fails fast on wiring errors!), plus adds `ApplicationEvent` publishing, i18n `MessageSource`, `Environment`/Profiles, and AOP auto-proxying.

## 2. XML Fundamentals vs. Annotation Configuration
- **XML (legacy context):** `<bean id="service" class="com.acme.OrderService"><constructor-arg ref="repo"/></bean>` — externalized wiring without recompilation, verbose, zero compile-time refactoring safety.
- **Annotation + Java Config (modern standard):**
  - Stereotypes: `@Component` (generic), `@Service` (business layer intent), `@Repository` (data layer + **automatic `DataAccessException` translation!**), `@Controller` / `@RestController` (web layer).
  - `@Configuration` + `@Bean` for **third-party classes** you don't own (e.g., `ObjectMapper`, `RestClient`, `SecurityFilterChain`). Note: `@Configuration` creates a CGLIB subclass (`proxyBeanMethods = true` by default) so calling `this.otherBean()` returns the singleton bean instead of creating a new object!

## 3. Constructor vs. Setter vs. Field Injection

| Style | Verdict | Why |
|---|---|---|
| **Constructor Injection** | **✅ Always prefer!** | Supports `final` immutable fields, guarantees required dependencies exist, fails fast on circular deps, **trivial unit testing with plain `new`** (no Spring needed!) |
| **Setter Injection** | ⚠️ Optional deps only | Useful for genuinely optional/reconfigurable collaborators |
| **Field Injection (`@Autowired` on field)** | **❌ Discouraged!** | Hides dependencies, prevents `final`, risks `NullPointerException` outside Spring, makes plain unit tests require reflection/Spring context, masks bloated SRP-violating constructors! |

## 4. Disambiguation: `@Qualifier` & `@Primary`
When two beans implement `NotificationSender` (`EmailSender`, `SmsSender`):
- Injecting `NotificationSender` alone throws **`NoUniqueBeanDefinitionException`**.
- Fix with `@Primary` on the default implementation, `@Qualifier("smsSender")` at the injection site, or inject **`List<NotificationSender>` / `Map<String, NotificationSender>`** for clean Strategy dispatch!
- *Note:* With a **single constructor**, Spring omits needing `@Autowired` (since Spring 4.3).
