> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Integrasi Fish Speech Voice Clone (Gratis / Lokal)

Fish Speech mendukung kloning suara Bahasa Indonesia & Inggris secara gratis di server lokal/GPU.

1. Jalankan layanan API Fish Speech lokal di port `8080`.
2. Aktifkan `FishSpeech` pada bagian `TTS:` di `config.yaml`:
   ```yaml
   TTS:
     FishSpeech:
       type: fishspeech
       api_url: http://127.0.0.1:8080/v1/tts
       reference_id: "suara_ucic"
       format: wav
   ```
