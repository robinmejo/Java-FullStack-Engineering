# Linux Fundamentals & Networking Essentials

| Area | Essential Commands / Concepts | Production Use |
|---|---|---|
| **Files & Permissions** | `ls -la`, `chmod 640`, `chown`, `tail -f`, `grep -rn`, `find` | Log reading, least-privilege non-root container files |
| **Processes & Resources** | `ps aux`, `top`/`htop`, `kill -15` (SIGTERM graceful!) vs `-9` (SIGKILL!), `free -h`, `df -h` | Debugging OOM/disk-full/hung JVM shutdown |
| **Env Vars** | `env`, `export`, `.env` (never commit!) | 12-factor config & secrets injection |
| **Networking** | `DNS` (A/AAAA/CNAME/TTL), `HTTP/1.1` vs `HTTP/2`, `HTTPS/TLS 1.3`, ports (`80/443/5432/6379/9092`), `curl -v`, `ss -tulpn`, `dig` | Proving DNS, TLS cert, firewall, or port-bind issues fast |
