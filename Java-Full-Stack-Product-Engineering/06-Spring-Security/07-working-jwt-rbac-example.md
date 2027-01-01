# Working Stateless JWT + RBAC Configuration Blueprint (Spring Security 6.4)

> **Status:** Reference Spring Boot 3.4 / Security 6.4 configuration blueprint (not built via Maven inside this offline sandbox — full Maven project integration happens in Batch 12 Project 1).

```java
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.HttpMethod;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.config.Customizer;
import org.springframework.security.config.annotation.authentication.configuration.AuthenticationConfiguration;
import org.springframework.security.config.annotation.method.configuration.EnableMethodSecurity;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.http.SessionCreationPolicy;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.security.web.authentication.UsernamePasswordAuthenticationFilter;

@Configuration
@EnableMethodSecurity
public class SecurityConfig {

    @Bean
    SecurityFilterChain securityFilterChain(HttpSecurity http, JwtAuthenticationFilter jwtFilter) throws Exception {
        return http
                .cors(Customizer.withDefaults())
                // Pure Bearer-token stateless API; if /auth/refresh uses cookies, enforce SameSite + Origin/CSRF check!
                .csrf(csrf -> csrf.disable())
                .sessionManagement(sm -> sm.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
                .headers(h -> h
                        .frameOptions(f -> f.deny())
                        .contentTypeOptions(Customizer.withDefaults()))
                .authorizeHttpRequests(auth -> auth
                        .requestMatchers("/api/v1/auth/login", "/api/v1/auth/refresh").permitAll()
                        .requestMatchers("/actuator/health/**").permitAll()
                        .requestMatchers(HttpMethod.DELETE, "/api/v1/employees/**").hasRole("ADMIN")
                        .requestMatchers("/api/v1/**").authenticated()
                        .anyRequest().denyAll()) // strict deny-by-default!
                .addFilterBefore(jwtFilter, UsernamePasswordAuthenticationFilter.class)
                .build();
    }

    @Bean
    PasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder(12);
    }

    @Bean
    AuthenticationManager authenticationManager(AuthenticationConfiguration config) throws Exception {
        return config.getAuthenticationManager();
    }
}
```

## Critical Checklist Before Production
- [ ] Add custom `AuthenticationEntryPoint` (`401` JSON) and `AccessDeniedHandler` (`403` JSON).
- [ ] Add explicit `CorsConfigurationSource` bean allowing only exact frontend origin(s).
- [ ] Reject expired/invalid tokens gracefully inside `JwtAuthenticationFilter` (clear context, let `ExceptionTranslationFilter` return `401` — never crash with 500!).
- [ ] Keep JWT signing keys externalized via env vars / Secrets Manager and support key rotation (`kid` header + JWKS).
- [ ] Write `@WebMvcTest` / `@SpringBootTest` + `MockMvc` security tests covering anonymous (`401`), wrong role (`403`), cross-tenant IDOR (`403`/`404`), and valid (`200`).
