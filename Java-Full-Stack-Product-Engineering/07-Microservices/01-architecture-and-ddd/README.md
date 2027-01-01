# Architecture Evolution, Service Decomposition, DDD & Bounded Contexts

![Monolith vs Modular Monolith vs Microservices](../../assets/microservices/monolith-vs-modular-vs-microservices.svg)

---

## 1. Monolith vs. Modular Monolith vs. Microservices
- **Start with a Modular Monolith** when team size is small and domain boundaries are still shifting (strict package/module APIs, zero cross-module table joins, single deploy, real ACID!).
- **Extract a Microservice** only when you have a concrete driver:
  1. Independent scaling profile (e.g., video transcoding vs. user profile)
  2. Independent team deployment cadence (Conway's Law)
  3. Fault isolation / security compliance boundary (PCI payment vault)

## 2. Domain-Driven Design (DDD) & Bounded Contexts
- **Ubiquitous Language:** Align class names, DB tables, events, and team speech (`Order`, `Shipment`, `LedgerEntry` — not generic `DataManager`).
- **Bounded Context:** `"Product"` means price/tax/stock in **Inventory**, image/description/rating in **Catalog**, and immutable snapshot line item in **Orders**. Each service owns **its own database** — sharing one giant DB across services creates a **distributed monolith**!
- **Anti-Corruption Layer (ACL):** Translate external/legacy payloads at the boundary so messy partner schemas never leak into your domain model.
