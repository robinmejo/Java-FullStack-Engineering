# Core Architecture: Standalone Components, Templates, Directives, Pipes & Lifecycle

![Angular Standalone Architecture](../../assets/angular/angular-architecture.svg)

![Angular Component Lifecycle](../../assets/angular/component-lifecycle-hooks.svg)

![Angular Component Communication](../../assets/angular/component-communication.svg)

---

## 1. Standalone Components (Angular 19+ Default — No NgModules Needed!)
Modern Angular components are standalone by default (you don't even have to write `standalone: true` in Angular 19+!) and declare their own `imports` explicitly.

```typescript
import { ChangeDetectionStrategy, Component, input, output } from '@angular/core';
import { CurrencyPipe } from '@angular/common';
import { Employee } from '../models/employee.model';

@Component({
  selector: 'app-employee-card',
  imports: [CurrencyPipe],
  templateUrl: './employee-card.component.html',
  styleUrl: './employee-card.component.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class EmployeeCardComponent {
  readonly employee = input.required<Employee>();
  readonly selected = output<number>();

  onSelect(): void {
    this.selected.emit(this.employee().id);
  }
}
```
```html
<article class="card" (click)="onSelect()">
  <h3>{{ employee().fullName }}</h3>
  <p>{{ employee().departmentName }} · {{ employee().role }}</p>
  <span class="meta">{{ employee().email }}</span>
</article>
```
```css
.card {
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  padding: 1rem;
  cursor: pointer;
}
.card:hover {
  border-color: #2563eb;
}
```

## 2. Built-In Control Flow, Directives, Pipes & Content Projection
- **New control flow (`@if`, `@for ... track`, `@switch`):** Faster, cleaner, and **requires `track item.id`** (prevents destroying/recreating DOM nodes on list updates!).
- **Directives:**
  - *Attribute directives* (change look/behavior, e.g., `[ngClass]`, custom `[appHasRole]` — remember UI hiding is UX only, never security!).
  - *Structural directives* (`*ngIf`/`*ngFor` legacy, now `@if`/`@for`).
- **Pipes:** Always **pure by default** (memoized on input reference — never mutate arrays expecting a pure pipe to re-run!). Avoid heavy method calls inside templates (`{{ computeTotal() }}` runs on every check!).
- **Content Projection (`<ng-content>`):** Build reusable modal/card/toolbar shells accepting arbitrary parent markup.
