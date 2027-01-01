"""Generate Batch 5 & 6 Spring Framework, Boot, JPA, Transactions & Security SVGs (9 verified SVGs)."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from svg_builder import SvgCanvas

OUT = ROOT / "Java-Full-Stack-Product-Engineering" / "assets" / "spring"


def gen_ioc_di() -> None:
    c = SvgCanvas(1020, 340, "Spring IoC Container and Dependency Injection",
                  "ApplicationContext reading metadata definitions, instantiating beans, resolving dependencies via constructor injection, and returning managed proxies.")
    c.header("Spring IoC Container & Dependency Injection", "Your classes declare WHAT they need (constructor params); Spring decides HOW & WHEN to wire them", y=34)

    c.box(36, 114, 210, 96, "Configuration Sources", ["@ComponentScan", "@Configuration / @Bean", "application.yml · XML"], tone="purple")
    c.panel(296, 78, 430, 186, "ApplicationContext (IoC Container)", fill="#F0FDF4", stroke="#16A34A")
    c.box(322, 114, 170, 56, "BeanDefinitions", ["Scope · Lazy · Order"], tone="teal")
    c.box(526, 114, 176, 56, "Singleton Registry", ["Instantiated Beans", "(Proxy-wrapped if AOP)"], tone="green")
    c.box(322, 190, 380, 54, "Constructor Injection (Preferred)", ["EmployeeService(EmployeeRepo repo, AuditPort audit)"], tone="blue", mono_lines=True, line_size=9.5)
    c.arrow(246, 162, 296, 162)
    c.arrow(492, 142, 526, 142)

    c.box(776, 114, 208, 96, "Testable App Code", ["final immutable deps", "Zero `new` infra calls", "Trivial Mockito unit tests"], tone="amber")
    c.arrow(726, 162, 776, 162)

    c.badge(160, 282, "Why avoid field @Autowired? Hides mandatory deps, breaks immutability (`final`), and complicates plain unit tests!", tone="red", w=700)
    c.footer("ApplicationContext extends BeanFactory adding Events, i18n MessageSource, AOP auto-proxying, and eager singleton init.")
    c.save(OUT / "spring-ioc-di-container.svg")


def gen_bean_lifecycle() -> None:
    c = SvgCanvas(1060, 340, "Spring Bean Lifecycle",
                  "Sequential lifecycle from instantiation, dependency population, Aware callbacks, BeanPostProcessor before init, initialization callbacks, BeanPostProcessor after init (AOP proxy), ready state, and graceful shutdown destroy callbacks.")
    c.header("Spring Bean Lifecycle (Where Proxies Actually Happen!)", "AOP, @Transactional, @Async, and @Cacheable wrap beans inside BeanPostProcessor.postProcessAfterInitialization()", y=34)

    steps = [
        ("1. Instantiate", "new Bean()", "slate"),
        ("2. Populate DI", "inject deps", "blue"),
        ("3. Aware Hooks", "BeanName/Ctx", "teal"),
        ("4. BPP Before", "postProcess*", "purple"),
        ("5. Init Hooks", "@PostConstruct", "green"),
        ("6. BPP After", "AOP PROXY!", "amber"),
        ("7. Ready / Use", "in container", "green"),
        ("8. Destroy", "@PreDestroy", "red"),
    ]
    for i, (t, sub, tone) in enumerate(steps):
        sx = 24 + i * 128
        c.box(sx, 116, 116, 68, t, [sub], tone=tone, title_size=10.5, line_size=9.5, shadow=False)
        if i < len(steps) - 1:
            c.arrow(sx + 116, 150, sx + 128, 150)

    c.badge(150, 224, "Trap: Calling a @Transactional method inside @PostConstruct may bypass proxy if not yet wrapped!", tone="red", w=760)
    c.footer("Shutdown destroy callbacks run for singleton beans on graceful SIGTERM — NOT for prototype-scoped beans.")
    c.save(OUT / "spring-bean-lifecycle.svg")


def gen_aop_proxy() -> None:
    c = SvgCanvas(1000, 330, "Spring AOP Proxy Execution and Self-Invocation Trap",
                  "External caller hits proxy which applies transaction/logging/security advice before calling target, whereas this.method() jumps straight inside target bypassing the proxy.")
    c.header("Spring AOP Proxy — External Call vs. Self-Invocation Trap", "JDK Dynamic Proxy (interfaces) or CGLIB subclass proxy (concrete classes — Spring Boot default)", y=34)

    c.box(36, 126, 160, 58, "External Caller", ["Controller / Service"], tone="blue")
    c.panel(256, 76, 420, 198, "Spring Proxy (e.g., OrderService$$SpringCGLIB)", fill="#FEF3C7", stroke="#D97706")
    c.box(282, 116, 164, 78, "Interceptor Chain", ["@Transactional", "@PreAuthorize", "@Async / Logging"], tone="amber")
    c.box(494, 116, 164, 78, "Target Bean", ["outerMethod()", "innerMethod()"], tone="green")
    c.arrow(196, 155, 282, 155, label="goes via proxy ✓", label_dy=-10, marker="arrow-green", color="#16A34A")
    c.arrow(446, 155, 494, 155)

    # Self-invocation red arc
    c.polyline_arrow([(576, 194), (576, 240), (638, 240), (638, 194)], label="this.innerMethod() BYPASSES proxy!", label_pos=(575, 258), color="#DC2626", marker="arrow-red")

    c.panel(706, 76, 260, 198, "How to Fix Self-Invocation", fill="#F0FDF4", stroke="#16A34A")
    c.text(722, 126, "1. Extract inner method into", size=11, weight="600")
    c.text(736, 143, "a separate Spring Bean", size=10.5, color="#14532D")
    c.text(722, 178, "2. Or restructure transaction", size=11, weight="600")
    c.text(736, 195, "boundary at outer caller", size=10.5, color="#14532D")
    c.text(722, 230, "3. Private/final methods", size=11, weight="600", color="#DC2626")
    c.text(736, 247, "cannot be proxied by CGLIB!", size=10.5, color="#7F1D1D")

    c.footer("Spring AOP is runtime proxy-based (not full AspectJ bytecode weaving) — only public/non-final external calls are advised.")
    c.save(OUT / "spring-aop-proxy.svg")


def gen_mvc_flow() -> None:
    c = SvgCanvas(1060, 350, "Spring Boot Browser-to-Database Request Flow",
                  "End-to-end HTTP request path through Servlet Filters, SecurityFilterChain, DispatcherServlet, HandlerInterceptor, RestController, Service/Transaction, Repository/JPA, PostgreSQL, and JSON response.")
    c.header("Spring Boot — Complete Request-to-Database Flow", "Every layer has one clear job: Security → Routing → Validation → Business/Tx → Persistence → DB", y=34)

    nodes = [
        ("Client /", ["Angular UI"], "purple"),
        ("Servlet &", ["Security Filters"], "red"),
        ("Dispatcher", ["Servlet"], "amber"),
        ("Handler", ["Interceptor"], "teal"),
        ("@Rest", ["Controller"], "blue"),
        ("@Service", ["@Transactional"], "green"),
        ("JPA Repo /", ["Hibernate"], "blue"),
        ("PostgreSQL", ["(HikariCP)"], "teal"),
    ]
    for i, (t, lines, tone) in enumerate(nodes):
        sx = 22 + i * 129
        c.box(sx, 118, 115, 66, t, lines, tone=tone, title_size=10.5, line_size=9.5, shadow=False)
        if i < len(nodes) - 1:
            c.arrow(sx + 115, 151, sx + 129, 151, both=True)

    c.badge(80, 224, "Errors bubble to @RestControllerAdvice (ProblemDetail RFC 7807 / structured JSON) — never leak raw stack traces!", tone="red", w=900)
    c.text(530, 276, "Filter = Servlet container level (CORS, JWT, TraceID)  ·  Interceptor = Spring MVC level (has HandlerMethod info)  ·  AOP = Bean method level", size=10.8, color="#475569", anchor="middle")
    c.footer("Spring Boot auto-configures Tomcat, Jackson, DispatcherServlet, DataSource (HikariCP), Hibernate, and Actuator via @ConditionalOn*.")
    c.save(OUT / "spring-mvc-request-flow.svg")


def gen_jpa_states() -> None:
    c = SvgCanvas(1020, 350, "JPA / Hibernate Entity Lifecycle States",
                  "State transitions among Transient, Managed (Persistent), Detached, and Removed entities inside the Persistence Context first-level cache.")
    c.header("JPA / Hibernate — Entity States & Persistence Context", "Managed entities are tracked by Hibernate's L1 cache; dirty checking emits UPDATE automatically on flush/commit", y=34)

    c.box(36, 134, 175, 66, "Transient (New)", ["new Employee()", "No DB row, untracked"], tone="slate")
    c.box(320, 122, 230, 90, "Managed (Persistent)", ["Inside Persistence Context", "L1 Cache · Dirty Checking", "Synced on flush/commit"], tone="green")
    c.box(670, 74, 210, 68, "Detached", ["Tx/Session closed", "Changes NOT synced!"], tone="amber")
    c.box(670, 206, 210, 68, "Removed", ["Scheduled DELETE", "Runs on flush/commit"], tone="red")

    c.arrow(211, 167, 320, 167, label="persist() / save()", label_dy=-10, marker="arrow-green", color="#16A34A")
    c.arrow(550, 144, 670, 108, label="close / detach / clear", label_dy=-10, marker="arrow-amber", color="#D97706")
    c.arrow(670, 126, 550, 158, label="merge()", label_dy=14, marker="arrow-blue", color="#2563EB")
    c.arrow(550, 190, 670, 238, label="remove() / delete()", label_dy=14, marker="arrow-red", color="#DC2626")

    c.badge(110, 294, "Set spring.jpa.open-in-view=false! (OSIV keeps DB connections open during JSON serialization & hides N+1 bugs!)", tone="red", w=800)
    c.footer("Tip: Calling getter on a LAZY association while Detached throws LazyInitializationException — fetch DTO projections inside @Service.")
    c.save(OUT / "jpa-entity-lifecycle.svg")


def gen_security_chain() -> None:
    c = SvgCanvas(1060, 350, "Spring Security Filter Chain Architecture",
                  "Incoming HTTP request passes DelegatingFilterProxy -> FilterChainProxy -> ordered security filters (CORS, JWT Auth Filter, AuthorizationFilter) using AuthenticationManager, Provider, UserDetailsService, and SecurityContextHolder.")
    c.header("Spring Security 6 — SecurityFilterChain (Stateless JWT)", "Runs BEFORE DispatcherServlet — unauthenticated/unauthorized calls never reach your Controller", y=34)

    c.panel(28, 78, 1004, 144, "FilterChainProxy (Ordered Servlet Filters)", fill="#FEF2F2", stroke="#DC2626")
    fsteps = [
        ("CORS / Headers", "preflight + CSP", "slate"),
        ("JwtAuthFilter", "parse & verify sig", "amber"),
        ("SecurityContext", "set Auth token", "blue"),
        ("ExceptionFilter", "401 / 403 JSON", "purple"),
        ("Authorization", "requestMatchers", "red"),
        ("Controller", "@PreAuthorize", "green"),
    ]
    for i, (t, sub, tone) in enumerate(fsteps):
        fx = 48 + i * 164
        c.box(fx, 118, 144, 68, t, [sub], tone=tone, title_size=11, line_size=9.5, shadow=False)
        if i < len(fsteps) - 1:
            c.arrow(fx + 144, 152, fx + 164, 152)

    c.box(96, 250, 240, 56, "AuthenticationManager", ["Delegates to Provider(s)"], tone="blue")
    c.box(396, 250, 260, 56, "DaoAuthenticationProvider", ["UserDetailsService + BCrypt"], tone="teal")
    c.box(716, 250, 250, 56, "SecurityContextHolder", ["ThreadLocal cleared in finally!"], tone="purple")
    c.arrow(336, 278, 396, 278)
    c.arrow(656, 278, 716, 278, dashed=True)

    c.footer("Spring Security 6 removes WebSecurityConfigurerAdapter — configure everything via @Bean SecurityFilterChain + lambda DSL.")
    c.save(OUT / "spring-security-filter-chain.svg")


def gen_jwt_flow() -> None:
    c = SvgCanvas(1040, 410, "JWT Login, Access Token, Refresh Rotation & Revocation Flow",
                  "Sequence showing Angular client authenticating once, receiving short-lived access JWT and HttpOnly refresh token, sending Bearer JWT to API, refreshing seamlessly on 401, and revoking on logout.")
    c.header("JWT Authentication, Refresh Rotation & Revocation", "Short-lived Access Token (15 min) + Rotating Refresh Token (HttpOnly, Secure, SameSite Cookie)", y=34)

    # 3 swimlanes
    lanes = [(140, "Angular SPA", "purple"), (520, "Spring Security API", "green"), (900, "PostgreSQL / Redis", "teal")]
    for lx, lbl, tone in lanes:
        c.box(lx - 90, 74, 180, 40, lbl, [], tone=tone, title_size=11.5)
        c.raw(f'<line x1="{lx}" y1="114" x2="{lx}" y2="364" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5 4"/>')

    c.arrow(140, 146, 520, 146, label="1. POST /auth/login (email, password)", label_dy=-8, color="#2563EB", marker="arrow-blue")
    c.arrow(520, 178, 900, 178, label="2. Fetch user & BCrypt hash", label_dy=-8)
    c.arrow(900, 210, 520, 210, label="3. Store SHA-256(refresh_token) + family_id", label_dy=-8, dashed=True)
    c.arrow(520, 242, 140, 242, label="4. Access JWT (JSON) + Refresh (HttpOnly Cookie)", label_dy=-8, color="#16A34A", marker="arrow-green")
    c.arrow(140, 278, 520, 278, label="5. GET /api/v1/employees (Authorization: Bearer <jwt>)", label_dy=-8, color="#7C3AED")
    c.arrow(140, 314, 520, 314, label="6. On 401: POST /auth/refresh (cookie auto-sent)", label_dy=-8, color="#D97706", marker="arrow-amber")
    c.arrow(520, 346, 900, 346, label="7. Rotate token (reuse detected? REVOKE entire family!)", label_dy=-8, color="#DC2626", marker="arrow-red")

    c.footer("Never store refresh tokens or long-lived JWTs in localStorage (XSS theft risk!). Always hash stored refresh tokens in DB.")
    c.save(OUT / "jwt-auth-refresh-flow.svg")


if __name__ == "__main__":
    for fn in [gen_ioc_di, gen_bean_lifecycle, gen_aop_proxy, gen_mvc_flow, gen_jpa_states, gen_security_chain, gen_jwt_flow]:
        fn()
    print(f"Generated 7 Spring/Security SVGs in {OUT}")
