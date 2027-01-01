# AWS Cloud, Observability & Terraform IaC

![AWS VPC Reference Architecture](../../assets/devops/aws-vpc-reference-arch.svg)

| Service | Engineering Role | Security / Cost Rule |
|---|---|---|
| **VPC** | Network isolation (public ALB vs private app vs isolated DB subnets) | Never put RDS on a public subnet! |
| **EC2 / ECS / EKS** | Compute hosting Docker containers | Right-size instances, autoscale on CPU/latency |
| **S3** | Angular static SPA, file uploads, DB backups, Terraform state | Block public access by default; use CloudFront OAC & pre-signed URLs |
| **RDS (PostgreSQL)** | Managed Multi-AZ backups, PITR, automated failover | Encrypt at rest (KMS), enforce SSL, IAM/Secrets Mgr creds |
| **IAM** | Identity & least-privilege permissions | Roles over long-lived IAM keys; **zero `*:*` policies!** |
| **ALB / CloudWatch** | TLS, L7 routing, logs, metrics, alarms, dashboards | Alert on **symptoms** (5xx, p95, DB pool), not noisy CPU blips |
| **Terraform (IaC)** | Versioned reproducible infra (`plan` in PR → `apply` on merge) | Remote S3 backend + DynamoDB state locking |
