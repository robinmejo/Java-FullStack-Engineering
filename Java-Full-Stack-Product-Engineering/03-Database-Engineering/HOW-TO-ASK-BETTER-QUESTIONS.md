# How to Ask Better Questions: Database Engineering

## Prompt Examples

- **SQL concept:** "Explain [join/window/index/transaction] from fundamentals using these table definitions and sample rows. Show query output and why each row appears."
- **Query review:** "Review this SQL and schema for correctness and null/tie semantics. Then interpret the supplied `EXPLAIN` plan; distinguish evidence from guesswork."
- **Optimization:** "Given database engine/version, schema, row counts, indexes, parameter values, and actual plan, identify likely bottlenecks and propose measurable alternatives."
- **Transaction scenario:** "Trace two concurrent transactions step by step. Identify anomalies under the named isolation level and give engine-specific caveats."
- **Data modeling:** "Ask clarifying questions about uniqueness, deletion, retention, ownership, volume, and consistency before proposing tables and indexes."
- **Interview:** "Quiz me on SQL and database internals one problem at a time; do not reveal the query until I have described my approach."

Do not share production data. Use anonymized rows and include the exact engine/version; plans and isolation behavior can differ between engines.
