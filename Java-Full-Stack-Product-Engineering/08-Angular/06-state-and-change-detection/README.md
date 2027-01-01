# State Management, NgRx, Change Detection, `OnPush`, Zone.js & Zoneless

![Angular Change Detection Modes](../../assets/angular/change-detection-onpush-zoneless.svg)

---

## 1. Pick the Simplest State Management That Fits
| App Complexity | Recommended Approach |
|---|---|
| Local component UI (modal open, active tab) | Local `signal()` / `computed()` |
| Feature-shared state (employee list + filter + loading) | Injectable **Signal Store Service** (`readonly` exposed signals + mutating methods) |
| Very large multi-team app with complex cross-feature events & time-travel debugging | **NgRx Store** (Actions → Reducers → Selectors → Effects) or **NgRx SignalStore** |

> **Common mistake:** Adding full Redux/NgRx boilerplate (actions/reducers/selectors/effects) for a 4-screen CRUD app! Start with clean Signal services; adopt NgRx when cross-feature coordination genuinely warrants it.

## 2. Change Detection: Default vs. `OnPush` vs. Zoneless
- **Default (Zone.js):** Zone monkey-patches `setTimeout`, DOM events, and `fetch`/`XHR`, re-checking the component tree frequently.
- **`ChangeDetectionStrategy.OnPush`:** Only checks the component subtree when an input reference changes, a DOM event fires inside it, an `async` pipe emits, or a **Signal read in its template updates**.
  - **Classic mutation bug:** `this.items.push(newItem)` keeps the exact same array reference → `OnPush` does **NOT** re-render! Always replace immutably: `this.items.update(list => [...list, newItem])`.
- **Zoneless Angular (`provideExperimentalZonelessChangeDetection()` in Angular 18/19 → stabilizing in newer releases):** Removes Zone.js overhead completely (~30KB+ bundle savings, cleaner stack traces, native `async/await` compatibility) driven cleanly by Signals and explicit notifications.
