"""Generate Batch 1 SVG diagrams."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from svg_builder import SvgCanvas

OUT_DIR = ROOT / "Java-Full-Stack-Product-Engineering" / "assets"


def build_engineering_learning_map() -> None:
    c = SvgCanvas(
        width=1120,
        height=640,
        title="Java Full-Stack Product Engineering — 20-Domain Curriculum Map",
        description="Layered dependency diagram connecting Career & Question Skills, Core Foundations, Backend & Security, Angular Full-Stack, Distributed Systems & Design, Production Ops, Six Real-World Projects, and SDE-2 Interviews & Revision.",
    )
    c.header(
        "Java Full-Stack Product Engineering — 20-Domain Map",
        "Prerequisite flow from fundamentals through internals, 6 real-world projects, and SDE-2 interview readiness",
        y=34,
    )

    # Phase 1: Mindset & Core Foundations
    c.panel(28, 76, 1064, 96, "Phase 1 & 2 · Mindset, Core Java, DSA & Data", fill="#F8FAFC", stroke="#CBD5E1")
    c.box(46, 104, 180, 54, "00 · Career & Ownership", ["SDE-2 Bar · NFRs · RCA"], tone="slate")
    c.box(248, 104, 190, 54, "Question Skills", ["Clarify · Debug · Prompts"], tone="slate")
    c.box(460, 104, 210, 54, "01 · Core Java 21", ["OOP · Collections · JVM · Threads"], tone="blue")
    c.box(692, 104, 180, 54, "02 · DSA (Java)", ["Patterns · Dry Runs · Big O"], tone="blue")
    c.box(894, 104, 180, 54, "03 · Databases & SQL", ["PG · MySQL · Redis · Mongo"], tone="teal")

    c.arrow(226, 131, 248, 131)
    c.arrow(438, 131, 460, 131)
    c.arrow(670, 131, 692, 131)
    c.arrow(872, 131, 894, 131)

    # Phase 3 & 4: Backend, Security, Angular, Full-Stack
    c.panel(28, 198, 1064, 104, "Phase 3 & 4 · Backend, Security, Angular & Full-Stack Flow", fill="#F8FAFC", stroke="#CBD5E1")
    c.box(46, 228, 185, 56, "04 · Spring Framework", ["IoC · DI · Lifecycle · AOP"], tone="green")
    c.box(252, 228, 200, 56, "05 · Spring Boot & JPA", ["REST · Hibernate · @Transactional"], tone="green")
    c.box(473, 228, 185, 56, "06 · Spring Security", ["Filter Chain · JWT · OAuth2"], tone="red")
    c.box(679, 228, 190, 56, "08 · Angular & TS", ["Standalone · Signals · RxJS"], tone="purple")
    c.box(890, 228, 184, 56, "09 · Full-Stack Flow", ["10-Stage UI → DB Trace"], tone="amber")

    c.arrow(231, 256, 252, 256)
    c.arrow(452, 256, 473, 256)
    c.arrow(658, 256, 679, 256)
    c.arrow(869, 256, 890, 256)

    # Vertical connectors Phase 1/2 -> Phase 3/4
    c.arrow(565, 172, 352, 198, color="#64748B", dashed=True)
    c.arrow(984, 172, 352, 198, color="#64748B", dashed=True)

    # Phase 5: Distributed Systems & Design
    c.panel(28, 328, 1064, 96, "Phase 5 · Distributed Systems, Patterns, LLD & HLD", fill="#F8FAFC", stroke="#CBD5E1")
    c.box(46, 356, 235, 54, "07 · Microservices & Kafka", ["DDD · Saga · Outbox · Resilience"], tone="amber")
    c.box(306, 356, 235, 54, "10 · Design Patterns (31)", ["GoF + Enterprise / Hexagonal"], tone="blue")
    c.box(566, 356, 240, 54, "11 · Low-Level Design (12)", ["UML · Java · Concurrency · Tests"], tone="blue")
    c.box(831, 356, 243, 54, "12 · HLD & System Design (16)", ["CAP · Cache · Shard · Scale"], tone="teal")

    c.arrow(281, 383, 306, 383)
    c.arrow(541, 383, 566, 383)
    c.arrow(806, 383, 831, 383)

    # Vertical connectors Phase 3/4 -> Phase 5
    c.arrow(352, 302, 163, 328, color="#64748B", dashed=True)
    c.arrow(982, 302, 952, 328, color="#64748B", dashed=True)

    # Phase 6: Production Engineering
    c.panel(28, 450, 535, 86, "Phase 6A · Production Engineering & Quality", fill="#F8FAFC", stroke="#CBD5E1")
    c.box(44, 478, 118, 46, "13 · Testing", ["JUnit · Testcont."], tone="green", title_size=11.5, line_size=9.5)
    c.box(172, 478, 118, 46, "14 · DevOps", ["Docker · K8s · AWS"], tone="slate", title_size=11.5, line_size=9.5)
    c.box(300, 478, 118, 46, "15 · Security", ["OWASP · Crypto"], tone="red", title_size=11.5, line_size=9.5)
    c.box(428, 478, 120, 46, "16 · Practices", ["Clean · RCA · SRE"], tone="slate", title_size=11.5, line_size=9.5)

    # Phase 6B: Projects, Interviews & Revision
    c.panel(582, 450, 510, 86, "Phase 6B · Synthesis, Interviews & Revision", fill="#F8FAFC", stroke="#CBD5E1")
    c.box(598, 478, 152, 46, "17 · 6 Real Projects", ["P1 Emp → P6 SaaS"], tone="amber", title_size=11.5, line_size=9.5)
    c.box(762, 478, 152, 46, "18 · Interviews (27)", ["SDE-2 Reasoning"], tone="purple", title_size=11.5, line_size=9.5)
    c.box(926, 478, 150, 46, "19 · Revision (14)", ["Handbooks & Mocks"], tone="teal", title_size=11.5, line_size=9.5)

    c.arrow(563, 493, 582, 493)

    # Bottom cross-cutting bar
    c.panel(28, 552, 1064, 52, "", fill="#EFF6FF", stroke="#93C5FD", dashed=True)
    c.text(560, 582, "CONTINUOUS PRACTICE LAYER:   coding-practice/ (10 categories + separate solutions/)   ·   DAILY-PRACTICE-TRACKER.md   ·   assessments/", size=12, color="#1E3A8A", weight="700", anchor="middle")

    c.footer("Java-Full-Stack-Product-Engineering · Verified SVG (Zero Mermaid) · Batch 1 Architecture Overview")
    out = c.save(OUT_DIR / "system-design" / "engineering-learning-map.svg")
    print(f"Generated: {out}")


if __name__ == "__main__":
    build_engineering_learning_map()
