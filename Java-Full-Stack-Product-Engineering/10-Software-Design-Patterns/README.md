# Software Design Patterns

## Learning Objectives

- Select patterns that solve a real variability or responsibility problem.
- Compare creation, structure, and behavior patterns.
- Distinguish patterns from architecture.

## Creational

| Pattern | Use |
|---|---|
| Singleton | One managed instance, but Spring singleton is container scope, not global process ownership |
| Factory | Encapsulate implementation selection |
| Abstract Factory | Create compatible implementation families |
| Builder | Construct complex immutable objects |
| Prototype | Clone configurable prototypes where appropriate |

## Structural

Adapter, decorator, facade, proxy, composite, bridge, and flyweight reduce coupling or add behavior while preserving contracts.

## Behavioral

Strategy, observer, command, template method, state, chain of responsibility, iterator, mediator, and visitor separate behavior and interactions.

## Spring-Friendly Strategy Example

```java
interface TaxCalculator {
    TaxResult calculate(TaxRequest request);
}

@Component
class IndiaTaxCalculator implements TaxCalculator {
    // implementation
}

@Component
class CheckoutService {
    private final Map<String, TaxCalculator> calculators;

    CheckoutService(Map<String, TaxCalculator> calculators) {
        this.calculators = calculators;
    }
}
```

The map type and bean naming must match the application's strategy resolution design. Do not implement a strategy registry if a single implementation is sufficient.

## Architectural Patterns

- Layered architecture: isolate dependencies and responsibilities.
- Hexagonal architecture: model ports and adapters around application behavior.
- Clean architecture: keep business rules independent of frameworks and delivery.
- MVC: separate input, presentation, and application behavior.

## Anti-Pattern Warning

A pattern adds classes and indirection. Use it only when the benefit is greater than the cost of added abstraction.
