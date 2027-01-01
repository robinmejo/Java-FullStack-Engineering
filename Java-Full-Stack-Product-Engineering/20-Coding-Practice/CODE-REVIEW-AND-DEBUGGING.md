# Code Review and Debugging Practice

Attempt each drill before reading its solution. Record the observed behavior, reproduction steps, and evidence before editing.

## Review Method

Review in this order:

1. Correctness and business invariants
2. Security and authorization
3. Data integrity and transactions
4. Concurrency and resource ownership
5. API compatibility and failure behavior
6. Performance and query count
7. Tests, readability, maintainability, observability

Do not leave only “this is bad.” State the condition, impact, and smallest safe correction.

## Drill 1: Resource Leak

Expected behavior: read the first line of a UTF-8 file and close it on success or failure.

```java
static String firstLine(Path path) throws IOException {
    BufferedReader reader = Files.newBufferedReader(path);
    return reader.readLine();
}
```

**Find it:** What happens to the open descriptor?  
**Hint 1:** Consider an exception during `readLine`.  
**Hint 2:** Java has syntax that closes `AutoCloseable` resources deterministically.

## Drill 2: Race Condition

Expected behavior: count every submitted task exactly once.

```java
final class Counter {
    private int count;

    void increment() {
        count++;
    }

    int value() {
        return count;
    }
}
```

**Find it:** Run concurrent increments; why can the result be too small?  
**Hint 1:** `count++` consists of multiple operations.  
**Hint 2:** Visibility alone and atomicity are separate properties.

## Drill 3: SQL Injection

Expected behavior: find an employee by the supplied employee number.

```java
String sql = "SELECT id, name FROM employee WHERE employee_number = '"
    + employeeNumber + "'";
```

**Find it:** What if the input contains SQL syntax?  
**Hint 1:** Validate business format, but validation alone is not the SQL safety boundary.  
**Hint 2:** Bind values as parameters.

## Drill 4: N+1 Queries

Expected behavior: render orders with customer names without unbounded query count.

```java
List<Order> orders = orderRepository.findRecent();
for (Order order : orders) {
    render(order.getCustomer().getName());
}
```

**Find it:** Inspect SQL count for N orders.  
**Hint 1:** Check whether `customer` is lazy.  
**Hint 2:** Choose a fetch join, entity graph, projection, or batch strategy for this use case and verify SQL.

## Drill 5: Broken Object Authorization

Expected behavior: a user may read only employees in their authorized scope.

```java
Employee employee = repository.findById(id)
    .orElseThrow(EmployeeNotFoundException::new);
return mapper.toResponse(employee);
```

**Find it:** Authentication does not establish permission for this employee.  
**Hint 1:** Check authorization against the requested object and tenant.  
**Hint 2:** Add a negative test using another user's resource ID.

## Drill 6: Angular Subscription Lifetime

Expected behavior: search results update while the page is active; the component does not remain retained after leaving the route.

```typescript
ngOnInit(): void {
  this.searchService.results$.subscribe(results => {
    this.results = results;
  });
}
```

**Find it:** What happens if `results$` never completes?  
**Hint 1:** Identify who owns the subscription lifetime.  
**Hint 2:** Consider `async` pipe or lifecycle-aware teardown.

## Drill 7: Null and Incorrect Logic

Expected behavior: return a discount only when a customer is eligible and the order meets the minimum.

```java
static BigDecimal discount(Customer customer, Order order) {
    if (customer.isEligible() || order.total().compareTo(MINIMUM) >= 0) {
        return order.total().multiply(DISCOUNT_RATE);
    }
    return BigDecimal.ZERO;
}
```

**Find it:** What happens when either argument is null? Does the boolean condition match “eligible and minimum met”?  
**Hint 1:** Translate the business requirement into a truth table.  
**Hint 2:** Decide where null is rejected and use the conjunction that matches the requirement.

## Drill 8: Swallowed Exception

Expected behavior: report a failed import to the caller and preserve diagnostic context.

```java
try {
    importFile(path);
} catch (IOException exception) {
    logger.warn("Import failed");
}
return ImportResult.success();
```

