# Angular Testing & End-to-End Journeys

- **Service tests:** `HttpTestingController` (`provideHttpClientTesting()`) verifies exact URL, method, headers (Bearer JWT!), query params, and error handling.
- **Component tests:** Test rendered DOM, Signal/input updates, user clicks, disabled submit buttons, and validation messages — **never** test private helper methods.
- **E2E (Playwright recommended):** Cover the top 5–8 revenue/security journeys (`login → create → search → role blocked → logout`); run against Docker Compose / ephemeral preview stack; record traces & screenshots on failure.
