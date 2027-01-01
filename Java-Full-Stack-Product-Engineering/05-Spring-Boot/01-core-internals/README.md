# Spring Boot Core Internals: Auto-Config, Starters, Startup & Config

## 1. What `@SpringBootApplication` Actually Combines
1. **`@SpringBootConfiguration`** (marks root `@Configuration`)
2. **`@ComponentScan`** (scans current package downward)
3. **`@EnableAutoConfiguration`** → reads `META-INF/spring/org.springframework.boot.autoconfigure.AutoConfiguration.imports` (Spring Boot 3.x; replaced legacy `spring.factories`!).

## 2. How Auto-Configuration Works (Conditionals — Zero Magic!)
Every auto-config class uses **`@ConditionalOn*`** guards so it backs off automatically when you supply your own bean or lack a dependency:
- `@ConditionalOnClass(DataSource.class)` — active only if JDBC/Hikari is on the classpath
- `@ConditionalOnMissingBean(ObjectMapper.class)` — creates default unless you declared your own `@Bean`
- `@ConditionalOnProperty(name = "app.feature.x", havingValue = "true")`
- **Debug tip:** Run with `--debug` to print the **Condition Evaluation Report** showing exactly *why* each auto-config matched or did not match!

## 3. Starter Dependencies & Embedded Servers
- Starters (`spring-boot-starter-web`, `spring-boot-starter-data-jpa`, `spring-boot-starter-security`) are curated POM descriptors aligning compatible dependency versions (managed by `spring-boot-dependencies` BOM).
- Embedded **Tomcat** (default inside `spring-boot-starter-web`) boots inside your `java -jar app.jar` process — swap to Jetty/Undertow easily, or enable **Java 21 Virtual Threads** with `spring.threads.virtual.enabled=true`!

## 4. Properties Precedence & Profiles
Common order (higher overrides lower):
1. Command-line args (`--server.port=9090`)
2. OS environment variables (`SERVER_PORT=9090`)
3. Profile-specific YAML (`application-prod.yml`)
4. Default `application.yml`

```yaml
spring:
  application:
    name: employee-service
  threads:
    virtual:
      enabled: true
  jpa:
    open-in-view: false       # ALWAYS disable OSIV in production!
    hibernate:
      ddl-auto: validate      # NEVER update/create-drop in prod — use Flyway/Liquibase!
server:
  shutdown: graceful          # Finish in-flight requests on SIGTERM
```
