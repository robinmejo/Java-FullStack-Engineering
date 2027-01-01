# Git, GitHub, Maven & Gradle

- **Git core:** `merge` (preserves branch history) vs `rebase` (linear history — **never rebase shared `main` branches!**), `cherry-pick`, `git bisect` (binary search regression commit!), `git stash`, interactive squash before PR merge.
- **Maven (installed locally: 3.9.16):** `mvn clean verify` runs compile + unit + Failsafe integration tests; `pom.xml` uses BOM (`spring-boot-dependencies`), `dependency:tree` resolves version conflicts!
- **Gradle (reference only — not installed locally):** Kotlin DSL (`build.gradle.kts`), faster incremental build cache & task graph (`./gradlew check bootJar`).