**Find it:** Does the caller receive the true outcome? Is the exception useful in logs?  
**Hint 1:** The return value is success-shaped.  
**Hint 2:** Translate or propagate the error; include safe context and cause.

## Drill 9: Deadlock

Expected behavior: transfer between two accounts while preserving balances.

```java
void transfer(Account from, Account to, long amount) {
    synchronized (from) {
        synchronized (to) {
            from.debit(amount);
            to.credit(amount);
        }
    }
}
```

**Find it:** Compare simultaneous `A -> B` and `B -> A` transfers.  
**Hint 1:** Each thread can own one monitor while waiting for the other.  
**Hint 2:** Define a stable lock ordering or move atomicity into a transactional persistence boundary.

## Drill 10: Transaction and Remote Call

Expected behavior: place an order and authorize payment without holding a database transaction open during a slow provider call.

```java
@Transactional
Order placeOrder(PlaceOrderRequest request) {
    Order order = repository.save(Order.pending(request));
    paymentProvider.authorize(order);
    return repository.save(order.confirm());
}
```

**Find it:** What if the provider accepts payment but the database transaction later rolls back? What if provider latency is long?  
**Hint 1:** Local rollback cannot undo a remote side effect.  
**Hint 2:** Model explicit states, idempotency, and recovery/compensation.

## Drill 11: Poor API Contract and Unbounded Response

Expected behavior: support search over a large employee table without exposing persistence entities.

```java
@GetMapping("/employees")
List<Employee> all() {
    return repository.findAll();
}
```

**Find it:** Consider response size, compatibility, sensitive fields, and deterministic order.  
**Hint 1:** Persistence model and API model have different change lifetimes.  
**Hint 2:** Bound results and define a response DTO and sort policy.

## Drill 12: Unbounded Memory Retention

Expected behavior: retain only a bounded number of recent request results.

```java
private static final Map<String, Result> results = new HashMap<>();

static void remember(String key, Result result) {
    results.put(key, result);
}
```

**Find it:** What happens as unique keys grow for the process lifetime?  
**Hint 1:** Static reachability prevents collection of entries.  
**Hint 2:** Define ownership, maximum size/TTL, and eviction or use a managed cache.

## Drill 13: Angular Change-Detection Cost

Expected behavior: render a large employee list without repeatedly sorting it during template evaluation.

```html
@for (employee of sortedEmployees(); track employee.id) {
  <div>{{ employee.name }}</div>
}
```

```typescript
sortedEmployees(): Employee[] {
  return this.employees().sort((a, b) => a.name.localeCompare(b.name));
}
```

**Find it:** Is the source array mutated? How often can the function execute?  
**Hint 1:** Template expressions may be evaluated many times.  
**Hint 2:** Derive a cached value with a pure computation or `computed`, and avoid mutating source state.

## Drill 14: Duplicate Rules and Tight Coupling

Expected behavior: apply the same employee-number validation in create and update, while keeping persistence details out of the HTTP controller.

```java
class EmployeeController {
    Employee create(CreateEmployeeRequest request) {
        if (request.employeeNumber() == null
                || request.employeeNumber().isBlank()) {
            throw new IllegalArgumentException();
        }
        return new JdbcEmployeeRepository()
            .insert(request.employeeNumber(), request.name());
    }

    Employee update(UpdateEmployeeRequest request) {
        if (request.employeeNumber() == null
                || request.employeeNumber().isBlank()) {
            throw new IllegalArgumentException();
        }
        return new JdbcEmployeeRepository()
            .update(request.id(), request.employeeNumber(), request.name());
    }
}
```

**Find it:** Where should validation and persistence responsibility live?  
**Hint 1:** The controller constructs infrastructure directly.  
**Hint 2:** Separate request mapping, domain validation, and repository dependency; share a rule without creating an unnecessary abstraction.

## Solutions and Root Causes

### Drill 1

**Root cause:** the reader is never closed. Exceptions do not change that.  
**Fix:**

```java
static String firstLine(Path path) throws IOException {
    try (BufferedReader reader = Files.newBufferedReader(path)) {
        return reader.readLine();
    }
}
```

**Prevention:** use try-with-resources for every owned `AutoCloseable`.

