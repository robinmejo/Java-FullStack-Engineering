# LLD 05 — Splitwise (Expense Sharing)

1. **Requirements:** Users & groups; add expense split as `EQUAL`, `EXACT`, or `PERCENT`; view net balances per user; settle debt; optional **debt simplification** minimizing number of transactions.
2. **Assumptions:** Single currency per group initially; penny remainders assigned deterministically (first participant or payer).
3. **Entities & Responsibilities:** `ExpenseService`, `SplitStrategy` (`EqualSplit`, `ExactSplit`, `PercentSplit`), `BalanceSheet` (net ledger), `DebtSimplifier` (min-cash-flow greedy).
4. **Relationships:** `ExpenseService` delegates split validation/calculation to `SplitStrategy` and updates `BalanceSheet`.
5. **Pattern Selection:** **Strategy** (`SplitStrategy`), **Immutable Records** (`Expense`, `Settlement`).
6. **UML Class Diagram:**
   ![Splitwise UML](../../assets/lld/05-splitwise-uml.svg)
7. **Core Java Algorithm (Debt Simplification — Greedy Two-Heap):**
   Compute each user's net balance (`+` = owed money, `-` = owes money). Repeatedly match the **largest creditor** with the **largest debtor** (`min(credit, debt)`) using two `PriorityQueue`s (see verified Java implementation in `LldCoreSystemsSuite.java`!).
8. **Execution Flow:** Validate inputs (exact sums == total, percents == 100%, **never `double` — use integer cents/paise!**) → update net pairs atomically → query simplified settlements.
9. **Testing:** Equal split of `100` cents across `3` people (`34, 33, 33` — zero lost penny!), invalid percent sum rejected, cyclic debt `A→B 10, B→C 10, C→A 10` simplifies to **0 transfers!**
10. **Concurrency:** Lock user pair in sorted ID order (or update ledger atomically in PostgreSQL!).
11. **Trade-Offs:** Greedy min-cash-flow is `O(n log n)` and great in practice, though strictly *globally* minimal transfers is NP-complete (subset-sum matching).
12. **Interview Follow-Ups:** Multi-currency FX snapshots, recurring bills, partial settlements, group audit history (immutable expense log).
