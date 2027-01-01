# TypeScript 5 for Angular Engineers

## 1. Core Types, `interface` vs. `type`, Unions, Intersections & Enums
- Enable **`"strict": true`** and **`"strictTemplates": true`** in `tsconfig.json` — catches null/undefined bugs at compile time before Angular ships!
- **`interface` vs. `type`:** Use `interface` for object/DTO contracts (extendable, clear error messages). Use `type` for unions (`'ACTIVE' | 'ARCHIVED'`), intersections (`A & B`), tuples, and mapped types.
- **Avoid TypeScript `enum` when a string literal union works:** `type Role = 'ADMIN' | 'HR' | 'EMPLOYEE';` emits zero runtime JS, tree-shakes cleanly, and narrows perfectly in `switch`!

## 2. Generics, Type Narrowing, Type Guards & Utility Types
```typescript
export interface ApiResponse<T> {
  data: T;
  timestamp: string;
}

export interface Employee {
  id: number;
  fullName: string;
  email: string;
  departmentName: string;
  role: 'ADMIN' | 'HR' | 'EMPLOYEE';
}

// Built-in utility types eliminate duplicate DTOs!
export type CreateEmployeePayload = Omit<Employee, 'id'>;
export type UpdateEmployeePayload = Partial<Pick<Employee, 'fullName' | 'departmentName'>>;
export type RoleCounts = Record<Employee['role'], number>;

// Discriminated union + type narrowing (zero `any`!)
export type AsyncState<T> =
  | { status: 'idle' }
  | { status: 'loading' }
  | { status: 'ready'; data: T }
  | { status: 'error'; message: string };

// Custom type guard
export function isEmployee(value: unknown): value is Employee {
  return typeof value === 'object' && value !== null && 'id' in value && 'email' in value;
}
```

## 3. Classes, Decorators, Promises, `async/await` & ES Modules
- **Classes & Modules:** Prefer ES `import`/`export` named exports; keep domain models as interfaces/types and reserve classes for Angular `@Component`/`@Injectable` services.
- **Decorators:** Metadata hooks (`@Component`, `@Injectable`, `@Directive`, `@Pipe`) powering Angular's compiler. *(Modern Angular also replaces `@Input()`/`@Output()` decorators with signal functions `input()`/`output()`!)*
- **`Promise` vs. `Observable`:**
  - `Promise` / `async/await`: Single future value, **eager**, **not cancellable** natively.
  - `Observable` (RxJS): 0..N values over time, **lazy**, **cancellable** on unsubscribe, rich operators (`debounceTime`, `switchMap`, `retry`). *(Use `firstValueFrom()` only when explicitly bridging to `Promise`.)*
- **Common mistake:** Using `any` to silence compiler errors. Use `unknown` and narrow with a type guard!
