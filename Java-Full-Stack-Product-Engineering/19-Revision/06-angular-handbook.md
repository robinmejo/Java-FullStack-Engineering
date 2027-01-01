# Angular 19+ & TypeScript Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **TS safety** | `strict: true`, discriminated unions, type guards, `unknown` over `any`. |
| **Flattening operators** | `switchMap` (search/cancel), `exhaustMap` (submit/ignore dups), `concatMap` (order), `mergeMap` (parallel). |
| **Signals vs RxJS** | Signals for synchronous UI/derived state (`computed`); RxJS for async event streams. |
| **`OnPush` rule** | Never mutate arrays/objects in place — always replace reference / update Signal! |
| **Security** | Tokens out of `localStorage`, no unsafe `bypassSecurityTrust*`, guards are UX only! |

- **Deep Dive Reference:** [Open Full Domain Guide](../08-Angular/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
