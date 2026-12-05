> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Panduan Build Image Docker MrGreat Server

Proyek ini menyediakan dua Dockerfile utama di direktori root:
- `Dockerfile-server`: Membangun image Python `mrgreat-server`.
- `Dockerfile-web`: Multi-stage build untuk frontend `manager-web` (Node 18), backend `manager-api` (Maven + Temurin 21), dan Nginx runtime.

## Perintah Build Lokal
```bash
# Build Core Python Server
docker build -f Dockerfile-server -t mrgreat-server:1.0.0 .

# Build Konsol Web & Java API
docker build -f Dockerfile-web -t mrgreat-web:1.0.0 .
```
