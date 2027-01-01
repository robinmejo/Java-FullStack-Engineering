# LLD 02 — Library Management System

1. **Requirements:** Search catalog by title/author/ISBN; distinguish book title from physical copies; checkout/return with borrow limit (e.g., max 5) and due date (14 days); overdue fines; optional reservations.
2. **Assumptions:** Single branch initially; copy barcode uniquely identifies physical copy.
3. **Entities & Responsibilities:** `Book` (catalog metadata), `BookItem` (physical copy + `ItemStatus`: `AVAILABLE`, `LOANED`, `RESERVED`, `LOST`), `Member` (loan cap check), `Loan` (checkout/due/return timestamps), `FinePolicy` (daily overdue rate), `LibraryService` (orchestrator).
4. **Relationships:** `Book 1 → * BookItem`; `Member 1 → * Loan`; `Loan → 1 BookItem`.
5. **Pattern Selection:** **Strategy** (`FinePolicy`), **State** (`ItemStatus` transitions), **Repository** (swap in-memory for JPA/PG).
6. **UML Class Diagram:**
   ![Library Management UML](../../assets/lld/02-library-management-uml.svg)
7. **Core Java Sketch:**
```java
public record Loan(String id, String memberId, String barcode, java.time.LocalDate issued, java.time.LocalDate due) {
    public long overdueDays(java.time.LocalDate today) {
        return today.isAfter(due) ? java.time.temporal.ChronoUnit.DAYS.between(due, today) : 0;
    }
}
```
8. **Execution Flow:** `checkout(memberId, barcode)` verifies `member.activeLoans < maxLimit` + `item.status == AVAILABLE` → marks `LOANED` → persists `Loan`. `returnBook()` marks `AVAILABLE` (or `RESERVED` if waitlisted) → computes fine via `FinePolicy`.
9. **Testing:** Max-limit exceeded, double-checkout blocked, overdue day calculation (0, 1, 10 days), missing barcode.
10. **Concurrency:** Guard per-`BookItem` transition (or DB `UPDATE book_items SET status='LOANED' WHERE barcode=? AND status='AVAILABLE'`) so two kiosks cannot loan the same copy simultaneously!
11. **Trade-Offs:** Keeping `Book` separate from `BookItem` avoids duplicating ISBN/title/author across 20 physical copies and tracks copy-level damage/loss cleanly.
12. **Interview Follow-Ups:** Multi-branch transfers, waitlist FIFO notifications (Observer), full-text search (PostgreSQL `tsvector` / OpenSearch), lost-book fee replacement.
