> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Pengaturan Alamat OTA & WebSocket pada Perangkat ESP32

1. Sambungkan perangkat ESP32 ke mode konfigurasi Wi-Fi (Captive Portal `192.168.4.1`).
2. Buka tab **Pengaturan Lanjutan (Advanced)**.
3. Isi alamat **OTA Server URL** dengan:
   - Mode Lokal: `http://<IP-LAPTOP>:8003/mrgreat/ota/` (atau port `8002` jika melalui `manager-api`)
   - Mode Hosting: `https://domainanda.com/mrgreat/ota/`
4. Simpan pengaturan dan restart perangkat ESP32.
