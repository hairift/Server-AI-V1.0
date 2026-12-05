> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Pertanyaan yang Sering Diajukan (FAQ)

### 1. Apakah wajib memakai Docker untuk development di laptop?
**Tidak.** Gunakan mode instalasi manual di [Deployment.md](Deployment.md) dengan Python 3.11 + Node.js 18+. Docker cukup digunakan saat hosting produksi ke Hostinger/VPS.

### 2. Penyedia LLM, ASR, dan TTS gratis apa yang paling cepat di Indonesia?
- **ASR:** `GroqWhisperASR` (`whisper-large-v3-turbo`, `language: id`) — gratis & latensi sangat rendah.
- **LLM:** `GroqLLM` (`llama-3.3-70b-versatile`) atau `PteroAILLM` (`https://ptero.pro/v1`).
- **TTS:** `EdgeTTS` (`id-ID-GadisNeural` / `id-ID-ArdiNeural`) atau `SupertonicTTS` (lokal).

### 3. Bagaimana cara menambahkan pengetahuan dokumen baru ke RAG Kampus UCIC?
Letakkan file `.pdf`, `.json`, `.txt`, `.md`, atau `.docx` ke dalam folder `main/mrgreat-server/data/knowledge/`, lalu restart server. Dataset utama `ucic_dataset.json` selalu aktif otomatis secara default.

### 4. Apakah firmware ESP32 lama tetap kompatibel dengan MrGreat Server?
**Ya.** Server mendukung rute WebSocket & OTA `/mrgreat/v1/` sekaligus mempertahankan kompatibilitas mundur dengan perangkat `MrGreat-Robot-v1.1`, `Riri-Boneka-v1.1`, dan `Sela-AI-V1.0`.
