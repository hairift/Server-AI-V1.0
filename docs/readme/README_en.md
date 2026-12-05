# MrGreat Server (`Server-AI-V1.0`)

**MrGreat Server** is a low-latency ESP32 conversational AI server developed by **Muhammad Arif Triyana** at **Universitas Catur Insan Cendekia (UCIC)**, Cirebon, Indonesia.

## Key Capabilities

- **Low-Latency Streaming Pipeline:** `SileroVAD` &rarr; `ASR` &rarr; `UCIC Campus RAG (<10ms)` &rarr; `LLM Streaming` &rarr; `TTS Streaming` &rarr; `Opus Audio` to ESP32.
- **Indonesia-Optimized AI Providers:**
  - **LLM:** Ptero AI (`[Free]`), Groq (`[Free]`), OpenRouter (`[Free/Paid]`), NVIDIA NIM (`[Free]`), Google Gemini, OpenAI, Claude, Ollama (`[Offline]`), vLLM (`[Offline]`), LM Studio (`[Offline]`).
  - **TTS & Voice Clone:** Edge TTS (`id-ID-GadisNeural`, `id-ID-ArdiNeural`, `en-US-*` `[Free]`), Supertonic TTS (`[Free/Offline]`), ElevenLabs (`[Paid]`), OpenAI TTS (`[Paid]`), Fish Speech, GPT-SoVITS V2.
  - **ASR:** Groq Whisper Turbo (`[Free]`), Sherpa-ONNX (`[Offline]`), Vosk (`[Offline]`), Deepgram Nova-2 (`[Paid]`), OpenAI Whisper (`[Paid]`).
- **Built-in UCIC Campus RAG:** Loads `config/assets/ucic_dataset.json` automatically and supports uploading `.pdf`, `.json`, `.txt`, `.md`, and `.docx` files into `data/knowledge/`.
- **Bilingual Console:** Redesigned `manager-web` interface supporting **Bahasa Indonesia** (default) and **English**.

See the full Indonesian guide in [README.md](../../README.md).
