# Solution STR-01: Employee Analytics Using Java Stream API

- **Difficulty:** Intermediate
- **Problem:** [01-employee-analytics-pipelines.md](../../streams/01-employee-analytics-pipelines.md)
- **Executable Java 21 Code:** [EmployeeAnalyticsSolution.java](EmployeeAnalyticsSolution.java) *(compiled & tested with JDK 21)*

## Key Engineering Highlights
1. **Exact `BigDecimal` average:** `Collectors.averagingDouble` converts to IEEE-754 `double` (silent penny drift!). Reducing `BigDecimal::add` and dividing with `RoundingMode.HALF_EVEN` keeps exact precision.
2. **Tie-breaking cleanly:** Notice `Collectors.maxBy(...)` compares *maximum* salary **and smallest `id`**, so we invert only the `id` comparator:
   `Comparator.comparing(Employee::salary).thenComparing(Comparator.comparingLong(Employee::id).reversed())`.
3. **Top-`k` caveat:** `sorted().limit(k)` is `O(n log n)`. For huge `n` and tiny `k` (e.g., `n = 10M, k = 10`), use a **size-`k` min-heap (`PriorityQueue`)** in `O(n log k)` instead!

## Edge Cases Handled
- Empty input list → returns empty `List` / `Map`.
- All inactive employees → filtered cleanly before grouping (no empty dept keys emitted).
- `k <= 0` → returns `List.of()`.
- Ties on salary → deterministic ordering by `id` (per dept) or `name` (overall).

## Production Consideration
Never run these analytics in Java by fetching 5M rows from PostgreSQL! **Push filtering, grouping, ranking (`ROW_NUMBER()`), and pagination down to SQL** where indexes and parallel workers execute far closer to the data.
