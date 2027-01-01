# Testing Strategy, Pyramid & All 11 Test Types

| Test Type | What It Verifies | Speed | Cost | Best Layer |
|---|---|---|---|---|
| **Unit** | Single class/function rules & edge cases (mock I/O) | ms | Low | Many (base of pyramid!) |
| **Integration** | Real DB queries, constraints, migrations, Spring wiring, Kafka | s | Med | Focused slice/Testcontainers |
| **Functional** | End-to-end business behavior from API/UI perspective | s | Med | Core workflows |
| **End-to-End (E2E)** | Full browser → API → DB critical user journeys (Playwright) | 10s+ | High | Few critical paths only |
| **Regression** | Existing features stay unbroken after changes | — | — | Automated CI suite |
| **Smoke** | App boots, DB reachable, login works right after deploy | s | Low | Post-deploy gate |
| **Performance / Load / Stress** | Latency at normal RPS / expected peak / breaking point (k6/JMeter) | min | Med | Pre-release on prod-like env |
| **Contract** | Consumer/provider API schema stays compatible (OpenAPI/Pact) | s | Low | Microservices CI |
| **Security** | AuthZ/IDOR, injection, SAST/DAST, dependency CVEs | min | Med | Every PR + scheduled |

> **Remember:** 100% line coverage with zero meaningful assertions proves nothing! Assert **invariants, boundaries, errors, concurrency, and authorization denial (`401`/`403`)**.
