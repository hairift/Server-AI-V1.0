> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Integrasi Pengenalan Sidik Suara (Voiceprint 3DSpeaker)

Fitur Voiceprint memungkinkan MrGreat mengenali siapa yang sedang berbicara (misalnya mahasiswa, dosen, atau pemilik perangkat).

Atur endpoint layanan 3DSpeaker (port `8005`) di `config.yaml`:
```yaml
voiceprint:
  url: "http://127.0.0.1:8005/voiceprint"
  similarity_threshold: 0.4
```
