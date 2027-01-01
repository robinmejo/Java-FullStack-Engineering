# Solution OOP-01: Employee Payroll Calculator — SOLID Refactor

- **Difficulty:** Intermediate → Real-World Engineering
- **Problem:** [01-employee-payroll-solid-refactor.md](../../oop/01-employee-payroll-solid-refactor.md)
- **Executable Java 21 Code:** [EmployeePayrollSolution.java](EmployeePayrollSolution.java) *(compiled & tested with JDK 21)*

## Design Breakdown (How Each SOLID Principle Was Applied)
- **SRP:** `CompensationPolicy` computes gross pay; `TaxPolicy` computes tax; `PayrollService` orchestrates; `PaySlip` record carries immutable output.
- **OCP:** Adding `CommissionSalesPolicy` requires adding **one new class** implementing `CompensationPolicy` — **zero edits** to `PayrollService`.
- **LSP:** Every `CompensationPolicy` returns a valid non-negative rounded `BigDecimal` without throwing surprise `UnsupportedOperationException`s.
- **ISP:** Tiny 1-method interfaces (`CompensationPolicy`, `TaxPolicy`) — no bloated `EmployeeOperations` god interface.
- **DIP:** `PayrollService` depends on the `TaxPolicy` interface, not `new FlatTaxPolicy(...)`.

## Financial Correctness Notes
- `BigDecimal` everywhere with explicit scale `2` and `RoundingMode.HALF_EVEN` (Banker's rounding minimizes cumulative rounding bias across millions of payslips).
- Compact constructors validate invariants immediately (`tax rate` in `[0.00, 0.60]`, non-negative amounts) so invalid domain objects can never exist.

## Follow-Ups & Trade-Offs
- **Progressive tax brackets:** Implement `ProgressiveTaxPolicy implements TaxPolicy` with zero edits to `PayrollService`.
- **Multi-currency:** Wrap `(amount, Currency)` in a `Money` value object to forbid adding INR + USD accidentally.
- **Production persistence:** Store currency codes (`ISO-4217`), exact `NUMERIC(14,2)`, tax-rule version snapshot, and immutable payslip rows (audit compliance!).
