# API Gateway, Service Discovery, Config, REST vs. gRPC & Sync vs. Async

![API Gateway and Service Discovery](../../assets/microservices/api-gateway-service-discovery.svg)

---

## 1. Platform Building Blocks
- **API Gateway** (Spring Cloud Gateway / Envoy / Kong): TLS termination, JWT validation, rate limiting, routing, request IDs, CORS. *Keep business logic OUT of the gateway!*
- **Service Discovery:** In Kubernetes, **native DNS + `Service` objects** handle discovery and load balancing cleanly (Eureka/Consul mostly for non-K8s JVM stacks).
- **Centralized Config:** ConfigMaps / Secrets / Spring Cloud Config / AWS Parameter Store & Secrets Manager.

## 2. REST vs. gRPC & Synchronous vs. Asynchronous

| Criterion | REST (HTTP/JSON) | gRPC (HTTP/2 + Protobuf) | Async Events (Kafka) |
|---|---|---|---|
| Best for | Public/Angular APIs, CRUD | Internal low-latency service-to-service | Cross-service decoupling, fan-out, spikes |
| Coupling | Temporal (caller waits) | Temporal (caller waits) | **Decoupled in time & space!** |
| Contract | OpenAPI / JSON | Strict `.proto` binary schema | Avro / JSON Schema + Schema Registry |
| Latency chaining risk | High if 5 hops deep (`0.99^5 = 95%` availability!) | Lower per-hop, still chained | Eliminated for non-critical downstream work |
