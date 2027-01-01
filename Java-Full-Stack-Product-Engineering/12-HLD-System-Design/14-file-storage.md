# HLD 14 — File Storage & Sync (Google Drive / Dropbox)

## 1. Architecture Diagram
![File Storage & Sync (Google Drive / Dropbox) Architecture](../assets/system-design/hld-14-file-storage.svg)

## 2. Functional Requirements
- Upload/download large files, folder hierarchy, file versioning, incremental delta sync, sharing ACLs, conflict handling.

## 3. Non-Functional Requirements
- Durable (99.999999999% object storage), fast incremental edits, resume interrupted uploads.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- Splitting files into **4 MB content-addressed chunks** lets editing 1 sentence in a 200 MB file upload only 4 MB + deduplicates identical blocks!

## 5. API Design
- `POST /api/v1/files/init` · `GET /api/v1/files/{id}/changes?cursor=...` · `POST /api/v1/files/{id}/share`

## 6. Data Modeling & Database Selection
- `files(id, parent_id, name, current_version)`, `file_versions(id, file_id, version_no, block_hashes[])`, `blocks(sha256 PK, s3_key)`, `acls`.

**Database choice:** S3 (encrypted immutable content-addressed blocks) + PostgreSQL (metadata, versions, ACLs) + Notification/Sync Service.

## 7. Components & Responsibilities
- Chunking Client, Metadata API, Block Storage (S3), Sync/Long-Poll Service, Async Virus Scan & Thumbnail Workers.

## 8. Data Flow (Read & Write Paths)
- Client chunks file → computes SHA-256 → asks Metadata API which blocks are missing → uploads missing blocks directly to S3 via pre-signed URLs → commits new `file_version` → pushes delta notice to other devices.

## 9. Synchronous vs. Asynchronous Communication
- Metadata commit sync; thumbnailing, virus scan, OCR indexing, and offline notifications async.

## 10. Caching Strategy
- Cache hot metadata trees & ACL checks in Redis (invalidate immediately on permission revoke!).

## 11. Scaling Strategy
- Shard metadata DB by `workspace_id`/`owner_id`; S3 scales infinitely horizontally.

## 12. Security Boundaries
- Encrypt at rest (KMS) + TLS in transit; strict ACL inheritance checks; short-lived pre-signed URLs; quarantine malware.

## 13. Failure Scenarios & Recovery
- Interrupted upload → resume seamlessly by skipping already-uploaded block hashes; concurrent offline edit → preserve **both** as conflicted copy (never silently overwrite user work!).

## 14. Bottlenecks
- Hot shared company folder syncing to 50k laptops (use fan-out batching + CDN!).

## 15. Trade-Offs
- Content-defined chunking (dedup + tiny diffs) vs. simple whole-file upload (simpler, wasteful for big mutable files).

## 16. Interview Follow-Up Questions
- Garbage-collecting orphaned unreferenced blocks (ref-counting + delayed sweep), LAN sync, ransomware rollback.
