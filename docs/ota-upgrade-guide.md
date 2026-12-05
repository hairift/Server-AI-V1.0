> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Panduan Pembaruan Firmware OTA (Over-The-Air)

Konsol Web MrGreat menyediakan menu **Manajemen OTA** untuk mendistribusikan file binary firmware (`.bin`) ke seluruh perangkat ESP32 yang terdaftar.

1. Masuk ke Konsol Web sebagai Super Admin.
2. Buka menu **Lainnya -> Manajemen OTA**.
3. Unggah file firmware `.bin` baru dan tentukan nomor versi (misal `1.1.0`).
4. Perangkat ESP32 akan otomatis memeriksa versi terbaru saat boot melalui endpoint `/mrgreat/ota/`.
