# LLD 12 — Inventory Management System

1. **Requirements:** Track SKU stock across multiple warehouses using **`available`** and **`reserved`** counts; reserve on checkout (with TTL expiry); commit on payment success; release on cancel/expiry; zero overselling under flash sales; complete movement audit log.
2. **Assumptions:** Quantities always positive integers; invariant `available >= 0 && reserved >= 0`.
3. **Entities & Responsibilities:** `InventoryService`, `WarehouseStock` (`sku`, `warehouseId`, `available`, `reserved`, `version`), `Reservation` (`HELD`, `COMMITTED`, `RELEASED`, `EXPIRED`), `AllocationPolicy`, `StockMovementLog`.
4. **Relationships:** `InventoryService` picks warehouse via `AllocationPolicy`, updates `WarehouseStock` atomically, records `Reservation` & `StockMovementLog`.
5. **Pattern Selection:** **Strategy** (`AllocationPolicy`), **State** (`ReservationState`).
6. **UML Class Diagram:**
   ![Inventory Management UML](../../assets/lld/12-inventory-management-uml.svg)
7. **Database-Level Production Guard (Zero Overselling!):**
```sql
UPDATE warehouse_stock
SET available = available - :qty,
    reserved  = reserved  + :qty,
    version   = version   + 1
WHERE sku = :sku
  AND warehouse_id = :wh
  AND available >= :qty;
```
8. **Execution Flow:** Check `idempotencyKey` → atomically reserve → create TTL reservation → on payment commit (`reserved -= qty`) or release (`reserved -= qty, available += qty`) → append immutable `StockMovementLog`.
9. **Testing:** 50 concurrent threads reserving 1 unit with `available = 5` → **strictly 5 succeed, 45 fail**; double-release blocked!
10. **Concurrency:** Atomic conditional SQL `UPDATE` (hot SKU) or sorted per-`(sku, warehouseId)` locks in memory.
11. **Trade-Offs:** Reserving on *add-to-cart* enables hoarding DoS — reserve at **checkout start** with short TTL (5–15 min)!
12. **Interview Discussion & Follow-Ups:** Split-shipment across 2 warehouses, damaged/returned stock quarantine, backorders, restock sync.
