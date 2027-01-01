# LLD 03 — Elevator System

1. **Requirements:** Multi-floor building (`1..N`) with `M` elevators; hall calls (`floor, UP/DOWN`), internal cabin calls (`targetFloor`); optimize average wait time & avoid starvation.
2. **Assumptions:** Uniform elevator capacity & speed; discrete simulation `step()` for deterministic unit testing.
3. **Entities & Responsibilities:** `ElevatorController` (receives hall calls, runs scheduler), `ElevatorCar` (maintains `currentFloor`, `Direction`, sorted UP/DOWN stop sets), `SchedulerStrategy` (picks best car), `Request` (record).
4. **Relationships:** `ElevatorController` manages `1..* ElevatorCar`, delegates car selection to `SchedulerStrategy`.
5. **Pattern Selection:** **Strategy** (`SchedulerStrategy` — `NearestLookScheduler`, `ZoneBasedScheduler`), **State** (`MOVING_UP`, `MOVING_DOWN`, `IDLE`, `MAINTENANCE`).
6. **UML Class Diagram:**
   ![Elevator System UML](../../assets/lld/03-elevator-system-uml.svg)
7. **Core Java Sketch (LOOK Algorithm Stop Sets):**
```java
// TreeSet automatically keeps UP stops ascending and DOWN stops descending!
private final java.util.NavigableSet<Integer> upStops = new java.util.TreeSet<>();
private final java.util.NavigableSet<Integer> downStops = new java.util.TreeSet<>(java.util.Comparator.reverseOrder());
```
8. **Execution Flow:** LOOK serves all requests in current direction up to the highest/lowest pending stop, then flips direction (never wastes travel to empty top/bottom floors like naive SCAN!).
9. **Testing:** Idle car picks nearest; car moving UP picks floor above it instead of reversing; direction flips cleanly once queue empties; maintenance mode skipped.
10. **Concurrency:** Protect each car's stop sets with a per-car `ReentrantLock`; dispatch loop reads lightweight immutable snapshots to avoid deadlocks.
11. **Trade-Offs:** `NearestLookScheduler` minimizes simple wait times; large skyscrapers use **Destination Dispatch** (grouping passengers going to similar floors) and **Zoning**.
12. **Interview Follow-Ups:** Weight/capacity limits (skip hall calls if full!), VIP/emergency override, power-failure floor homing, starvation bounds.
