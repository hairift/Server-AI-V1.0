> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Panduan Hosting Produksi Full-Stack (Docker di Hostinger / VPS)

Panduan ini ditujukan untuk deployment produksi ke **Hostinger VPS** atau server Linux menggunakan **Docker Compose**.

![Arsitektur Sistem MrGreat Server](images/deploy-architecture.png)

## Port yang Dibutuhkan
| Port | Layanan | Keterangan |
| :--- | :--- | :--- |
| `8000` | `mrgreat-server` (WebSocket) | Koneksi real-time streaming audio ESP32 |
| `8002` | `manager-web` + `manager-api` (Nginx) | Konsol Web & REST API Manajemen |
| `8003` | `mrgreat-server` (HTTP) | Endpoint OTA & Analisis Visual (VLLM) |
| `3306` | MySQL | Basis data permanen konsol |
| `6379` | Redis | Cache sesi & konfigurasi cepat |

## Langkah Deployment
1. Kloning repositori ke VPS Hostinger:
   ```bash
   git clone https://github.com/hairift/Server-AI-V1.0.git
   cd Server-AI-V1.0/main/mrgreat-server
   ```
2. Siapkan konfigurasi di `data/.config.yaml` dan masukkan API key penyedia AI Anda.
3. Jalankan stack container:
   ```bash
   docker compose up -d --build
   ```
4. Konfigurasikan Reverse Proxy Nginx + SSL (Certbot/Cloudflare) agar perangkat ESP32 dapat terhubung secara aman melalui `wss://domainanda.com/mrgreat/v1/`.
