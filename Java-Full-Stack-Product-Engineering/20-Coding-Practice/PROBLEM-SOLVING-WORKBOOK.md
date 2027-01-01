# Problem-Solving Workbook

## Reusable Exercise Format

For an important problem, write down:

1. Title and difficulty
2. Concepts required
3. Problem statement
4. Input and output
5. Constraints
6. Example test cases
7. Clarifying questions
8. Straightforward approach
9. Brute-force implementation plan
10. Brute-force dry run and complexity
11. Bottleneck and optimization opportunities
12. Optimized approach and invariant
13. Implementation with line-level intent
14. Detailed dry run
15. Time and space complexity
16. Edge and additional tests
17. Common mistakes and alternatives
18. Interview follow-ups
19. Real-world application

Do not reveal a solution during a solve attempt. Record a time-boxed attempt and use progressive hints before consulting the separate solutions file.

## Clarifying Questions: What Changes in the Design?

| Question | Possible answer | Consequence |
|---|---|---|
| Can input be empty? | Yes | Define a no-result or validation behavior |
| Can values be negative? | Yes | Do not assume a positive-only sliding-window invariant |
| Are duplicates allowed? | Yes | Search prior values before storing the current element |
| Is input sorted? | No guarantee | Do not use two pointers without sorting or another guarantee |
| What is the maximum input size? | Up to 100,000 | O(n²) may be too slow; select a more efficient strategy |
| Must the input remain unchanged? | Yes | Do not sort the original array in place |
| What if no result exists? | Contract-dependent | Choose explicit absence, empty result, or documented exception |

Each answer changes the contract, algorithm, tests, or API. Do not silently choose behavior for an unspecified case.

## Exercise A: Pair With Target Sum

**Level:** Intermediate / Product-company  
**Concepts:** arrays, loops, hashing, indexes, complexity

Given an integer array `numbers` and integer `target`, return the indices of two distinct elements whose values sum to `target`. Assume exactly one solution exists. Return the indices in any order.

**Input:** `numbers = [4, 7, 1, 9]`, `target = 8`  
**Expected output:** `[1, 2]`

**Constraints:** `2 <= numbers.length <= 100000`; values and target fit in signed 32-bit integers; values may be negative or duplicated.

**Additional examples:**

| Input | Expected output |
|---|---|
| `[3, 3]`, target `6` | `[0, 1]` |
| `[-5, 12, 2]`, target `7` | `[0, 1]` |
| `[1, 8]`, target `9` | `[0, 1]` |

**Clarify:** If the problem did not promise exactly one answer, what should the API return for zero or multiple answers? Must the input remain unchanged? Do indices need a fixed order?

**Hints—open progressively:**

1. First enumerate all pairs and state the cost.
2. For a current value `x`, what prior value would complete the target?
3. What structure can answer whether that prior value has appeared?

Before coding, write the invariant and test duplicate values. Work independently before opening [solutions](SOLUTIONS.md).

## Exercise B: Implement a Bounded Recent-Items Cache

**Level:** Advanced  
**Concepts:** maps, linked ordering, API design, eviction, tests

Design an in-memory cache with fixed positive capacity, `get(key)`, and `put(key, value)`. A successful `get` makes that key most recently used. Inserting beyond capacity evicts the least recently used key.

**Acceptance criteria:** `get` and `put` should be O(1) expected time; updates to an existing key should not increase size; a missing key returns a documented absence result.

**Clarify:** Is null a valid key or value? Is the cache thread-safe? What is the expected behavior for capacity zero? Is expiration required?

**Hints:**

1. A hash map finds a node quickly.
2. A doubly linked list can move or evict a node quickly.
3. Define sentinel head/tail invariants before implementation.

Do not use a library cache; the purpose is to implement the data structure and test invariants.

## Exercise C: Employee Search API

**Level:** Real-world engineering  
**Concepts:** REST, Spring Boot, validation, persistence, pagination, security

Implement `GET /api/v1/employees` with optional department and name filters, bounded pagination, deterministic sorting, and a stable response DTO.

**Clarify:** Which roles can search? Which employee fields may a caller see? What is the max page size? Which sort fields are allowed? Should filters be case-sensitive? What is returned for invalid pagination?

**Acceptance criteria:** DTO validation, authorization, repository query, stable ordering, success and error tests, and a query-plan discussion for expected data volume.

## Exercise D: SQL Top Salaries Per Department

**Level:** Intermediate / Advanced  
**Concepts:** schema, joins, grouping, window functions, tie semantics

Given `employee(id, name, department_id, salary)` and `department(id, name)`, return the top three distinct salary levels in each department with all employees tied at those levels.

**Clarify:** Are null salaries possible? Should empty departments appear? Does “top three” mean three employees or three salary ranks?

**Hints:** Rank within each department; distinguish `RANK`, `DENSE_RANK`, and `ROW_NUMBER`.

## Exercise E: Angular Search With Cancellation

**Level:** Real-world engineering  
**Concepts:** TypeScript, reactive forms, RxJS, HTTP, loading/errors, tests

Build a search field that waits for a short pause in typing, suppresses identical terms, and displays only results for the latest query. Show loading, empty, error, and success states.

**Clarify:** Should clearing the query clear results? Is the API paginated? Should an old response ever be displayed? How should retry work?

**Hints:** Model query changes as a stream. Choose the mapping operator based on cancellation semantics and model request state explicitly.

## Exercise F: Concurrent Inventory Reservation

**Level:** Product-company / Production  
**Concepts:** invariants, transactions, locking, idempotency, integration tests

Implement a reservation operation for a product with finite stock. Concurrent requests must never oversell; retrying the same reservation key must not decrement stock twice.

**Clarify:** Is reservation temporary? What releases it? Does zero stock return conflict or accepted-but-unavailable? Which store is authoritative?

**Hints:** State the invariant (`available >= 0`); identify the atomic boundary; design duplicate-key handling; test with simultaneous requests rather than sleeps.

## Exercise G: Codebase Comprehension

Choose an unfamiliar repository feature and produce:

- entry point and call graph;
- important types and ownership;
- data flow and side effects;
- configuration and dependency wiring;
- test coverage and missing cases;
- one safe, narrowly scoped change.

Before changing code, state a hypothesis about behavior and identify how a test can confirm it.

## Explain Your Own Implementation

After coding any exercise, answer these aloud or in a note:

1. What invariant does the loop or object maintain?
2. Why is this data structure appropriate for the constraints?
3. What does each class/method own, and what does it not own?
4. Why is the chosen API, annotation, query, or transaction boundary necessary?
5. Which edge case is easiest to miss, and what test proves the behavior?
6. What alternative did you reject, and what tradeoff did it have?
7. What happens under duplicate requests, concurrency, or dependency failure?
8. What observation would show a production bottleneck?

Ask a reviewer to challenge one answer and request a concrete counterexample rather than merely accepting the explanation.
