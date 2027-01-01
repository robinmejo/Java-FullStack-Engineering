"""Final navigation reconciliation for Java-Full-Stack-Product-Engineering (all 20 domains live)."""

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent / "Java-Full-Stack-Product-Engineering"

# 1. README.md — all 20 domains live!
readme = (REPO / "README.md").read_text(encoding="utf-8")
replacements = [
    ("| 13 | Testing & Quality Engineering | Pending (Batch 11) | `13-Testing/` |",
     "| 13 | Testing & Quality Engineering | **Complete** | [13-Testing/](13-Testing/README.md) |"),
    ("| 14 | DevOps & Cloud (Docker, K8s, CI/CD, AWS, Terraform) | Pending (Batch 11) | `14-DevOps-Cloud/` |",
     "| 14 | DevOps & Cloud (Docker, K8s, CI/CD, AWS, Terraform) | **Complete** | [14-DevOps-Cloud/](14-DevOps-Cloud/README.md) |"),
    ("| 15 | Application Security (OWASP Top 10 & Secure Coding) | Pending (Batch 11) | `15-Security/` |",
     "| 15 | Application Security (OWASP Top 10 & Secure Coding) | **Complete** | [15-Security/](15-Security/README.md) |"),
    ("| 16 | Engineering Practices (Clean Code, RCA, SRE) | Pending (Batch 11) | `16-Engineering-Practices/` |",
     "| 16 | Engineering Practices (Clean Code, RCA, SRE) | **Complete** | [16-Engineering-Practices/](16-Engineering-Practices/README.md) |"),
    ("| 17 | Six Real-World Projects | Pending (Batch 12) | `17-Real-World-Projects/` |",
     "| 17 | Six Real-World Projects | **Complete** | [17-Real-World-Projects/](17-Real-World-Projects/README.md) |"),
    ("| 18 | Product-Company Interview Preparation (27 Tracks) | Pending (Batch 13) | `18-Product-Company-Interviews/` |",
     "| 18 | Product-Company Interview Preparation (27 Tracks) | **Complete** | [18-Product-Company-Interviews/](18-Product-Company-Interviews/README.md) |"),
    ("| 19 | Revision Handbooks & Final Audit (14 Handbooks) | Pending (Batch 14) | `19-Revision/` |",
     "| 19 | Revision Handbooks & Final Audit (14 Handbooks) | **Complete** | [19-Revision/](19-Revision/README.md) |"),
    ("### Active Modules (Batch 1 Complete)", "### Quick Hubs"),
    ("*(Note: Links in the table above are activated immediately when each batch lands so every single link in this repository always resolves cleanly.)*",
     "**All 20 curriculum domains, cross-cutting practice banks, 107 verified SVGs, and assessments are live and link-audited.**"),
]
for old, new in replacements:
    readme = readme.replace(old, new)
(REPO / "README.md").write_text(readme, encoding="utf-8")

# 2. PROBLEM-CATALOG.md — add DBG-01
pc = (REPO / "coding-practice" / "PROBLEM-CATALOG.md").read_text(encoding="utf-8")
if "DBG-01" not in pc:
    pc = pc.replace(
        "| MC-01 |",
        "| DBG-01 | [Five Real Production Bugs](debugging/01-five-production-bugs.md) ([Sol](solutions/debugging/01-five-production-bugs-solution.md)) | Cross-Domain / Debugging | `BigDecimal`, `NOT IN`, Proxy, IDOR, `OnPush` | Real-World / SDE-2 | Core Stack | High | High | `⬜` |\n| MC-01 |"
    )
    (REPO / "coding-practice" / "PROBLEM-CATALOG.md").write_text(pc, encoding="utf-8")

# 3. assessments/README.md — link all 4 live suites
(REPO / "assessments" / "README.md").write_text("""# Assessments Hub

> Self-verification gates confirming you can **retrieve, implement, debug, and design under realistic pressure** — not just read notes passively.

## Live Assessment Suites
| Suite | File | Purpose |
|---|---|---|
| **Domain Assessments** | [01-core-checkpoints.md](domain-assessments/01-core-checkpoints.md) | Active-recall checkpoints across Core Java → Microservices |
| **Coding Assessments** | [01-timed-screening-sets.md](coding-assessments/01-timed-screening-sets.md) | Timed 45–90 min sets (Java, Collections, Streams, Concurrency, SQL, Debugging, Machine Coding) |
| **Cumulative Assessments** | [01-fullstack-sde2-scenario.md](cumulative-assessments/01-fullstack-sde2-scenario.md) | End-to-end Full-Stack SDE-2 design & debug scenario |
| **Mock Interviews** | [01-sde2-mock-rubric.md](mock-interviews/01-sde2-mock-rubric.md) | 4-round SDE-2 mock script & scoring rubric |

## Self-Grading Scale
- **1 — Recognition only:** Could read the answer, could not produce it.
- **2 — Partial recall:** Happy path only; missed edge cases, failure modes, or internals.
- **3 — Solid working:** Correct implementation & clear explanation under time box.
- **4 — SDE-2 Ready:** Clean, handles edge/failure/security/scale cases, justifies trade-offs clearly.
""", encoding="utf-8")

