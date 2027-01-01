# How to Ask Better Questions: Coding Practice

## Hint-First Prompts

- **Practice problem:** "Give me a problem, constraints, examples, and clarifying-question opportunity. Do not show an approach or code."
- **Beginner explanation:** "Explain this concept in simple language first, define prerequisites and terminology, then build to a precise explanation with one small Java example."
- **Internal working:** "Explain the internal steps for this feature in the named Java/Spring/Angular version. Separate stable contract from version-dependent implementation."
- **Execution walkthrough:** "Trace this code or request step by step. Show the intermediate values, state changes, method calls, and resulting output."
- **Java implementation:** "Give me requirements and acceptance tests first. Let me implement in Java; provide hints progressively and withhold final code until I ask."
- **Dry run:** "Dry-run my implementation on this input and show each iteration, pointer, collection, and state change. Identify the first incorrect state."
- **Compare alternatives:** "Compare these approaches for correctness, complexity, memory, concurrency, readability, and operational cost using my constraints."
- **Progressive hint:** "Here is my attempt. Give only the next hint needed to unblock me; do not reveal the full solution."
- **Approach evaluation:** "Evaluate my correctness argument and invariant before discussing optimization."
- **Code review:** "Review this implementation for correctness, tests, complexity, readability, overflow, and security. Point out issues without rewriting it first."
- **Debugging:** "Use the failing test and sanitized error to find the earliest incorrect state. Suggest a diagnostic experiment before proposing a patch."
- **Performance analysis:** "Review the profile/plan and input scale. Identify the measured bottleneck, propose one change, and describe how to verify improvement without inventing benchmark results."
- **Security analysis:** "Threat-review this sanitized code for trust boundaries, authorization, injection, sensitive data, and failure behavior. State assumptions and tests."
- **Production implementation:** "Review this implementation for validation, logging/metrics, retries, idempotency, resource limits, graceful failure, and maintainability. Separate required controls from optional enhancements."
- **Interview explanation:** "After I explain my solution, ask follow-up questions about correctness, edge cases, complexity, alternatives, and production use. Correct misunderstandings with counterexamples."
- **Explain my code:** "Ask me why I chose each data structure, class boundary, query, and transaction. Identify misunderstandings in my answers."
- **Feature requirements:** "Give me requirements and acceptance criteria for this feature. Ask about authorization, duplicate requests, transactions, failure handling, and observability."

## A Useful Learning Prompt

> Teach me to solve this, not copy a solution. First ask me to restate the requirements and constraints. Let me propose a brute-force approach, then help me find edge cases and bottlenecks with progressive hints. Do not reveal code until I request it. After I implement, review my reasoning, tests, complexity, and tradeoffs.

## AI Boundaries

Use sanitized code and data. Verify framework details against the project's actual version. Do not accept invented benchmarks or references. Keep your attempt and explain the result in your own words.

When ready, share your explanation and request specific feedback. Assess each claim, give a counterexample when incorrect, and ask one follow-up at a time instead of replacing the explanation with a memorized answer.
