# Problem OOP-01: Employee Payroll Calculator — SOLID Refactor

- **Difficulty:** Intermediate → Real-World Engineering
- **Concepts Tested:** OOP pillars, composition, SOLID (SRP, OCP, DIP), `BigDecimal`, immutability
- **Prerequisite:** [SOLID Principles in Java](../../01-Core-Java/02-oop/03-solid-principles-in-java.md)

## Problem Statement
You inherit a monolithic payroll service containing `if/else` chains for `FULL_TIME`, `CONTRACTOR`, and `INTERN` pay rules, plus tax calculation and slip printing all inside one method using `double` arithmetic. Refactor it so:
1. Adding a new employee type (e.g., `COMMISSION_SALES`) requires **zero edits** to the payroll processor.
2. Money calculations use exact `BigDecimal` rounding (`HALF_EVEN`).
3. Tax calculation and slip formatting are decoupled from pay computation.

## Input & Output
- **Input:** List of employees with type-specific compensation terms + tax rate
- **Output:** Immutable `PaySlip` record per employee containing `employeeId`, `grossPay`, `taxAmount`, `netPay`

## Constraints
- No negative hours, rates, or salaries.
- Tax rate must be between `0.00` and `0.60`.
- Currency precision: 2 decimal places (`RoundingMode.HALF_EVEN`).

## Clarifying Questions to Ask Before Coding
1. Can one employee change compensation type between payroll runs?
2. Should tax apply uniformly or vary by jurisdiction/bracket?
3. What if an unsupported employee type arrives at runtime?

## Progressive Hints
- **Hint 1:** Separate *who calculates gross pay* (`CompensationPolicy` interface) from *who applies tax* (`TaxPolicy`) and *who orchestrates* (`PayrollService`).
- **Hint 2:** Use Java 21 `record` for immutable `PaySlip` and compact constructors for invariant checks.
- **Hint 3:** Avoid `double` everywhere — construct `BigDecimal` from `String` or `BigDecimal.valueOf(...)`.

---
> When finished attempting independently, compare with: [Solution OOP-01](../solutions/oop/01-employee-payroll-solution.md)
