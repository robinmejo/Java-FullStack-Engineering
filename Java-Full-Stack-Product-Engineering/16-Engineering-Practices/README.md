# Engineering Practices

## Learning Objectives

- Write clean, maintainable code.
- Conduct useful code reviews.
- Debug and profile production behavior.
- Manage technical debt and incidents.
- Improve releases and reliability.

## Clean Code

Names should communicate responsibility. Methods should perform one cohesive operation. Classes should protect invariants. Comments explain why, not restate code.

## Debugging

1. Reproduce.
2. Minimize scope.
3. Collect evidence.
4. Use hypotheses.
5. Change one variable.
6. Verify.
7. Add a regression test.

## Logging

Use structured fields, stable event names, and correlation IDs. Log state transitions and failure reasons. Avoid high-cardinality or sensitive fields.

```java
logger.atWarn()
    .addKeyValue("orderId", orderId)
    .addKeyValue("failureCode", "INVENTORY_UNAVAILABLE")
    .log("Order could not reserve inventory");
```

Structured fields can be filtered and aggregated. Do not add raw tokens, payment details, personal data, or unbounded user-provided strings. Include a correlation ID through the logging context when the request enters the service.

## Profiling

CPU profiling finds hot methods. Allocation profiling finds frequent memory churn. Heap analysis finds retained objects. Trace and metrics show request behavior and dependencies.

## Technical Debt

Record debt by impact, trigger, risk, cost, and expected benefit. Fix debt that contributes to outages, security exposure, or recurring engineering cost.

## Incident Management

Separate incident coordination, technical investigation, communication, and follow-up. Record timeline and decisions before memory fades.

## Self-Assessment

- [ ] I can conduct a root-cause review without blame.
- [ ] I can explain the impact of a code review decision.
- [ ] I can reduce a slow or noisy log.
- [ ] I can document a technical tradeoff.
- [ ] I can improve a failure after measuring it.
