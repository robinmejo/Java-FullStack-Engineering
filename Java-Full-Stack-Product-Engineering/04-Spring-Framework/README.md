# Spring Framework

## Learning Objectives

- Explain IoC, dependency injection, bean lifecycle, scopes, and configuration.
- Understand proxies, AOP, events, and `ApplicationContext`.
- Diagnose bean creation, circular dependency, and proxy failures.

## Dependency Injection

```java
@Service
public class EmployeeService {
    private final EmployeeRepository repository;

    public EmployeeService(EmployeeRepository repository) {
        this.repository = repository;
    }
}
```

Constructor injection makes required dependencies explicit and keeps objects easy to test.

## Java Configuration and Bean Resolution

```java
@Configuration
class EmployeeConfiguration {
    @Bean
    Clock applicationClock() {
        return Clock.systemUTC();
    }
}

@Service
class EmployeeService {
    private final EmployeeRepository repository;
    private final Clock clock;

    EmployeeService(EmployeeRepository repository, Clock clock) {
        this.repository = repository;
        this.clock = clock;
    }
}
```

At startup, component scanning registers the service definition; the configuration method registers the `Clock` bean. The container resolves both constructor parameters before publishing the service. Replacing `Clock` with a fixed clock in a test makes time-dependent behavior deterministic.

## Internal Flow

1. Start `ApplicationContext`.
2. Discover and register bean definitions.
3. Resolve constructor and property dependencies.
4. Instantiate beans.
5. Apply post-processors.
6. Initialize beans.
7. Publish ready application events.
8. Destroy beans on shutdown.

## AOP

Spring AOP commonly uses proxies for method interception. It can add transactions, security, metrics, or logging around a method. It is not a universal way to intercept private method calls or `this`-based self-invocation.

```java
@Service
class ReportService {
    @Transactional(readOnly = true)
    public Report load(String id) {
        return repository.findById(id).orElseThrow();
    }
}
```

The call must cross the Spring-managed proxy for the annotation advice to run. Calling `this.load(id)` from another method in the same instance bypasses the proxy in the default proxy mode.

## Bean Scopes

| Scope | Lifetime |
|---|---|
| singleton | One container instance per bean definition |
| prototype | New instance per request |
| request | HTTP request in a web context |
| session | HTTP session in a web context |

## Circular Dependencies

Constructor circular dependencies are unresolved and indicate wrong ownership or missing abstraction. Refactor one side or introduce an operation boundary. Singleton field-injection circularity is also avoidable by constructor injection.

## Exercises

1. Configure an app with Java configuration and profiles.
2. Add a before/after method interceptor.
3. Trace a bean lifecycle with callbacks.
4. Refactor field injection to constructor injection.