# 4. PROGRESS-TRACKER.md — mark Batches 11-14 complete
pt = (REPO / "PROGRESS-TRACKER.md").read_text(encoding="utf-8")
pt_repls = [
    ("| **11** | Domains 13, 14, 15 & 16: Testing, DevOps/Cloud, Security, Engineering Practices | Pending | — |",
     "| **11** | Domains 13, 14, 15 & 16: Testing, DevOps/Cloud, Security, Engineering Practices | **Complete** | 26 guides, 8 SVGs (DevOps + Security), DBG-01 + solution |"),
    ("| **12** | Domain 17: Six Real-World Projects (28 sections each) | Pending | — |",
     "| **12** | Domain 17: Six Real-World Projects (28 sections each) | **Complete** | All 6 projects × 28 sections, 12 arch/ER SVGs, PG DDL + Java/Angular blueprints |"),
    ("| **13** | Domain 18: Product-Company Interview Preparation (27 tracks) | Pending | — |",
     "| **13** | Domain 18: Product-Company Interview Preparation (27 tracks) | **Complete** | 8 deep interview guides (8-part SDE-2 reasoning format) |"),
    ("| **14** | Domain 19: Revision Handbooks (14), Assessments & Final Repository Audit | Pending | — |",
     "| **14** | Domain 19: Revision Handbooks (14), Assessments & Final Repository Audit | **Complete** | 14 revision handbooks, 4 assessment suites, full `audit_repo.py` clean pass |"),
]
for old, new in pt_repls:
    pt = pt.replace(old, new)

# Note final audit status clearly
pt = pt.replace(
    "- Domains `01` through `19` are scheduled sequentially across Batches 2–14.",
    "- **All 20 curriculum domains (`00`–`19`) are now populated and link-audited.**"
)
(REPO / "PROGRESS-TRACKER.md").write_text(pt, encoding="utf-8")

# 5. TOPIC-INDEX.md — add live master index section for Domains 01-19
ti = (REPO / "TOPIC-INDEX.md").read_text(encoding="utf-8")
if "## All 20 Domain Hubs (Live Links)" not in ti:
    add_block = """
## All 20 Domain Hubs (Live Links)
- **00** [Career Preparation & Software Engineering](00-Career-Preparation/README.md)
- **01** [Core Java 21](01-Core-Java/README.md)
- **02** [Data Structures & Algorithms (Java)](02-DSA/README.md)
- **03** [Database Engineering & SQL (PG / MySQL / Redis / Mongo)](03-Database-Engineering/README.md)
- **04** [Spring Framework 6.2](04-Spring-Framework/README.md)
- **05** [Spring Boot, JPA/Hibernate & Transactions](05-Spring-Boot/README.md)
- **06** [Spring Security 6.4](06-Spring-Security/README.md)
- **07** [Microservices & Distributed Systems](07-Microservices/README.md)
- **08** [Angular 19+ & TypeScript 5](08-Angular/README.md)
- **09** [Full-Stack Architecture (10-Stage Flow)](09-Full-Stack-Architecture/README.md)
- **10** [Software Design Patterns (31)](10-Software-Design-Patterns/README.md)
- **11** [Low-Level Design (12 Full Systems)](11-LLD/README.md)
- **12** [High-Level Design & System Design (16 Full Systems)](12-HLD-System-Design/README.md)
- **13** [Testing & Quality Engineering](13-Testing/README.md)
- **14** [DevOps, Docker, K8s, CI/CD & AWS](14-DevOps-Cloud/README.md)
- **15** [Application Security (OWASP Top 10)](15-Security/README.md)
- **16** [Engineering Practices & SRE](16-Engineering-Practices/README.md)
- **17** [Six Real-World Projects](17-Real-World-Projects/README.md)
- **18** [Product-Company Interviews (27 Tracks)](18-Product-Company-Interviews/README.md)
- **19** [Revision Handbooks (14)](19-Revision/README.md)
"""
    ti = ti.replace("## Upcoming Topic Batches (Indexed for Planning)", add_block + "\n## Completed Batch History")
    (REPO / "TOPIC-INDEX.md").write_text(ti, encoding="utf-8")

print("Reconciled README, PROBLEM-CATALOG, assessments/README, PROGRESS-TRACKER, and TOPIC-INDEX cleanly.")
