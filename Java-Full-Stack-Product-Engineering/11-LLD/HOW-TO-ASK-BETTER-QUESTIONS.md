# How to Ask Better Questions: Low-Level Design

## Prompt Examples

- **Exercise-first:** "Give me an LLD problem with functional/non-functional requirements and constraints. Do not provide classes or a solution. Ask clarifying questions first."
- **Design critique:** "Review my entities, responsibilities, interfaces, and relationships for invariant ownership, coupling, extensibility, and testability."
- **Concurrency:** "Identify operations that can race in this design. State the invariant and compare synchronization, database transaction, and optimistic-lock approaches."
- **Implementation review:** "Review this Java implementation against requirements and tests. Identify missing edge cases and propose changes without rewriting unrelated code."
- **Diagram walkthrough:** "Convert this class design into a clear relationship description and check cardinalities and dependency directions."
- **Interview:** "Conduct a 45-minute machine-coding interview. Let me ask questions and design before you reveal additional requirements."

State expected scope, concurrency, persistence, external dependencies, and what may be left out of an interview-sized implementation.
