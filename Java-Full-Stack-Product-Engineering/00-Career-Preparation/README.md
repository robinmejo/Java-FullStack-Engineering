# Career and Engineering Preparation

## Learning Objectives

- Understand product-company engineering ownership.
- Convert requirements into implementation and acceptance criteria.
- Communicate technical decisions and tradeoffs.
- Participate effectively in code reviews and production incidents.
- Meet SDE-2-level expectations for autonomy and reliability.

## Product Engineering vs IT Services

| Area | IT services pattern | Product engineering pattern |
|---|---|---|
| User | External client or defined contract | Direct product users and business outcomes |
| Work | Scope delivered to specification | Problems discovered, prioritized, and owned |
| Success | Acceptance and time/cost | Adoption, reliability, quality, and value |
| Technical decisions | Often governed by standards or client | Engineers evaluate tradeoffs and constraints |
| Operations | May be transferred to another team | Product team participates in delivery and incidents |

## Engineering Ownership

Ownership includes requirements, design, implementation, tests, observability, deployment, documentation, and follow-through after release. It does not mean working alone or accepting ambiguous requirements silently.

### Requirement Analysis

Before coding, identify:

- functional outcomes;
- users and roles;
- input and output;
- scale and latency;
- consistency and availability;
- security and privacy;
- data retention;
- failure behavior;
- acceptance criteria.

Example:

```text
Requirement: customers may transfer funds.

Questions:
- Is "customer" a single account owner or multiple authorized users?
- What are minimum and maximum amounts?
- Must debiting and crediting be atomic?
- What happens when a downstream service is unavailable?
- Is retrying a transfer safe?
- What audit fields are required?
```

## Estimation

Estimate uncertainty and work items, not individual confidence. Split a feature into design, implementation, tests, migration, deployment, and observability. Include dependencies and unknowns.

## Debugging a Production Issue

1. Protect users and stop damage.
2. Establish timeline and scope.
3. Collect metrics, logs, traces, and deployment changes.
4. Form hypotheses and test them.
5. Apply a reversible mitigation.
6. Verify recovery.
7. Find root causes and contributing factors.
8. Create corrective and preventive actions.
9. Follow up until actions are validated.

## Code Review Checklist

- Is the behavior correct for normal, edge, and failure cases?
- Does it preserve API and data compatibility?
- Are transactions and concurrency handled?
- Are security boundaries respected?
- Are tests meaningful and isolated?
- Is telemetry sufficient?
- Is the change the simplest maintainable solution?
- Are migrations reversible?

## Behavioral Interview Themes

Prepare specific examples for ownership, conflict, learning, production pressure, failure, prioritizing, technical decisions, and cross-team collaboration. Use a structured format: situation, task, actions, measurable outcome, and reflection.

## Self-Assessment

- [ ] I can translate a vague request into requirements.
- [ ] I can create a scope and risk estimate.
- [ ] I can explain the impact of a production change.
- [ ] I can lead an incident without hiding uncertainty.
- [ ] I can explain an engineering decision and its tradeoffs.

