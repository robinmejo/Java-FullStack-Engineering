# Low-Level Design

## Learning Objectives

- Translate requirements into entities and responsibilities.
- Build extensible, testable class relationships.
- Address concurrency and failure behavior.
- Communicate class diagrams and execution flows.

## Required Structure

For each LLD problem:

1. Requirements
2. Assumptions
3. Functional requirements
4. Non-functional requirements
5. Entities and responsibilities
6. Relationships
7. Patterns
8. Class diagram
9. Java implementation
10. Execution flow
11. Extensibility
12. Concurrency
13. Testing
14. Tradeoffs

## LLD Problems

- Parking lot
- Library management
- Elevator
- Movie ticket booking
- Splitwise
- Food delivery
- Notification system
- Payment system
- Rate limiter
- Logging framework
- Cab booking
- Inventory management

## Parking Lot Example

Model vehicles and slots around explicit responsibilities:

```text
ParkingLot
  -> floor and slot inventory
  -> allocation strategy
  -> ticket creation
  -> payment and receipt
```

Use interfaces for allocation strategy and pricing. Concurrency must reserve a slot and create a ticket atomically.

## Minimal Allocation Slice

```java
enum VehicleType { MOTORCYCLE, CAR, TRUCK }

record Vehicle(String plate, VehicleType type) {}
record Ticket(String id, String spotId, Instant issuedAt) {}

final class ParkingSpot {
    private final String id;
    private final Set<VehicleType> supportedTypes;
    private Vehicle parked;

    ParkingSpot(String id, Set<VehicleType> supportedTypes) {
        this.id = id;
        this.supportedTypes = Set.copyOf(supportedTypes);
    }

    String id() { return id; }

    synchronized boolean canFit(Vehicle vehicle) {
        return parked == null && supportedTypes.contains(vehicle.type());
    }

    synchronized void assign(Vehicle vehicle) {
        if (parked != null || !supportedTypes.contains(vehicle.type())) {
            throw new IllegalStateException("Spot is not available for vehicle");
        }
        parked = vehicle;
    }
}

interface ParkingPolicy {
    Optional<ParkingSpot> findAvailable(
        List<ParkingSpot> spots, Vehicle vehicle);
}

final class FirstFitPolicy implements ParkingPolicy {
    public Optional<ParkingSpot> findAvailable(
            List<ParkingSpot> spots, Vehicle vehicle) {
        return spots.stream().filter(spot -> spot.canFit(vehicle)).findFirst();
    }
}

final class ParkingLot {
    private final List<ParkingSpot> spots;
    private final ParkingPolicy policy;

    ParkingLot(List<ParkingSpot> spots, ParkingPolicy policy) {
        this.spots = List.copyOf(spots);
        this.policy = policy;
    }

    synchronized Ticket park(Vehicle vehicle) {
        ParkingSpot spot = policy.findAvailable(spots, vehicle)
            .orElseThrow(() -> new IllegalStateException("Lot is full"));
        spot.assign(vehicle);
        return new Ticket(UUID.randomUUID().toString(),
            spot.id(), Instant.now());
    }
}
```

This is a Java fragment; standard `java.time`, `java.util`, and `java.util.stream` imports are assumed. `ParkingLot` owns allocation coordination; `ParkingPolicy` chooses a compatible spot; `ParkingSpot.assign` rechecks and enforces its empty-to-occupied invariant. The synchronized method is a simple single-process solution, not a distributed lock. A production multi-instance system needs a durable atomic reservation in its authoritative store.

Before implementing the omitted types, define behavior for duplicate plates, retries, release, and simultaneous requests. Test two threads competing for the final spot and assert only one ticket is issued.