### Drill 2

**Root cause:** `count++` reads, increments, and writes without atomicity. Concurrent writes can overwrite one another.  
**Fix for a simple counter:**

```java
private final AtomicInteger count = new AtomicInteger();
void increment() { count.incrementAndGet(); }
int value() { return count.get(); }
```

For compound invariants across multiple values, use a lock or a transactional design instead.

### Drill 3

**Root cause:** untrusted input is parsed as SQL syntax.  
**Fix:** use a prepared statement with `WHERE employee_number = ?` and bind the value. Also validate format and authorization independently.

### Drill 4

**Root cause:** lazy access inside the loop may execute one query per order.  
**Fix:** use a DTO projection selecting order and customer name when only display data is needed; alternatively use an explicit fetch plan. Test query count and pagination behavior. Avoid a broad collection fetch join with pagination unless its semantics are understood.

### Drill 5

**Root cause:** retrieving a row by ID proves existence, not access permission.  
**Fix:** scope repository lookup to authorized tenant/owner or apply a domain authorization check before returning. Test that a different tenant cannot access the same ID.

### Drill 6

**Root cause:** a long-lived observable retains its subscriber after component destruction.  
**Fix:** use the template `async` pipe or a lifecycle-aware operator such as `takeUntilDestroyed` where supported by the installed Angular version.

### Drill 7

**Root cause:** `||` accepts either condition, while the requirement needs both; null inputs also fail unpredictably.  
**Fix:** reject null at the public boundary and use `&&`:

```java
static BigDecimal discount(Customer customer, Order order) {
    Objects.requireNonNull(customer);
    Objects.requireNonNull(order);
    if (customer.isEligible()
            && order.total().compareTo(MINIMUM) >= 0) {
        return order.total().multiply(DISCOUNT_RATE);
    }
    return BigDecimal.ZERO;
}
```

Test all four truth-table combinations and null behavior.

### Drill 8

**Root cause:** the exception is swallowed and the method reports success. The log omits the cause.  
**Fix:** rethrow a domain exception with the original cause or return an explicit failure result. Log once at the boundary that can act on the failure; do not log sensitive file contents.

### Drill 9

**Root cause:** lock order follows transfer direction, so opposite transfers can acquire locks in reverse order.  
**Fix:** acquire locks in a stable global account-ID order and release in `finally` (or use `Lock` with `try/finally`). In a database-backed application, use a transaction and consistent row-lock order. Also validate amount and funds.

### Drill 10

**Root cause:** local transaction rollback cannot reverse a remote authorization, while network latency extends lock and connection use.  
**Fix:** persist a pending operation with an idempotency key, call the provider outside the database transaction, and persist the outcome through a state transition. Add timeout, reconciliation, and compensation/reversal handling appropriate to the provider contract.

### Drill 11

**Root cause:** unbounded data transfer, entity leakage, and unstable API shape/order.  
**Fix:** accept bounded pagination and allowlisted sorting, return a DTO projection, and define a stable tie-breaker such as ID. Test max page size and authorization.

### Drill 12

**Root cause:** every unique result remains strongly reachable in a static map indefinitely.  
**Fix:** use a cache with explicit capacity and expiry, or remove entries when ownership ends. Test eviction and define what a cache miss means.

### Drill 13

**Root cause:** sorting can run on every template check and `sort` mutates the original array.  
**Fix:** derive a sorted copy in a `computed` signal, e.g. `computed(() => [...this.employees()].sort(compareByName))`, or sort once when data changes. Verify with a representative list and profiling.

### Drill 14

**Root cause:** duplicate business validation can diverge, and controller construction hard-codes the repository implementation.  
**Fix:** inject an application service; place shared business invariants in a domain/service layer and persistence behind a repository interface. Keep simple request-shape constraints at the DTO boundary. Test both create and update against the same invariant.

## Further Review Scenarios

For each, create a failing test first: swallowed exception; unchecked null; deadlock from inverted lock order; duplicate payment on retry; missing transaction around debit/credit; unbounded API result; incorrect cache key; logging bearer token; excessive Angular change detection; duplicated validation; and memory growth from an unbounded static map.
