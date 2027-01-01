"""Generate Batch 7 & 8 SVGs: Angular (8), Full-Stack Flow (1), Microservices (8) = 17 verified SVGs."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from svg_builder import SvgCanvas

BASE = ROOT / "Java-Full-Stack-Product-Engineering" / "assets"
ANG = BASE / "angular"
MS = BASE / "microservices"
SD = BASE / "system-design"


def gen_angular_svgs() -> None:
    # 1. Architecture
    c = SvgCanvas(1020, 340, "Angular Standalone Architecture",
                  "Standalone components, templates, signals/RxJS state, services with DI, router with guards, HttpClient interceptors communicating with Spring Boot REST APIs.")
    c.header("Angular 19+ Standalone Architecture", "No NgModules required by default — Standalone Components + Signals + RxJS + Typed Services", y=34)
    c.box(36, 114, 175, 92, "Template (HTML/CSS)", ["@if · @for · Pipes", "Event / Prop Binding"], tone="purple")
    c.box(246, 114, 190, 92, "Standalone Component", ["Signals · computed()", "input() / output()"], tone="blue")
    c.box(470, 114, 185, 92, "Service (DI Singleton)", ["Business/UI state", "RxJS Observables"], tone="teal")
    c.box(690, 114, 155, 92, "HttpClient", ["Functional", "Interceptors (JWT)"], tone="amber")
    c.box(880, 114, 110, 92, "Spring Boot", ["REST / JSON"], tone="green")
    c.arrow(211, 160, 246, 160, both=True)
    c.arrow(436, 160, 470, 160, both=True)
    c.arrow(655, 160, 690, 160, both=True)
    c.arrow(845, 160, 880, 160, both=True)
    c.badge(210, 248, "Keep components thin & presentational — put API/state orchestration inside Services or Facades!", tone="teal", w=600)
    c.footer("Angular exclusively — TypeScript strict mode enabled (`strict: true`, `strictTemplates: true`).")
    c.save(ANG / "angular-architecture.svg")

    # 2. Lifecycle Hooks
    c = SvgCanvas(1060, 310, "Angular Component Lifecycle Hooks",
                  "Ordered execution from constructor, ngOnChanges, ngOnInit, ngAfterContentInit, ngAfterViewInit, and ngOnDestroy.")
    c.header("Angular Component Lifecycle (Creation → Destruction)", "Constructor = DI only · ngOnInit = initial logic/loads · ngOnDestroy / DestroyRef = cleanup", y=34)
    hooks = [
        ("constructor", "DI wiring only", "slate"),
        ("ngOnChanges", "input updated", "blue"),
        ("ngOnInit", "once on start", "green"),
        ("AfterContentInit", "ng-content ready", "teal"),
        ("AfterViewInit", "DOM/ViewChild", "purple"),
        ("ngOnDestroy", "cleanup/unsub", "red"),
    ]
    for i, (t, s, tone) in enumerate(hooks):
        x = 34 + i * 168
        c.box(x, 112, 148, 66, t, [s], tone=tone, title_size=11, line_size=9.5, shadow=False)
        if i < len(hooks) - 1:
            c.arrow(x + 148, 145, x + 168, 145)
    c.badge(180, 218, "Modern Angular: use inject(DestroyRef) + takeUntilDestroyed() instead of manual ngOnDestroy Subject boilerplate!", tone="blue", w=700)
    c.footer("Note: afterNextRender / afterRender (Angular 17+) handle safe browser-only DOM APIs (SSR compatible).")
    c.save(ANG / "component-lifecycle-hooks.svg")

    # 3. Component Communication
    c = SvgCanvas(980, 330, "Angular Component Communication Patterns",
                  "Parent-child input/output, content projection, shared Signal/BehaviorSubject service, and router state.")
    c.header("Angular Component Communication — Pick the Simplest Channel", "Input/Output for direct parent-child · Shared Service for siblings/distant trees", y=34)
    c.box(36, 94, 210, 74, "Parent Component", ["owns page state"], tone="blue")
    c.box(386, 94, 210, 74, "Child Component", ["input() / output()"], tone="green")
    c.arrow(246, 118, 386, 118, label="data down: [employee]", label_dy=-8, color="#2563EB", marker="arrow-blue")
    c.arrow(386, 146, 246, 146, label="event up: (saved)", label_dy=14, color="#16A34A", marker="arrow-green")
    c.box(714, 94, 230, 74, "Sibling / Distant", ["inject(StoreService)"], tone="purple")
    c.box(386, 216, 210, 62, "Shared Service / Store", ["Signals or BehaviorSubject"], tone="teal")
    c.arrow(491, 168, 491, 216, both=True)
    c.arrow(714, 152, 596, 238, both=True, dashed=True)
    c.footer("Also: <ng-content> for reusable layout slots (cards, modals, dialogs) without prop-drilling templates.")
    c.save(ANG / "component-communication.svg")

    # 4. DI Injector Hierarchy
    c = SvgCanvas(960, 320, "Angular Dependency Injection Hierarchy",
                  "EnvironmentInjector (root -> lazy route) and ElementInjector (component -> child) resolution order.")
    c.header("Angular Hierarchical Dependency Injection", "Resolution walks UP ElementInjector tree → then UP EnvironmentInjector (Route → Root)", y=34)
    c.box(340, 76, 280, 48, "Root EnvironmentInjector", ["providedIn: 'root' (app singleton)"], tone="green")
    c.box(340, 146, 280, 48, "Lazy Route Injector", ["providers: [...] scoped to feature"], tone="blue")
    c.box(340, 216, 280, 48, "Component ElementInjector", ["1 fresh instance per component!"], tone="amber")
    c.arrow(480, 216, 480, 194, label="fallback", label_dx=46)
    c.arrow(480, 146, 480, 124, label="fallback", label_dx=46)
    c.footer("Prefer inject(MyService) function (Angular 14+) inside initializers, guards, and functional interceptors.")
    c.save(ANG / "di-injector-hierarchy.svg")

    # 5. Routing & Lazy Loading
    c = SvgCanvas(1020, 310, "Angular Routing, Guards and Lazy Loading",
                  "Router navigation checking functional canMatch/canActivate guards before lazy-loading feature route chunk.")
    c.header("Angular Router — Functional Guards & Lazy Chunks", "Code-split heavy features with loadComponent / loadChildren so initial bundle stays small", y=34)
    c.box(36, 114, 165, 62, "Navigate", ["/admin/employees"], tone="slate")
    c.box(246, 114, 190, 62, "canMatch / canActivate", ["authGuard · roleGuard"], tone="red")
    c.box(484, 114, 210, 62, "Lazy Chunk Fetch", ["loadComponent() / JS split"], tone="amber")
    c.box(742, 114, 240, 62, "Render in <router-outlet>", ["Optional resolver / Signals"], tone="green")
    c.arrow(201, 145, 246, 145)
    c.arrow(436, 145, 484, 145, label="allow", label_dy=-9, color="#16A34A", marker="arrow-green")
    c.arrow(694, 145, 742, 145)
    c.badge(180, 220, "UX only! Backend Spring Security MUST still enforce every role & tenant permission independently.", tone="red", w=660)
    c.footer("If guard returns false or UrlTree, Angular redirects (e.g., to /login) without downloading the protected chunk (with canMatch).")
    c.save(ANG / "routing-lazy-loading-guards.svg")

    # 6. RxJS Operator Pipeline
    c = SvgCanvas(1040, 330, "RxJS Search Autocomplete Pipeline",
                  "Marble-style pipeline: input events -> debounceTime(300) -> distinctUntilChanged -> switchMap(http) cancelling stale in-flight requests.")
    c.header("RxJS Async Pipeline — Typeahead Search Without Race Conditions", "switchMap cancels older in-flight HTTP calls so slow stale responses never overwrite fresh results!", y=34)
    ops = [
        ("Keystrokes", "j → ja → jav → java", "slate"),
        ("debounceTime", "wait 300ms pause", "amber"),
        ("distinctUntil", "skip unchanged", "blue"),
        ("switchMap", "cancel stale HTTP!", "teal"),
        ("catchError", "safe fallback UI", "green"),
    ]
    for i, (t, s, tone) in enumerate(ops):
        x = 30 + i * 200
        c.box(x, 116, 174, 68, t, [s], tone=tone, title_size=11.5, line_size=9.5, shadow=False)
        if i < len(ops) - 1:
            c.arrow(x + 174, 150, x + 200, 150)
    c.badge(90, 222, "switchMap = search (cancel old)  ·  exhaustMap = login/pay submit (ignore dup clicks!)  ·  concatMap = ordered queue", tone="purple", w=860)
    c.footer("Avoid nested .subscribe() inside .subscribe() — compose cleanly with higher-order mapping operators.")
    c.save(ANG / "rxjs-operator-pipeline.svg")

    # 7. Signals Reactive Graph
    c = SvgCanvas(980, 330, "Angular Signals Reactive Dependency Graph",
                  "Writable signals flow into memoized computed signals which update template DOM fine-grained and trigger side-effect effects.")
    c.header("Angular Signals — Fine-Grained Synchronous Reactivity", "No manual subscribe/unsubscribe for derived UI state; computed() is lazy & memoized", y=34)
    c.box(46, 86, 210, 56, "employees = signal([])", ["writable source"], tone="blue", mono_lines=False)
    c.box(46, 174, 210, 56, "query = signal('')", ["writable source"], tone="blue", mono_lines=False)
    c.box(340, 130, 270, 62, "filtered = computed(...)", ["auto-tracks deps · cached!"], tone="teal", mono_lines=False)
    c.box(700, 86, 236, 56, "Template @for", ["updates exact DOM node"], tone="green")
    c.box(700, 174, 236, 56, "effect(() => ...)", ["logging / storage sync"], tone="amber")
    c.arrow(256, 114, 340, 148)
    c.arrow(256, 202, 340, 172)
    c.arrow(610, 148, 700, 114, marker="arrow-green", color="#16A34A")
    c.arrow(610, 172, 700, 202, marker="arrow-amber", color="#D97706")
    c.footer("Rule: Keep Signals for synchronous UI state; keep RxJS for async event streams (HTTP, WebSockets, debouncing, cancellation).")
    c.save(ANG / "signals-reactive-graph.svg")

    # 8. Change Detection
    c = SvgCanvas(1020, 330, "Angular Change Detection Modes",
                  "Comparison of Default (Zone.js checks full tree), OnPush (checks only on input ref change, event, async pipe, or signal), and Zoneless.")
    c.header("Angular Change Detection — Default vs. OnPush vs. Zoneless", "Moving from dirty-checking the whole component tree to surgical Signal-driven updates", y=34)
    c.box(36, 94, 300, 166, "Default (Zone.js)", ["Patches timers, clicks, HTTP", "Re-checks ENTIRE tree often", "Easiest legacy model", "Slows down huge screens"], tone="red")
    c.box(360, 94, 300, 166, "OnPush (Recommended)", ["Checks ONLY on:", "• New @Input() / input() ref", "• Template event / async pipe", "• Signal read changed"], tone="amber")
    c.box(684, 94, 300, 166, "Zoneless (Modern Angular)", ["Drops Zone.js (~30KB+ saved!)", "Driven by Signals + explicit", "notifications & cleaner stacks", "Faster startup & debugging"], tone="green")
    c.arrow(336, 177, 360, 177)
    c.arrow(660, 177, 684, 177)
    c.footer("OnPush trap: mutating `items.push(x)` keeps the SAME array reference so OnPush skips re-render — always assign `[...items, x]`!")
    c.save(ANG / "change-detection-onpush-zoneless.svg")


def gen_fullstack_flow() -> None:
    c = SvgCanvas(1080, 390, "Complete 10-Stage Full-Stack Request Flow",
                  "Employee Management vertical slice from Angular Component -> Angular Service -> HTTP Interceptor -> Spring Security -> Controller -> Service/@Transactional -> Repository/Hibernate -> PostgreSQL -> JSON Response -> Angular Signals UI.")
    c.header("Complete 10-Stage Full-Stack Flow (Employee Feature)", "Every layer boundary, contract, security gate, and state transition in one view", y=34)

    row1 = [
        ("1. Angular UI", ["Component / Signal"], "purple"),
        ("2. Angular Svc", ["HttpClient call"], "purple"),
        ("3. HTTP / JWT", ["Interceptor + CORS"], "amber"),
        ("4. Spring Sec", ["FilterChain / RBAC"], "red"),
        ("5. Controller", ["@Valid DTO"], "blue"),
    ]
    for i, (t, l, tone) in enumerate(row1):
        x = 34 + i * 206
        c.box(x, 96, 182, 68, t, l, tone=tone, title_size=11.5, line_size=9.5, shadow=False)
        if i < 4:
            c.arrow(x + 182, 130, x + 206, 130)

    c.polyline_arrow([(950, 164), (950, 210), (125, 210), (125, 232)], label="request continues down stack", label_pos=(540, 210), dashed=True, color="#475569")

    row2 = [
        ("6. @Service", ["@Transactional"], "green"),
        ("7. Repository", ["DTO Projection"], "teal"),
        ("8. PostgreSQL", ["Indexes + MVCC"], "teal"),
        ("9. JSON Resp", ["200 / 201 / 4xx"], "blue"),
        ("10. UI Update", ["Signal / Table"], "purple"),
    ]
    for i, (t, l, tone) in enumerate(row2):
        x = 34 + i * 206
        c.box(x, 232, 182, 68, t, l, tone=tone, title_size=11.5, line_size=9.5, shadow=False)
        if i < 4:
            c.arrow(x + 182, 266, x + 206, 266)

    c.badge(120, 326, "Single contract source: OpenAPI spec → matching Java record DTOs & TypeScript interfaces (zero `any`!)", tone="teal", w=840)
    c.footer("Domain 09 traces every single one of these 10 stages with exact TypeScript, HTTP, Java, and SQL code.")
    c.save(SD / "full-stack-employee-flow.svg")


def gen_microservices_svgs() -> None:
    # 1. Monolith vs Modular Monolith vs Microservices
    c = SvgCanvas(1040, 340, "Monolith vs Modular Monolith vs Microservices",
                  "Architectural evolution comparing tightly coupled monolith, modular monolith with clean package boundaries, and independently deployed microservices with separate DBs.")
    c.header("Architecture Evolution — Don't Skip Modular Monolith!", "Start modular with clean boundaries; extract microservices ONLY for real team/scale/fault-isolation pain", y=34)
    c.box(36, 92, 290, 178, "Classic Monolith", ["Single deploy, shared tables", "Fast early development", "Tangled deps over time", "All-or-nothing scaling"], tone="amber")
    c.box(374, 92, 290, 178, "Modular Monolith ★", ["Single deploy, STRICT modules", "In-process fast calls + ACID", "Low ops overhead!", "Clean seams for later split"], tone="green")
    c.box(712, 92, 292, 178, "Microservices", ["DB-per-service ownership", "Independent deploy & scale", "Network failures, latency,", "Saga, tracing, high ops cost!"], tone="blue")
    c.arrow(326, 181, 374, 181)
    c.arrow(664, 181, 712, 181)
    c.footer("Conway's Law: Microservices work best when distinct teams own distinct bounded contexts end to end.")
    c.save(MS / "monolith-vs-modular-vs-microservices.svg")

    # 2. API Gateway & Discovery
    c = SvgCanvas(1020, 350, "API Gateway and Service Discovery",
                  "Clients hit API Gateway for TLS, JWT check, rate limiting, and routing; Gateway routes to discovered backend services with dedicated databases.")
    c.header("API Gateway & Service Discovery Topology", "Single edge for cross-cutting concerns · Services never expose internal DBs across boundaries", y=34)
    c.box(34, 134, 138, 68, "Angular / Mobile", ["HTTPS"], tone="purple")
    c.box(232, 114, 210, 108, "API Gateway", ["TLS · JWT Verify", "Rate Limit · Routing", "Circuit Breaker"], tone="amber")
    c.box(518, 76, 195, 58, "Order Service", ["Own PG DB"], tone="green")
    c.box(518, 148, 195, 58, "Inventory Service", ["Own PG DB"], tone="blue")
    c.box(518, 220, 195, 58, "Payment Service", ["Own PG DB"], tone="teal")
    c.box(774, 148, 210, 68, "Discovery / Config", ["K8s DNS / Service", "Centralized Config"], tone="slate")
    c.arrow(172, 168, 232, 168)
    c.arrow(442, 142, 518, 105)
    c.arrow(442, 168, 518, 177)
    c.arrow(442, 194, 518, 249)
    c.arrow(713, 177, 774, 177, dashed=True)
    c.footer("Prefer internal REST/gRPC or async Kafka between services — avoid chaining 6 synchronous hops (latency multiplication!).")
    c.save(MS / "api-gateway-service-discovery.svg")

    # 3. Kafka
    c = SvgCanvas(1040, 360, "Apache Kafka Topics, Partitions and Consumer Groups",
                  "Producers write keyed events to topic partitions; consumer group instances read disjoint partitions tracking committed offsets.")
    c.header("Apache Kafka — Topics, Partitions & Consumer Groups", "Ordering is guaranteed ONLY inside one partition (use key = orderId for per-order ordering!)", y=34)
    c.box(34, 138, 150, 68, "Producer", ["key = orderId", "acks=all + idemp."], tone="blue")
    c.panel(254, 78, 356, 206, "Topic: orders.events (3 Partitions)", fill="#FFFBEB", stroke="#D97706")
    c.box(276, 114, 312, 42, "Partition 0: [m0][m3][m6]  offset→", [], tone="amber", title_size=10.5, shadow=False)
    c.box(276, 168, 312, 42, "Partition 1: [m1][m4]      offset→", [], tone="amber", title_size=10.5, shadow=False)
    c.box(276, 222, 312, 42, "Partition 2: [m2][m5][m7]  offset→", [], tone="amber", title_size=10.5, shadow=False)

    c.panel(680, 78, 326, 206, "Consumer Group: billing-svc", fill="#F0FDF4", stroke="#16A34A")
    c.box(704, 114, 278, 42, "Consumer C1 ← Partition 0", [], tone="green", title_size=10.5, shadow=False)
    c.box(704, 168, 278, 42, "Consumer C2 ← Partition 1", [], tone="green", title_size=10.5, shadow=False)
    c.box(704, 222, 278, 42, "Consumer C3 ← Partition 2", [], tone="green", title_size=10.5, shadow=False)

    c.arrow(184, 156, 276, 135)
    c.arrow(184, 172, 276, 189)
    c.arrow(184, 188, 276, 243)
    c.arrow(588, 135, 704, 135)
    c.arrow(588, 189, 704, 189)
    c.arrow(588, 243, 704, 243)

    c.footer("More consumers than partitions in one group = idle extra consumers! At-least-once delivery ⇒ consumers MUST be idempotent.")
    c.save(MS / "kafka-topics-partitions-groups.svg")

    # 4. Saga
    c = SvgCanvas(1040, 350, "Saga Pattern Orchestration and Compensation",
                  "Order Orchestrator runs local transactions across Order, Inventory, and Payment; on payment failure triggers compensating release/cancel actions.")
    c.header("Saga Pattern — Orchestration & Compensating Actions", "No global DB locks across microservices · Undo failed steps via explicit compensation events", y=34)
    c.box(38, 110, 190, 62, "1. Order Service", ["Create PENDING"], tone="blue")
    c.box(294, 110, 200, 62, "2. Inventory Svc", ["Reserve stock"], tone="teal")
    c.box(560, 110, 200, 62, "3. Payment Svc", ["Charge fails! ✗"], tone="red")
    c.box(826, 110, 176, 62, "4. Orchestrator", ["Coordinates rollback"], tone="purple")
    c.arrow(228, 141, 294, 141, label="ok", label_dy=-8, color="#16A34A", marker="arrow-green")
    c.arrow(494, 141, 560, 141, label="ok", label_dy=-8, color="#16A34A", marker="arrow-green")
    c.arrow(760, 141, 826, 141, label="fail", label_dy=-8, color="#DC2626", marker="arrow-red")
    c.polyline_arrow([(914, 172), (914, 240), (394, 240), (394, 172)], label="compensate: release reserved stock", label_pos=(650, 258), color="#D97706", marker="arrow-amber")
    c.polyline_arrow([(394, 240), (133, 240), (133, 172)], label="cancel order", label_pos=(250, 258), color="#DC2626", marker="arrow-red")
    c.footer("Choreography = event reactions (low coupling, harder to trace) · Orchestration = central state machine (easier to audit & debug!).")
    c.save(MS / "saga-choreography-vs-orchestration.svg")

    # 5. Transactional Outbox
    c = SvgCanvas(1040, 340, "Transactional Outbox Pattern",
                  "Service writes domain row and outbox event row in ONE local PostgreSQL transaction; relay polls or uses Debezium CDC to publish reliably to Kafka.")
    c.header("Transactional Outbox — Solving the Dual-Write Problem", "Never do `db.save()` + `kafka.send()` separately — a crash between them silently loses/duplicates events!", y=34)
    c.box(36, 128, 180, 68, "Order Service", ["1 local @Transactional"], tone="blue")
    c.panel(272, 78, 300, 186, "Single PostgreSQL TX", fill="#CCFBF1", stroke="#0D9488")
    c.box(296, 114, 252, 54, "orders table", ["INSERT order (PENDING)"], tone="green", shadow=False)
    c.box(296, 182, 252, 54, "outbox_events table", ["INSERT event (NEW)"], tone="amber", shadow=False)
    c.box(634, 128, 170, 68, "Outbox Relay", ["Poller (SKIP LOCKED)", "or Debezium CDC"], tone="purple")
    c.box(864, 128, 140, 68, "Kafka", ["At-least-once", "publish!"], tone="teal")
    c.arrow(216, 162, 296, 141)
    c.arrow(216, 162, 296, 209)
    c.arrow(548, 209, 634, 162, label="read", label_dy=-8)
    c.arrow(804, 162, 864, 162)
    c.footer("Consumer MUST be idempotent (dedupe via processed_event_ids table) because relay retries guarantee at-least-once delivery.")
    c.save(MS / "transactional-outbox-pattern.svg")

    # 6. CQRS
    c = SvgCanvas(1000, 320, "CQRS Read and Write Model Split",
                  "Commands write to normalized transactional PostgreSQL and publish events that asynchronously update a fast read projection.")
    c.header("CQRS — Command Query Responsibility Segregation", "Separate complex write invariants from fast, denormalized read queries", y=34)
    c.box(40, 92, 180, 56, "Command (Write)", ["POST /orders"], tone="blue")
    c.box(290, 92, 200, 56, "Write Service", ["ACID invariants"], tone="green")
    c.database(560, 74, 160, 88, "Write DB (PG)", "Normalized 3NF", tone="teal")
    c.box(40, 202, 180, 56, "Query (Read)", ["GET /dashboard"], tone="purple")
    c.box(290, 202, 200, 56, "Read Service", ["Zero complex joins"], tone="amber")
    c.database(560, 186, 160, 88, "Read Store", "ES / Redis / MV", tone="blue")
    c.box(790, 134, 174, 72, "Async Event Bus", ["Kafka / Projection", "(eventual consistency)"], tone="slate")
    c.arrow(220, 120, 290, 120)
    c.arrow(490, 120, 560, 120)
    c.arrow(720, 120, 790, 158)
    c.arrow(790, 184, 720, 224, dashed=True)
    c.arrow(560, 230, 490, 230)
    c.arrow(290, 230, 220, 230)
    c.footer("Only adopt CQRS when read and write models truly diverge — simple CRUD apps don't need two databases!")
    c.save(MS / "cqrs-read-write-split.svg")

    # 7. Circuit Breaker
    c = SvgCanvas(980, 320, "Circuit Breaker State Machine",
                  "CLOSED normal calls, OPEN fail-fast after error threshold, HALF_OPEN trial probe to verify recovery.")
    c.header("Circuit Breaker State Machine (Resilience4j)", "Stops cascading failures when a downstream service hangs or throws 5xx spikes", y=34)
    c.box(70, 126, 200, 76, "CLOSED", ["Calls flow normally", "Count error/slow rate"], tone="green")
    c.box(390, 126, 200, 76, "OPEN", ["Fail FAST immediately!", "Return fallback / 503"], tone="red")
    c.box(710, 126, 200, 76, "HALF_OPEN", ["Allow N probe calls", "Test recovery"], tone="amber")
    c.arrow(270, 164, 390, 164, label="threshold hit", label_dy=-10, color="#DC2626", marker="arrow-red")
    c.arrow(590, 164, 710, 164, label="wait duration", label_dy=-10, color="#D97706", marker="arrow-amber")
    c.polyline_arrow([(810, 126), (810, 82), (170, 82), (170, 126)], label="probes succeed ✓", label_pos=(490, 78), color="#16A34A", marker="arrow-green")
    c.polyline_arrow([(810, 202), (810, 248), (490, 248), (490, 202)], label="probe fails ✗ (re-open)", label_pos=(650, 266), color="#DC2626", marker="arrow-red")
    c.footer("Combine with: explicit Timeout (first!) + bounded Retry (with backoff + jitter, idempotent ops only!) + Bulkhead isolation.")
    c.save(MS / "circuit-breaker-state-machine.svg")

    # 8. Distributed Tracing
    c = SvgCanvas(1020, 320, "Distributed Tracing Span Waterfall",
                  "Single traceId propagating via W3C traceparent header across Gateway, Order Service, PostgreSQL, Payment Service, and Kafka consumer spans.")
    c.header("Distributed Tracing — OpenTelemetry Span Waterfall (traceId = abc123)", "One traceId propagated via W3C `traceparent` header reveals the exact slow hop across 5 services", y=34)
    bars = [
        ("API Gateway (total)", 260, 680, "slate", "142 ms"),
        ("Order Service", 290, 560, "blue", "118 ms"),
        ("  PG INSERT order", 315, 70, "teal", "8 ms"),
        ("  Payment HTTP call", 400, 390, "red", "94 ms ← bottleneck!"),
        ("Kafka → Notification", 760, 160, "purple", "async 24 ms"),
    ]
    for i, (lbl, bx, bw, tone, ms) in enumerate(bars):
        y = 88 + i * 40
        c.text(44, y + 18, lbl, size=11, weight="600", mono=True)
        c.box(bx, y, bw, 26, ms, [], tone=tone, rx=4, title_size=9.5, shadow=False)
    c.footer("Correlate the 3 pillars: Metrics (something is slow) → Traces (WHICH span is slow) → Structured Logs (WHY it failed).")
    c.save(MS / "distributed-tracing-spans.svg")


if __name__ == "__main__":
    gen_angular_svgs()
    gen_fullstack_flow()
    gen_microservices_svgs()
    print("Generated 17 SVGs (Angular + Full-Stack + Microservices).")
