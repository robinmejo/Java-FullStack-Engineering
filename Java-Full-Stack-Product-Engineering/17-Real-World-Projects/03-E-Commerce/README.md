# Full-Stack E-Commerce Application

## Scope

User management, catalogue, search, cart, checkout, order, inventory, payment simulation, tracking, and admin dashboard.

## Core Flow

```text
cart -> checkout -> validate stock -> reserve inventory
-> payment -> create order -> publish event -> notify
```

## Data Design

Separate mutable cart state from committed order and line items. Preserve order data as snapshots so later catalogue changes do not rewrite history.

## Technical Slice: Reserve Inventory

```sql
UPDATE inventory
SET available_quantity = available_quantity - :quantity
WHERE product_id = :product_id
  AND available_quantity >= :quantity;
```

Validate `quantity > 0` before executing. One affected row means a reservation succeeded; zero means the product is missing or stock is insufficient. For an order containing several products, use a transaction and a consistent lock/update order, then persist the reservation/order record. Add an idempotency key so a retried checkout cannot reserve twice.

## Reliability

Use idempotent checkout, inventory reservation, payment reference, retry-safe event publication, and compensation or recovery state.

## Acceptance Criteria

- No overselling under concurrent checkout.
- Cart and order prices are traceable.
- Payment retry does not duplicate an order.
- Search and list responses are paginated.
- Admin and customer endpoints enforce separate authority.
