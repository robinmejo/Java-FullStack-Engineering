# How to Ask Better Questions: Testing

## Prompt Examples

- **Test strategy:** "Given this feature and architecture, propose a test pyramid. State what unit, integration, contract, and E2E tests each prove."
- **Test review:** "Review these tests for behavior coverage, isolation, meaningful assertions, concurrency determinism, and flaky timing."
- **Failure debugging:** "Given the failure output and relevant test code, identify whether this is product defect, fixture issue, order dependence, or environment; request needed evidence."
- **Mocking:** "Explain which dependencies should be mocked and which should use a real database/container for this scenario."
- **Coverage:** "Identify important untested behavior from requirements; do not recommend tests that merely restate constants or implementation details."
- **Interview:** "Quiz me on unit/integration/contract test boundaries and challenge my use of mocks."

Include test framework versions, test output, expected behavior, setup/teardown, and whether external services are involved.
