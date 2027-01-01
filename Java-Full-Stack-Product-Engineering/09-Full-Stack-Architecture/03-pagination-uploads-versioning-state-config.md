# Pagination, File Uploads, API Versioning, State & Configuration

| Concern | Production Full-Stack Pattern |
|---|---|
| **Pagination** | Server-side offset (`page`, `size`, capped `<= 100`) for admin tables; **cursor/keyset** for huge feeds (`created_at, id`). Preserve page/sort/filter in **URL query params** so refresh & sharing links work! |
| **File Uploads** | For big files (>5–10 MB), **never stream through Spring Boot RAM!** Request a short-lived **S3 pre-signed URL** from Spring Boot → Angular uploads directly to S3 → confirms key to backend! |
| **API Versioning** | `/api/v1/...` URI prefix; make additive fields backward-compatible so older cached Angular browser tabs never break mid-deploy! |
| **Frontend Config** | Never bake environment secrets into Angular `environment.ts` (anyone can view JS bundles!). Serve runtime non-secret config (`/config.json`) if promoting one Docker image across Dev → Staging → Prod. |
| **State Freshness** | Show explicit `loading`, `empty`, `error`, and `retry` states — never leave spinners stuck forever! |
