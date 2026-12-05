> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Basis Pengetahuan Kampus UCIC & Integrasi RAGFlow

### 1. RAG Lokal Bawaan (Aktif Default — Tanpa Docker)
MrGreat Server secara otomatis memuat `config/assets/ucic_dataset.json` dan seluruh dokumen tambahan (`.pdf`, `.json`, `.txt`, `.md`, `.docx`) di `main/mrgreat-server/data/knowledge/` dengan latensi `< 10ms`.

### 2. Integrasi RAGFlow Eksternal (Opsional)
Jika Anda menggunakan cluster RAGFlow terpisah, isi parameter `plugins.search_from_ragflow` di `config.yaml` (`base_url`, `api_key`, dan `dataset_ids`).
