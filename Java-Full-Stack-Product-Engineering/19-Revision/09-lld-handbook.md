# LLD Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **Default patterns** | Strategy (swap policies), State (strict lifecycles), Adapter (wrap SDKs), Observer (events). |
| **Deadlock prevention** | Sort lock keys/IDs deterministically before acquiring multiple locks! |
| **Double-booking fix** | Per-slot atomic lock in memory; `UNIQUE` constraint + atomic conditional `UPDATE` in PG. |
| **Testability** | Inject `Clock` interface — zero `Thread.sleep()` flaky tests! |

- **Deep Dive Reference:** [Open Full Domain Guide](../11-LLD/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
