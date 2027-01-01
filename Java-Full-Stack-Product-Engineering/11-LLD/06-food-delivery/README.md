# LLD 06 — Food Delivery System

1. **Requirements:** Browse open restaurants & menus; cart checkout; restaurant accepts/rejects; **assign available delivery partner**; track order lifecycle (`CREATED → CONFIRMED → PREPARING → PICKED_UP → DELIVERED` / `CANCELLED`); notify user on transitions.
2. **Assumptions:** Single-restaurant cart per order; simulated geo distance.
3. **Entities & Responsibilities:** `OrderService`, `Order` (enforces valid `OrderState` transitions!), `Restaurant`/`MenuItem`, `DeliveryPartner`, `DeliveryMatcher`, `OrderObserver`.
4. **Relationships:** `Order` references `Restaurant` + optional `DeliveryPartner`; `OrderService` invokes `DeliveryMatcher` & notifies `OrderObserver`s.
5. **Pattern Selection:** **State** (strict lifecycle guards — cannot jump `CREATED → DELIVERED`!), **Strategy** (`DeliveryMatcher`: nearest, highest-rated), **Observer** (SMS/Push/UI events).
6. **UML Class Diagram:**
   ![Food Delivery UML](../../assets/lld/06-food-delivery-uml.svg)
7. **State Transition Guard:**
```java
private static final java.util.Map<OrderState, java.util.Set<OrderState>> ALLOWED = java.util.Map.of(
    OrderState.CREATED, java.util.Set.of(OrderState.CONFIRMED, OrderState.CANCELLED),
    OrderState.CONFIRMED, java.util.Set.of(OrderState.PREPARING, OrderState.CANCELLED),
    OrderState.PREPARING, java.util.Set.of(OrderState.PICKED_UP),
    OrderState.PICKED_UP, java.util.Set.of(OrderState.DELIVERED));
```
8. **Execution Flow:** Validate cart & prices server-side (never trust client price!) → reserve order → notify restaurant → assign driver atomically → emit status updates.
9. **Testing:** Illegal transition throws `IllegalStateException`; two orders racing for same driver assign only one; restaurant closed rejects checkout.
10. **Concurrency:** Atomic `driver.tryReserve()` (`AtomicBoolean.compareAndSet(true, false)`) prevents double-assigning one courier!
11. **Trade-Offs:** Snapshot menu item prices onto `OrderLineItem` at checkout so future menu edits never alter historical orders.
12. **Interview Follow-Ups:** No driver accepts within 60s (expand radius + retry), courier cancels mid-way, multi-stop batching, surge delivery fees.
