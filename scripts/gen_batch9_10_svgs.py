"""Generate Batch 9 & 10 SVGs: Patterns (2), LLD UML Class Diagrams (12), HLD Architectures (17) = 31 SVGs."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from svg_builder import SvgCanvas

BASE = ROOT / "Java-Full-Stack-Product-Engineering" / "assets"
PAT = BASE / "patterns"
LLD = BASE / "lld"
SD = BASE / "system-design"


def gen_patterns_svgs() -> None:
    c = SvgCanvas(1020, 340, "GoF Design Patterns Map",
                  "Grouped overview of all 21 covered GoF patterns across Creational, Structural, and Behavioral families with Java/Spring usage.")
    c.header("GoF Design Patterns — Quick Selection Map", "Choose patterns to solve a real changeability problem — never force patterns where simple code works", y=34)
    c.box(34, 82, 300, 200, "Creational (5)", ["Singleton · Factory Method", "Abstract Factory · Builder", "Prototype", "Spring: BeanFactory, @Bean"], tone="blue")
    c.box(360, 82, 300, 200, "Structural (7)", ["Adapter · Decorator · Facade", "Proxy · Composite · Bridge", "Flyweight", "Spring: AOP Proxy, RestClient"], tone="teal")
    c.box(686, 82, 300, 200, "Behavioral (9)", ["Strategy · Observer · Command", "Template Method · State · CoR", "Iterator · Mediator · Visitor", "Spring: JdbcTemplate, Events"], tone="green")
    c.footer("Also covered: 10 Enterprise & Architectural Patterns (DI, Repository, UoW, Spec, DTO, MVC, Layered, Hexagonal, Clean, DDD).")
    c.save(PAT / "gof-patterns-overview.svg")

    c2 = SvgCanvas(980, 360, "Hexagonal Clean Architecture Concentric Layers",
                  "Concentric architecture placing pure Domain at the center, Application use cases around it, Ports as interfaces, and Adapters (Web, JPA, Kafka, External HTTP) on the outer ring.")
    c2.header("Hexagonal / Clean Architecture — Dependency Rule", "Dependencies ALWAYS point INWARD: Adapters depend on Ports & Domain — Domain depends on NOTHING", y=34)
    c2.raw('<circle cx="340" cy="200" r="138" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>')
    c2.raw('<circle cx="340" cy="200" r="100" fill="#DBEAFE" stroke="#2563EB" stroke-width="2"/>')
    c2.raw('<circle cx="340" cy="200" r="62" fill="#DCFCE7" stroke="#16A34A" stroke-width="2"/>')
    c2.text(340, 196, "DOMAIN", size=12, weight="700", anchor="middle", color="#14532D")
    c2.text(340, 212, "Entities / Rules", size=9.5, anchor="middle", color="#14532D")
    c2.text(340, 126, "Application / Ports", size=11, weight="700", anchor="middle", color="#1E3A8A")
    c2.text(340, 82, "Adapters (Web · JPA · Kafka)", size=11, weight="700", anchor="middle", color="#78350F")

    c2.panel(520, 82, 424, 232, "Spring Boot Mapping", fill="#F8FAFC", stroke="#CBD5E1")
    c2.box(544, 114, 376, 40, "Driving Adapters → REST Controller, Kafka Consumer", [], tone="amber", title_size=10.2, shadow=False)
    c2.box(544, 166, 376, 40, "Ports (Interfaces) → OrderRepositoryPort, PaymentPort", [], tone="blue", title_size=10.2, shadow=False)
    c2.box(544, 218, 376, 40, "Driven Adapters → JpaOrderRepo, StripeHttpAdapter", [], tone="teal", title_size=10.2, shadow=False)
    c2.box(544, 268, 376, 34, "Pure Java Domain → zero Spring/JPA annotations!", [], tone="green", title_size=10.2, shadow=False)
    c2.footer("Benefit: Swap PostgreSQL/Stripe/REST cleanly and unit-test core domain rules in milliseconds without booting Spring.")
    c2.save(PAT / "hexagonal-clean-architecture.svg")


def gen_lld_uml(filename: str, title: str, subtitle: str, classes: list[tuple[float, float, float, str, str, list[str], list[str], str]], edges: list[tuple[tuple[float, float], tuple[float, float], str, str]]) -> None:
    c = SvgCanvas(1040, 420, title, subtitle)
    c.header(title, subtitle, y=34)
    for x, y, w, name, stereo, fields, methods, tone in classes:
        c.uml_class(x, y, w, name, fields, methods, stereotype=stereo, tone=tone)
    for (x1, y1), (x2, y2), lbl, marker in edges:
        c.arrow(x1, y1, x2, y2, label=lbl, label_dy=-8, marker=marker)
    c.footer("LLD UML Class Diagram · Verified SVG (Zero Mermaid) · Focus on SOLID boundaries, extensibility & thread safety")
    c.save(LLD / filename)


def gen_all_lld_svgs() -> None:
    gen_lld_uml(
        "01-parking-lot-uml.svg",
        "LLD 01 — Parking Lot UML Class Diagram",
        "Multi-floor lot with VehicleType spots, Strategy fee calculation, atomic spot allocation & ticketing",
        [
            (32, 84, 230, "ParkingLot", "", ["-floors: List<Floor>", "-activeTickets: Map"], ["+park(v): Ticket", "+unpark(tId): Receipt"], "blue"),
            (330, 84, 210, "ParkingFloor", "", ["-floorNo: int", "-spots: List<Spot>"], ["+findSpot(type)", "+freeSpot(spot)"], "teal"),
            (610, 84, 210, "ParkingSpot", "", ["-id: String", "-type: SpotType", "-occupied: boolean"], ["+tryAssign(v): boolean", "+release(): void"], "green"),
            (32, 238, 230, "Ticket", "", ["-ticketId: String", "-spotId: String", "-entryTime: Instant"], ["+duration(): Duration"], "amber"),
            (330, 238, 210, "PricingStrategy", "interface", [], ["+fee(t, exit): Money"], "purple"),
            (610, 238, 210, "HourlyPricing", "", ["-rates: Map"], ["+fee(t, exit): Money"], "slate"),
            (850, 84, 160, "Vehicle", "abstract", ["-plate: String", "-type: VehicleType"], [], "slate"),
        ],
        [((262, 136), (330, 136), "1..*", "arrow"), ((540, 136), (610, 136), "1..*", "arrow"),
         ((147, 198), (147, 238), "issues", "arrow"), ((262, 286), (330, 286), "uses", "arrow"),
         ((610, 286), (540, 286), "impl", "uml-triangle"), ((850, 136), (820, 136), "assigned", "arrow")],
    )

    gen_lld_uml(
        "02-library-management-uml.svg",
        "LLD 02 — Library Management System UML",
        "Separating catalog title (Book) from physical copy (BookItem), borrowing loans, reservations & fines",
        [
            (34, 84, 220, "LibraryService", "", ["-catalog: Catalog", "-loans: LoanRepo"], ["+checkout(member,copy)", "+returnBook(copy)"], "blue"),
            (324, 84, 210, "Book (Title)", "", ["-isbn: String", "-title: String"], ["+authors(): List"], "teal"),
            (604, 84, 210, "BookItem (Copy)", "", ["-barcode: String", "-status: ItemStatus"], ["+markLoaned()", "+markAvailable()"], "green"),
            (34, 240, 220, "Member", "", ["-id: String", "-activeLoans: int"], ["+canBorrow(): boolean"], "amber"),
            (324, 240, 210, "Loan", "", ["-dueDate: LocalDate", "-returnedAt: LocalDate"], ["+isOverdue(): boolean"], "purple"),
            (604, 240, 210, "FinePolicy", "interface", [], ["+calculate(days): Money"], "slate"),
        ],
        [((254, 136), (324, 136), "queries", "arrow"), ((534, 136), (604, 136), "1..* copies", "arrow"),
         ((144, 198), (144, 240), "validates", "arrow"), ((254, 288), (324, 288), "creates", "arrow"),
         ((534, 288), (604, 288), "uses", "arrow")],
    )

    gen_lld_uml(
        "03-elevator-system-uml.svg",
        "LLD 03 — Elevator System UML",
        "Controller dispatches requests using pluggable SchedulerStrategy (LOOK/SCAN) across independent ElevatorCars",
        [
            (34, 86, 230, "ElevatorController", "", ["-cars: List<ElevatorCar>", "-scheduler: Scheduler"], ["+request(floor, dir)", "+step(): void"], "blue"),
            (340, 86, 220, "ElevatorCar", "", ["-id: int", "-currentFloor: int", "-state: State"], ["+addStop(floor)", "+moveNext(): void"], "green"),
            (636, 86, 220, "SchedulerStrategy", "interface", [], ["+pickCar(cars, req)"], "purple"),
            (636, 238, 220, "NearestLookScheduler", "", [], ["+pickCar(cars, req)"], "teal"),
            (340, 238, 220, "Request", "record", ["floor: int", "direction: Direction"], [], "amber"),
        ],
        [((264, 138), (340, 138), "1..*", "arrow"), ((264, 174), (636, 138), "uses", "arrow"),
         ((746, 238), (746, 162), "impl", "uml-triangle"), ((450, 198), (450, 238), "queues", "arrow")],
    )

    gen_lld_uml(
        "04-movie-booking-uml.svg",
        "LLD 04 — Movie Ticket Booking UML",
        "Preventing double-booking via SeatLock with TTL expiry before Payment confirmation creates Booking",
        [
            (30, 84, 210, "BookingService", "", ["-seatLock: SeatLockMgr", "-payments: PaymentPort"], ["+holdSeats(show,ids)", "+confirm(bookingId)"], "blue"),
            (310, 84, 210, "Show", "", ["-showId: String", "-startTime: Instant"], ["+seats(): List"], "teal"),
            (590, 84, 220, "ShowSeat", "", ["-seatNo: String", "-status: SeatStatus"], ["+lock() / +book()"], "green"),
            (30, 240, 210, "SeatLockManager", "", ["-locks: Map<Key,Lock>"], ["+acquire(ttl): boolean", "+releaseExpired()"], "red"),
            (310, 240, 210, "Booking", "", ["-id: String", "-state: BookingState"], ["+confirm() / +expire()"], "amber"),
            (590, 240, 220, "PaymentService", "", [], ["+charge(amt, key)"], "purple"),
        ],
        [((240, 136), (310, 136), "reads", "arrow"), ((520, 136), (590, 136), "1..*", "arrow"),
         ((135, 198), (135, 240), "locks", "arrow"), ((240, 288), (310, 288), "creates", "arrow"),
         ((520, 288), (590, 288), "pays", "arrow")],
    )

    gen_lld_uml(
        "05-splitwise-uml.svg",
        "LLD 05 — Splitwise Expense Sharing UML",
        "Strategy-based Split calculators (Equal, Exact, Percent) + net balance ledger & greedy settlement minimizer",
        [
            (34, 84, 230, "ExpenseService", "", ["-ledger: BalanceSheet", "-splitters: Map"], ["+addExpense(req)", "+settle(from,to,amt)"], "blue"),
            (334, 84, 220, "SplitStrategy", "interface", [], ["+compute(total, inputs)"], "purple"),
            (634, 84, 220, "Equal / Exact / Pct", "", [], ["+compute(...)"], "teal"),
            (34, 240, 230, "BalanceSheet", "", ["-net: Map<Pair,Money>"], ["+record(payer, owe)", "+getBalances(user)"], "green"),
            (334, 240, 220, "DebtSimplifier", "", [], ["+minTransfers(net)"], "amber"),
        ],
        [((264, 136), (334, 136), "uses", "arrow"), ((634, 136), (554, 136), "impl", "uml-triangle"),
         ((149, 198), (149, 240), "updates", "arrow"), ((264, 288), (334, 288), "simplifies", "arrow")],
    )

    gen_lld_uml(
        "06-food-delivery-uml.svg",
        "LLD 06 — Food Delivery System UML",
        "Order state machine, Restaurant catalog, Cart, DeliveryPartner assignment strategy & event notifications",
        [
            (30, 84, 210, "OrderService", "", ["-orders: Map", "-matcher: PartnerMatch"], ["+placeOrder(cart)", "+updateStatus(id,st)"], "blue"),
            (310, 84, 210, "Order", "", ["-id: String", "-state: OrderState"], ["+transition(next)"], "amber"),
            (590, 84, 210, "Restaurant", "", ["-id: String", "-menu: List<MenuItem>"], ["+isOpen(): boolean"], "teal"),
            (30, 240, 210, "DeliveryMatcher", "interface", [], ["+assign(order, pool)"], "purple"),
            (310, 240, 210, "DeliveryPartner", "", ["-id: String", "-loc: GeoPoint"], ["+accept(orderId)"], "green"),
            (590, 240, 210, "OrderObserver", "interface", [], ["+onStatus(order)"], "slate"),
        ],
        [((240, 136), (310, 136), "manages", "arrow"), ((520, 136), (590, 136), "from", "arrow"),
         ((135, 198), (135, 240), "uses", "arrow"), ((240, 288), (310, 288), "picks", "arrow"),
         ((520, 288), (590, 288), "notifies", "arrow")],
    )

    gen_lld_uml(
        "07-notification-system-uml.svg",
        "LLD 07 — Notification System UML",
        "Multi-channel dispatcher (Email, SMS, Push) with Template renderer, user preferences, retries & DLQ port",
        [
            (34, 84, 230, "NotificationService", "", ["-channels: Map", "-prefs: PrefRepo"], ["+send(req): Result"], "blue"),
            (334, 84, 220, "NotificationChannel", "interface", [], ["+type()", "+deliver(msg)"], "purple"),
            (634, 84, 220, "Email / Sms / Push", "", ["-providerClient"], ["+deliver(msg)"], "green"),
            (34, 240, 230, "TemplateRenderer", "", ["-templates: Map"], ["+render(id, vars)"], "teal"),
            (334, 240, 220, "RetryPolicy", "", ["-maxAttempts: int", "-backoffMs: long"], ["+executeWithRetry(fn)"], "amber"),
        ],
        [((264, 136), (334, 136), "routes", "arrow"), ((634, 136), (554, 136), "impl", "uml-triangle"),
         ((149, 198), (149, 240), "renders", "arrow"), ((264, 288), (334, 288), "guards", "arrow")],
    )

    gen_lld_uml(
        "08-payment-system-uml.svg",
        "LLD 08 — Payment System UML",
        "IdempotencyStore + PaymentStateMachine + GatewayAdapter + Immutable LedgerRecorder",
        [
            (30, 84, 220, "PaymentService", "", ["-idemp: IdempStore", "-gateway: GatewayPort"], ["+charge(cmd, key)", "+refund(txnId, amt)"], "blue"),
            (320, 84, 220, "Payment", "", ["-id: String", "-state: PayState"], ["+authorize()", "+capture() / +fail()"], "amber"),
            (610, 84, 220, "PaymentGateway", "interface", [], ["+process(req)"], "purple"),
            (30, 240, 220, "IdempotencyStore", "", ["-records: Map/DB"], ["+getOrLock(key)"], "red"),
            (320, 240, 220, "LedgerRecorder", "", [], ["+append(debit, credit)"], "green"),
            (610, 240, 220, "Stripe / MockAdapter", "", [], ["+process(req)"], "teal"),
        ],
        [((250, 136), (320, 136), "updates", "arrow"), ((540, 136), (610, 136), "calls", "arrow"),
         ((140, 198), (140, 240), "checks", "arrow"), ((250, 288), (320, 288), "records", "arrow"),
         ((720, 240), (720, 162), "impl", "uml-triangle")],
    )

    gen_lld_uml(
        "09-rate-limiter-uml.svg",
        "LLD 09 — Rate Limiter UML",
        "Strategy-based algorithms: Token Bucket, Leaky Bucket, Sliding Window Counter with injectable Clock",
        [
            (34, 86, 220, "RateLimiter", "interface", [], ["+allow(clientKey): bool"], "purple"),
            (330, 86, 240, "TokenBucketLimiter", "", ["-cap: long", "-refillPerSec: double"], ["+allow(clientKey): bool"], "green"),
            (640, 86, 240, "SlidingWindowLimiter", "", ["-windowMs: long", "-limit: int"], ["+allow(clientKey): bool"], "blue"),
            (330, 238, 240, "Clock", "interface", [], ["+nowMillis(): long"], "amber"),
            (640, 238, 240, "RateLimitFilter", "", ["-limiter: RateLimiter"], ["+handleRequest(req)"], "teal"),
        ],
        [((330, 138), (254, 138), "impl", "uml-triangle"), ((640, 122), (254, 108), "impl", "uml-triangle"),
         ((450, 198), (450, 238), "injects", "arrow"), ((640, 280), (144, 164), "uses", "arrow")],
    )

    gen_lld_uml(
        "10-logging-framework-uml.svg",
        "LLD 10 — Logging Framework UML",
        "Chain of Responsibility / Level filtering + Formatter strategy + pluggable Appenders (Console, File, Async)",
        [
            (34, 86, 210, "Logger", "", ["-level: LogLevel", "-appenders: List"], ["+info(msg)", "+error(msg, ex)"], "blue"),
            (320, 86, 220, "LogAppender", "interface", [], ["+append(event)"], "purple"),
            (614, 86, 230, "Console / File / Async", "", ["-formatter: Formatter"], ["+append(event)"], "green"),
            (34, 240, 210, "LogEvent", "record", ["time, level, thread", "logger, message, ex"], [], "amber"),
            (320, 240, 220, "LogFormatter", "interface", [], ["+format(event): String"], "teal"),
        ],
        [((244, 138), (320, 138), "dispatches", "arrow"), ((614, 138), (540, 138), "impl", "uml-triangle"),
         ((139, 198), (139, 240), "builds", "arrow"), ((614, 286), (540, 286), "uses", "arrow")],
    )

    gen_lld_uml(
        "11-cab-booking-uml.svg",
        "LLD 11 — Cab Booking (Uber Core) UML",
        "Rider/Driver location index, MatchingStrategy, PricingStrategy (surge), and Trip state machine",
        [
            (30, 84, 215, "RideService", "", ["-matcher: MatchStrategy", "-pricer: FareStrategy"], ["+requestRide(r,src,dst)", "+endTrip(tripId)"], "blue"),
            (315, 84, 215, "Trip", "", ["-id: String", "-state: TripState"], ["+assign(d)", "+start() / +complete()"], "amber"),
            (600, 84, 220, "Driver", "", ["-id: String", "-loc: GeoPoint", "-free: boolean"], ["+tryReserve(): boolean"], "green"),
            (30, 240, 215, "MatchStrategy", "interface", [], ["+findDriver(src, pool)"], "purple"),
            (315, 240, 215, "FareStrategy", "interface", [], ["+estimate(dist,surge)"], "teal"),
        ],
        [((245, 136), (315, 136), "creates", "arrow"), ((530, 136), (600, 136), "locks", "arrow"),
         ((137, 198), (137, 240), "uses", "arrow"), ((245, 288), (315, 288), "uses", "arrow")],
    )

    gen_lld_uml(
        "12-inventory-management-uml.svg",
        "LLD 12 — Inventory Management UML",
        "SKU stock reservations (available vs reserved), warehouse allocation, optimistic version guard & audit log",
        [
            (30, 84, 230, "InventoryService", "", ["-repo: StockRepo", "-allocator: AllocPolicy"], ["+reserve(sku,qty,key)", "+commit / +release"], "blue"),
            (330, 84, 220, "WarehouseStock", "", ["-sku: String", "-available / reserved", "-version: long"], ["+reserve(q)", "+release(q)"], "green"),
            (620, 84, 220, "Reservation", "", ["-id: String", "-expiresAt: Instant"], ["+markCommitted()"], "amber"),
            (30, 240, 230, "AllocationPolicy", "interface", [], ["+chooseWarehouse(sku)"], "purple"),
            (330, 240, 220, "StockMovementLog", "", ["-delta: int", "-reason: String"], ["+record()"], "teal"),
        ],
        [((260, 136), (330, 136), "updates", "arrow"), ((550, 136), (620, 136), "tracks", "arrow"),
         ((145, 198), (145, 240), "uses", "arrow"), ((440, 198), (440, 240), "audits", "arrow")],
    )


def gen_hld_svg(filename: str, title: str, subtitle: str, nodes: list[tuple[float, float, float, float, str, list[str], str]], arrows: list[tuple[float, float, float, float, str]]) -> None:
    c = SvgCanvas(1040, 350, title, subtitle)
    c.header(title, subtitle, y=34)
    for x, y, w, h, t, lines, tone in nodes:
        c.box(x, y, w, h, t, lines, tone=tone, title_size=11, line_size=9.5, shadow=False)
    for x1, y1, x2, y2, lbl in arrows:
        c.arrow(x1, y1, x2, y2, label=lbl, label_dy=-8)
    c.footer("HLD Architecture Diagram · Verified SVG (Zero Mermaid) · See matching guide for math, schema, APIs & failure modes")
    c.save(SD / filename)


def gen_all_hld_svgs() -> None:
    # CAP / PACELC
    c = SvgCanvas(1020, 330, "CAP and PACELC Theorems",
                  "Decision tree: when a network partition happens choose Consistency or Availability; otherwise choose Latency or Consistency.")
    c.header("CAP & PACELC Theorems — Distributed Trade-Off Guide", "Networks ALWAYS partition eventually — design explicitly for P, and tune E for normal latency vs. consistency", y=34)
    c.box(400, 74, 220, 48, "Network Partition (P)?", [], tone="amber", title_size=12)
    c.box(90, 166, 200, 62, "CP (Consistency)", ["Reject/block stale writes", "Banking · Locks · etcd"], tone="blue")
    c.box(320, 166, 200, 62, "AP (Availability)", ["Serve stale if needed", "DNS · Cart · Feeds"], tone="green")
    c.box(640, 166, 310, 62, "Else (Normal Operation)", ["PC/EC: PG Sync / Spanner", "PA/EL: Dynamo / Cassandra"], tone="purple")
    c.arrow(460, 122, 190, 166, label="Yes (P) → C", label_dy=-8)
    c.arrow(490, 122, 420, 166, label="Yes (P) → A", label_dy=-8)
    c.arrow(560, 122, 795, 166, label="No (E) → L vs C", label_dy=-8)
    c.badge(180, 256, "Avoid saying 'My DB is CA' — single-node RDBMS isn't partition-tolerant across regions!", tone="red", w=660)
    c.footer("PACELC by Daniel Abadi extends CAP to explain real-world systems even when the network is healthy.")
    c.save(SD / "hld-cap-pacelc.svg")

    specs = [
        ("hld-01-url-shortener.svg", "HLD 01 — URL Shortener", "Read-heavy (100:1) · Base62 ID range / KGS · Redis cache-aside · 301 vs 302 redirect analytics",
         [(30,130,140,68,"Client / CDN",["GET /aB3x9"], "purple"), (215,130,165,68,"API Gateway",["Rate limit + LB"], "amber"),
          (425,130,175,68,"Redirect / Write Svc",["Base62 + KGS"], "blue"), (645,78,165,60,"Redis Cache",["hot short codes"], "red"),
          (645,182,165,60,"PostgreSQL (Sharded)",["code → long_url"], "teal"), (855,130,155,68,"Kafka → Clicks",["async analytics"], "green")],
         [(170,164,215,164,""), (380,164,425,164,""), (600,150,645,108,"hit?"), (600,178,645,212,"miss"), (600,164,855,164,"async")]),
        ("hld-02-whatsapp.svg", "HLD 02 — WhatsApp Messaging", "Persistent WebSockets · Connection Gateways · Session Router · Cassandra/ScyllaDB · Push offline delivery",
         [(30,130,135,68,"Mobile Clients",["E2EE + WS"], "purple"), (210,130,170,68,"Chat Gateway",["Stateful WS nodes"], "amber"),
          (425,130,175,68,"Chat Router Svc",["Online lookup"], "blue"), (645,78,165,60,"Redis Presence",["user → gw_node"], "red"),
          (645,182,165,60,"Message Store",["Wide-column / shard"], "teal"), (855,130,155,68,"Push / Media S3",["APNs / FCM / Blob"], "green")],
         [(165,164,210,164,""), (380,164,425,164,""), (600,150,645,108,""), (600,178,645,212,"persist"), (810,164,855,164,"offline")]),
        ("hld-03-instagram.svg", "HLD 03 — Instagram Photo Feed", "Pre-signed S3 uploads · Hybrid fan-out (push normal, pull celebrity) · CDN media · Redis feed timeline",
         [(30,130,135,68,"Client + CDN",["Img / Video"], "purple"), (210,130,170,68,"API Gateway",["Auth + Feed"], "amber"),
          (425,130,175,68,"Post / Feed Svc",["Hybrid fan-out"], "blue"), (645,78,165,60,"Redis Timelines",["ZSET post IDs"], "red"),
          (645,182,165,60,"PG + Shards",["Users / Posts / Graph"], "teal"), (855,130,155,68,"Kafka + Workers",["Resize + Fan-out"], "green")],
         [(165,164,210,164,""), (380,164,425,164,""), (600,150,645,108,""), (600,178,645,212,""), (810,164,855,164,"")]),
        ("hld-04-youtube.svg", "HLD 04 — YouTube Video Platform", "Chunked upload → Object Storage → Transcode DAG (HLS/DASH ABR) → Global CDN edge playback",
         [(30,130,135,68,"Uploader / Viewer",["HLS ABR"], "purple"), (210,130,170,68,"Upload / Meta API",["Resumable chunks"], "amber"),
          (425,78,175,60,"Raw S3 + Queue",["Video jobs"], "blue"), (425,182,175,60,"Metadata DB",["Sharded SQL + Cache"], "teal"),
          (645,78,165,60,"Transcode Farm",["240p..4K segments"], "green"), (855,130,155,68,"CDN Edge Cache",["Low-latency stream"], "red")],
         [(165,164,210,164,""), (380,150,425,108,""), (380,178,425,212,""), (600,108,645,108,""), (810,108,855,154,"")]),
        ("hld-05-netflix.svg", "HLD 05 — Netflix Streaming & Discovery", "Control Plane (Spring/cloud APIs, recs, profiles) vs. Data Plane (Open Connect CDN appliances near ISPs)",
         [(30,130,135,68,"TV / Browser",["Adaptive player"], "purple"), (210,130,170,68,"API Edge / Zuul",["Auth + Routing"], "amber"),
          (425,78,175,60,"Playback & DRM",["Manifest + License"], "blue"), (425,182,175,60,"Recs & Catalog",["Kafka → Offline ML"], "teal"),
          (645,78,165,60,"OCA CDN Appliances",["ISP-local video"], "green"), (645,182,165,60,"EVCache / Cassandra",["Bookmarks/History"], "red")],
         [(165,164,210,164,""), (380,150,425,108,""), (380,178,425,212,""), (600,108,645,108,"stream"), (600,212,645,212,"")]),
        ("hld-06-uber.svg", "HLD 06 — Uber Geospatial Dispatch", "Frequent driver GPS pings → H3 / Geohash index → Dispatch Matcher → Trip DB + Surge + Pricing",
         [(30,130,135,68,"Rider / Driver",["GPS 4s pings"], "purple"), (210,130,170,68,"Gateway / WS",["Auth + Rate limit"], "amber"),
          (425,78,175,60,"Location Service",["H3/Geohash in Redis"], "red"), (425,182,175,60,"Dispatch / Trip Svc",["Atomic driver lock"], "blue"),
          (645,130,165,68,"PG + Event Log",["Trips + Payments"], "teal"), (855,130,155,68,"Surge / ETA Svc",["Zone supply/demand"], "green")],
         [(165,164,210,164,""), (380,150,425,108,""), (380,178,425,212,""), (600,164,645,164,""), (810,164,855,164,"")]),
        ("hld-07-ecommerce.svg", "HLD 07 — E-Commerce Platform", "Catalog Search (OpenSearch) · Cart (Redis) · Orders/Inventory (PG + Saga/Outbox) · Payments",
         [(30,130,135,68,"Angular / Mobile",["HTTPS"], "purple"), (210,130,170,68,"API Gateway",["Auth + Rate limit"], "amber"),
          (425,78,175,60,"Catalog / Search",["OpenSearch + CDN"], "teal"), (425,182,175,60,"Cart & Checkout",["Redis + Order Svc"], "blue"),
          (645,130,165,68,"PG + Outbox",["ACID stock reserve"], "green"), (855,130,155,68,"Kafka → Pay/Ship",["Saga choreography"], "red")],
         [(165,164,210,164,""), (380,150,425,108,""), (380,178,425,212,""), (600,196,645,164,""), (810,164,855,164,"")]),
        ("hld-08-banking-payment.svg", "HLD 08 — Banking & Payment System", "Double-entry immutable ledger · Idempotency keys · Fraud check · Outbox · Reconciliation jobs",
         [(30,130,135,68,"Client / Partner",["Idempotency-Key"], "purple"), (210,130,170,68,"Edge / mTLS GW",["WAF + Rate limit"], "amber"),
          (425,130,175,68,"Payment Orch.",["State machine"], "blue"), (645,78,165,60,"Fraud / Risk",["Rules + Scoring"], "red"),
          (645,182,165,60,"PG Ledger (ACID)",["Double-entry rows"], "teal"), (855,130,155,68,"PSP + Recon",["Retries + DLT"], "green")],
         [(165,164,210,164,""), (380,164,425,164,""), (600,150,645,108,""), (600,178,645,212,""), (810,164,855,164,"")]),
        ("hld-09-notification.svg", "HLD 09 — Notification Platform", "Priority Kafka topics · User prefs + rate cap · Email/SMS/Push workers · Retry + DLT · Delivery logs",
         [(30,130,135,68,"Upstream Svcs",["Events / API"], "purple"), (210,130,170,68,"Notif API / Ingest",["Validate + Prefs"], "amber"),
          (425,130,175,68,"Kafka Topics",["otp / txn / promo"], "blue"), (645,78,165,60,"Email/SMS Workers",["SES · Twilio"], "green"),
          (645,182,165,60,"Push Workers",["FCM · APNs"], "teal"), (855,130,155,68,"DLT + Audit Log",["Retry + Replay"], "red")],
         [(165,164,210,164,""), (380,164,425,164,""), (600,150,645,108,""), (600,178,645,212,""), (810,164,855,164,"")]),
        ("hld-10-chat-application.svg", "HLD 10 — Real-Time Chat Application", "1:1 & group channels · Redis Pub/Sub / Kafka fan-out · Cursor pagination history · Read receipts",
         [(30,130,135,68,"Web / Mobile",["WebSocket"], "purple"), (210,130,170,68,"WS Fleet + LB",["Sticky/Stateless"], "amber"),
          (425,130,175,68,"Channel Service",["Group fan-out"], "blue"), (645,78,165,60,"Redis Pub/Sub",["Live broadcast"], "red"),
          (645,182,165,60,"History DB",["(channel_id, msg_id)"], "teal"), (855,130,155,68,"Search / Push",["Async indexing"], "green")],
         [(165,164,210,164,""), (380,164,425,164,""), (600,150,645,108,""), (600,178,645,212,""), (810,164,855,164,"")]),
        ("hld-11-food-delivery.svg", "HLD 11 — Food Delivery Platform", "Geo restaurant search · Order Saga · Courier live tracking · ETA estimation · Order status push",
         [(30,130,135,68,"Customer/Courier",["HTTPS + WS"], "purple"), (210,130,170,68,"API Gateway",["Auth + Routing"], "amber"),
          (425,78,175,60,"Menu / Geo Search",["ES + Redis"], "teal"), (425,182,175,60,"Order & Dispatch",["State Machine"], "blue"),
          (645,130,165,68,"PG + Kafka",["Orders + Events"], "green"), (855,130,155,68,"ETA / Tracking",["Live map pings"], "red")],
         [(165,164,210,164,""), (380,150,425,108,""), (380,178,425,212,""), (600,196,645,164,""), (810,164,855,164,"")]),
        ("hld-12-ticket-booking.svg", "HLD 12 — Ticket Booking (High-Contention)", "Virtual waiting queue · Redis TTL seat holds · DB conditional unique booking · Payment Saga",
         [(30,130,135,68,"Flash Sale Users",["Spiky traffic"], "purple"), (210,130,170,68,"Waiting Room",["Token admission"], "amber"),
          (425,130,175,68,"Booking Service",["Hold → Confirm"], "blue"), (645,78,165,60,"Redis Seat Holds",["SET NX EX 600"], "red"),
          (645,182,165,60,"PG Bookings",["Unique(show,seat)"], "teal"), (855,130,155,68,"Payment + Ticket",["QR + Email"], "green")],
         [(165,164,210,164,""), (380,164,425,164,""), (600,150,645,108,""), (600,178,645,212,""), (810,164,855,164,"")]),
        ("hld-13-distributed-rate-limiter.svg", "HLD 13 — Distributed Rate Limiter", "Edge Gateway middleware · Atomic Redis Lua Token Bucket / Sliding Window · Fail-open vs fail-closed",
         [(30,130,135,68,"API Clients",["IP / API Key / User"], "purple"), (210,130,170,68,"API Gateway",["Local L1 + RL"], "amber"),
          (425,130,190,68,"Redis Cluster (Lua)",["Atomic check+decr"], "red"), (660,130,165,68,"Backend Svcs",["Protected APIs"], "green"),
          (860,130,150,68,"Config / Rules",["Dynamic tiers"], "blue")],
         [(165,164,210,164,""), (380,164,425,164,"Lua atomic"), (615,164,660,164,"200 ok"), (825,164,860,164,"")]),
        ("hld-14-file-storage.svg", "HLD 14 — File Storage (Dropbox / Drive)", "Block-level chunking & content-hash dedup · Pre-signed S3 uploads · Metadata PG · Sync notifications",
         [(30,130,135,68,"Desktop / Web",["4MB chunks + SHA"], "purple"), (210,130,170,68,"Metadata API",["Version + ACLs"], "amber"),
          (425,78,175,60,"Block Storage S3",["Encrypted chunks"], "green"), (425,182,175,60,"Metadata DB (PG)",["Files/Blocks/ACL"], "teal"),
          (645,130,175,68,"Sync / Long-Poll",["Delta events"], "blue"), (860,130,150,68,"Offline Workers",["Virus scan/thumb"], "red")],
         [(165,164,210,164,""), (380,150,425,108,"pre-sign"), (380,178,425,212,""), (600,164,645,164,""), (820,164,860,164,"")]),
        ("hld-15-search-autocomplete.svg", "HLD 15 — Search Autocomplete", "Prefix Trie in memory (top-k cached per node) · Offline Kafka/batch popularity rebuild · CDN edge cache",
         [(30,130,135,68,"Browser Typing",["debounce 150ms"], "purple"), (210,130,170,68,"CDN / Edge",["Popular prefixes"], "amber"),
          (425,78,175,60,"Trie Read Fleet",["In-mem top-10/node"], "green"), (425,182,175,60,"Query Logs (Kafka)",["Search events"], "blue"),
          (645,130,175,68,"Batch Aggregator",["Decay + Top-K"], "teal"), (860,130,150,68,"Trie Snapshot",["Zero-downtime swap"], "red")],
         [(165,164,210,164,""), (380,150,425,108,"<50ms"), (380,178,425,212,"async"), (600,196,645,164,""), (820,164,860,164,"")]),
        ("hld-16-logging-monitoring.svg", "HLD 16 — Logging & Monitoring Platform", "OTel agents → Kafka buffer → Hot/Warm/Cold storage (Loki/OpenSearch + TSDB) → Alerting & Dashboards",
         [(30,130,135,68,"Microservices",["Logs/Metrics/Traces"], "purple"), (210,130,170,68,"OTel Collector",["Batch + Scrub PII"], "amber"),
          (425,130,175,68,"Kafka Buffer",["Absorb spikes"], "blue"), (645,78,165,60,"Log Index / S3",["Hot ES → Cold S3"], "teal"),
          (645,182,165,60,"TSDB (Metrics)",["Prometheus/Mimir"], "green"), (855,130,155,68,"Grafana + Alerts",["SLO burn alerts"], "red")],
         [(165,164,210,164,""), (380,164,425,164,""), (600,150,645,108,""), (600,178,645,212,""), (810,164,855,164,"")]),
    ]
    for args in specs:
        gen_hld_svg(*args)


if __name__ == "__main__":
    gen_patterns_svgs()
    gen_all_lld_svgs()
    gen_all_hld_svgs()
    print("Generated 31 SVGs (2 Patterns + 12 LLD + 17 HLD).")
