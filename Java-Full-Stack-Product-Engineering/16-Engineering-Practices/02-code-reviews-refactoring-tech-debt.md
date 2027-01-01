# Code Reviews, Safe Refactoring & Technical Debt

- **Safe Refactoring Loop:** Ensure characterization/regression tests are green → apply small mechanical steps (`extract method`, `rename`, `replace conditional with strategy`) → keep refactor PRs **separate** from behavior-change PRs!
- **Technical Debt Management:** Track shortcuts visibly (`TODO(debt): reason + revisit trigger`), tie remediation to concrete delivery/outage cost, and pay down steadily (~15–20% capacity).
- See full review checklist: [how-to-review-code.md](../question-skills/how-to-review-code.md).
