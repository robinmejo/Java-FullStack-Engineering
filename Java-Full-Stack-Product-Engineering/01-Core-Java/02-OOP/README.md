# Object-Oriented Programming

## Learning Objectives

- Model state and behavior with classes and objects.
- Use encapsulation, inheritance, polymorphism, and abstraction deliberately.
- Apply composition and SOLID principles.
- Explain where inheritance is inappropriate.

## Fundamental Model

A class defines a type and responsibility. An object is a runtime instance with state. Encapsulation exposes operations while protecting invariants.

## Inheritance and Composition

Inheritance expresses an is-a relationship and creates coupling. Composition expresses has-a or uses-a behavior and is often more flexible.

```java
interface PaymentProcessor {
    PaymentResult pay(PaymentRequest request);
}

final class CardProcessor implements PaymentProcessor {
    @Override
    public PaymentResult pay(PaymentRequest request) {
        // Validate and call a payment provider.
        return new PaymentResult("AUTHORIZED");
    }
}

final class CheckoutService {
    private final PaymentProcessor paymentProcessor;

    CheckoutService(PaymentProcessor paymentProcessor) {
        this.paymentProcessor = paymentProcessor;
    }

    PaymentResult checkout(PaymentRequest request) {
        Objects.requireNonNull(request);
        return paymentProcessor.pay(request);
    }
}
```

`CheckoutService` depends on an interface, not a card implementation, which allows replacement and testing.

## SOLID

- **SRP:** one cohesive reason to change.
- **OCP:** extend behavior without rewriting stable code.
- **LSP:** substitutes must preserve base-type contracts.
- **ISP:** avoid large, unused interfaces.
- **DIP:** depend on abstractions owned near the business boundary.

## Encapsulation Example

```java
public final class BankAccount {
    private long balanceInMinorUnits;

    public void deposit(long amount) {
        if (amount <= 0) {
            throw new IllegalArgumentException("amount must be positive");
        }
        balanceInMinorUnits = Math.addExact(balanceInMinorUnits, amount);
    }

    public long balanceInMinorUnits() {
        return balanceInMinorUnits;
    }
}
```

The fields and business invariant are protected; callers cannot set a negative balance directly.

## Polymorphism

Polymorphism lets the caller depend on behavior while the runtime chooses an implementation.

```text
PaymentProcessor reference
  -> CardProcessor implementation
  -> WalletProcessor implementation
  -> MockPaymentProcessor implementation
```

## Common Mistakes

- Extending solely for code reuse.
- Exposing mutable internals.
- Making one class perform many unrelated responsibilities.
- Returning implementation types instead of behavior contracts.
- Treating abstractions as mandatory for trivial code.

## Interview Questions

1. Interface vs abstract class?
2. Composition vs inheritance?
3. Overloading vs overriding?
4. How does SOLID improve maintainability?
5. What breaks Liskov substitution?

## Exercises

1. Model a library with `Member`, `Book`, `Loan`, and `Reservation`.
2. Add a new notification channel through composition.
3. Refactor an inheritance hierarchy that violates LSP.
4. Write a test that proves constructor injection allows substitution.
