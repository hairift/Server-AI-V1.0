> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Panduan Instalasi Manual (Tanpa Docker — Mode Pengembangan Laptop)

Panduan ini menjelaskan cara menjalankan **MrGreat Server** secara manual di laptop Windows/macOS/Linux **tanpa Docker** untuk pengujian langsung bersama perangkat ESP32 di jaringan lokal.

## Prasyarat
- **Python 3.11+** (untuk `mrgreat-server`)
- **Node.js 18+** & npm (untuk `manager-web`)
- **Java 21 (JDK 21)**, Maven, MySQL 8+, dan Redis (opsional, jika ingin menjalankan `manager-api`)
- **FFmpeg** terpasang dan tersedia di `PATH` sistem

## 1. Menjalankan Core Server (`mrgreat-server`)
```powershell
cd main/mrgreat-server
pip install -r requirements.txt
```
Buat folder `data/` lalu salin pengaturan yang ingin diubah ke `data/.config.yaml` (atau sesuaikan langsung di `config.yaml`):
- Pilih LLM gratis/berbayar/offline: `PteroAILLM`, `GroqLLM`, `OpenRouterLLM`, `NvidiaNIMLLM`, `GeminiLLM`, `OpenAILLM`, atau `OllamaLLM`.
- Pilih ASR: `GroqWhisperASR` (disarankan, gratis & super cepat untuk Bahasa Indonesia) atau `SherpaLocalASR` (offline).
- Pilih TTS: `EdgeTTS` (`id-ID-GadisNeural` / `id-ID-ArdiNeural`), `SupertonicTTS`, atau `ElevenLabsTTS`.

Jalankan server:
```powershell
python app.py
```
Server akan aktif pada:
- **WebSocket:** `ws://<IP-LOKAL>:8000/mrgreat/v1/` (juga kompatibel dengan `/mrgreat/v1/`)
- **HTTP OTA & Vision:** `http://<IP-LOKAL>:8003/mrgreat/ota/`

## 2. Menjalankan Konsol Web (`manager-web`)
```powershell
cd main/manager-web
npm install
npm run serve
```
Buka browser pada `http://localhost:8001`. Antarmuka tersedia dalam **Bahasa Indonesia (default)** dan **English**.

## 3. Menjalankan Backend API (`manager-api`)
Sesuaikan kredensial MySQL dan Redis pada `main/manager-api/src/main/resources/application-dev.yml`, lalu jalankan:
```powershell
cd main/manager-api
mvn spring-boot:run
```
Liquibase akan otomatis menginisialisasi skema database dan kurasi penyedia AI Indonesia (`202612060001.sql`).
