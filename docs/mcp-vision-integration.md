> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Integrasi Analisis Visual (ESP32-CAM / VLLM)

MrGreat Server menyediakan endpoint HTTP Vision di `http://<host>:8003/mcp/vision/explain`.

Konfigurasikan penyedia VLLM pada `config.yaml`:
- **`GeminiVLLM` [Gratis/Berbayar]:** `gemini-2.0-flash` via OpenAI-compatible endpoint Google.
- **`GroqVLLM` [Gratis]:** `llama-3.2-11b-vision-preview`.
- **`OpenAIVLLM` [Berbayar]:** `gpt-4o-mini`.
