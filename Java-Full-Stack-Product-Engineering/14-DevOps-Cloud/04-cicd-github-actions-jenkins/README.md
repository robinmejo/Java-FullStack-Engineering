# CI/CD: GitHub Actions & Jenkins

![CI/CD GitHub Actions Pipeline](../../assets/devops/cicd-github-actions-pipeline.svg)

- **GitHub Actions:** YAML workflows under `.github/workflows/ci.yml` — run compile, unit tests, Testcontainers ITs, SonarQube/Trivy scans, Docker build, push to ECR/GHCR, deploy staging → smoke tests → manual/canary prod promotion.
- **Security rule:** Pin third-party actions by commit SHA, grant minimal `permissions: contents: read`, and use **OIDC federation** instead of static AWS access keys!
- **Jenkins:** Declarative `Jenkinsfile` (`agent`, `stages`, `post { always { ... } }`) common in self-hosted enterprises.
