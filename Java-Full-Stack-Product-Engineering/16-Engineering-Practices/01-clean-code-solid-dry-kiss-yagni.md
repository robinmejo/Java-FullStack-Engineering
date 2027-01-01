# Clean Code, SOLID, DRY, KISS & YAGNI

- **KISS:** Choose the simplest solution meeting today's real invariants — clever one-liners lose to clear readable code at 2 AM!
- **YAGNI:** Do not build speculative plugin frameworks for hypothetical Year-3 features.
- **DRY (Balanced!):** Deduplicate **shared business rules**, *not* two DTOs that merely look similar today and will evolve differently tomorrow (*"duplication is cheaper than the wrong abstraction"*).
- **Readability habits:** Guard clauses (early returns, flat nesting), intention-revealing names, small cohesive methods, immutable data where practical, comments explaining ***why*** (not *what*).
