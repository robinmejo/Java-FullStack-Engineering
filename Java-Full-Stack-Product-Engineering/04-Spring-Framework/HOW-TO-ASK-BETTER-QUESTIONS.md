# How to Ask Better Questions: Spring Framework

## Prompt Examples

- **Internals:** "Explain how Spring [bean/DI/AOP/proxy] works in version [version]. Trace startup or invocation in order and distinguish framework contract from implementation detail."
- **Debug wiring:** "Given these sanitized bean definitions and startup error, map the dependency graph and identify the earliest failing resolution. Suggest a minimal diagnostic change."
- **Transaction proxy:** "Trace this call graph and show where proxy advice applies or is bypassed, including self-invocation and method visibility."
- **Design review:** "Review this Spring component graph for unclear ownership, field injection, cycles, and excessive framework coupling. Suggest the smallest refactor."
- **Testing:** "Show how to test this behavior with the narrowest Spring test slice, and explain what a unit test would and would not prove."
- **Interview:** "Ask me Spring IoC and bean-lifecycle questions progressively; challenge my explanation with proxy and lifecycle edge cases."

Provide Spring Framework/Boot versions, configuration style, relevant beans, and the complete sanitized error chain.
