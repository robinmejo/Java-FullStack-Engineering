# Problem STR-01: Employee Analytics Using Java Stream API

- **Difficulty:** Intermediate
- **Concepts Tested:** `groupingBy`, `mapping`, `collectingAndThen`, `maxBy`, `summarizingDouble`/`BigDecimal` reduce, `Optional`, `toUnmodifiableMap`
- **Prerequisite:** [Java 8 Lambdas, Streams & Optional](../../01-Core-Java/04-modern-java/01-java8-lambdas-streams-optional-datetime.md)

## Problem Statement
Given a list of `Employee(long id, String name, String department, BigDecimal salary, boolean active)` records, implement four **pure, side-effect-free** Stream methods:
1. Active employee names sorted alphabetically.
2. Average salary per department (active employees only) rounded to 2 decimal places (`HALF_EVEN`).
3. Highest-paid active employee per department (tie-break by smallest `id`).
4. Top-`k` highest-paid active employees overall (tie-break by name ascending).

## Constraints
- List may be empty or contain all inactive employees.
- Never mutate the input list or external maps inside Stream lambdas.

## Clarifying Questions to Ask Before Coding
1. Should departments with zero active employees appear in the result map?
2. How should `BigDecimal` average avoid floating-point drift?
3. What if `k <= 0` or `k > activeCount`?

## Progressive Hints
- **Hint 1:** Filter `Employee::active` once per pipeline and avoid `Collectors.averagingDouble` when exact `BigDecimal` precision matters!
- **Hint 2:** For tie-breaking, chain `Comparator.comparing(Employee::salary).reversed().thenComparingLong(Employee::id)`.
- **Hint 3:** Look at `Collectors.groupingBy(Employee::department, Collectors.collectingAndThen(Collectors.toList(), ...))`.

---
> When finished attempting independently, compare with: [Solution STR-01](../solutions/streams/01-employee-analytics-solution.md)
