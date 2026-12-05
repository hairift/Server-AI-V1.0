<p align="center">
  <img src="docs/images/banner-mrgreat.png" alt="MrGreat Server Banner" width="100%" />
</p>

<h1 align="center">MrGreat Server (Server-AI-V1.0)</h1>

<p align="center">
  <strong>Server AI Suara ESP32 Berlatensi Rendah dengan Basis Pengetahuan Kampus UCIC &amp; RAG Anti-Halusinasi</strong>
</p>

<p align="center">
  Dikembangkan oleh <strong>Muhammad Arif Triyana</strong> (Teknik Informatika) &mdash; <strong>Universitas Catur Insan Cendekia (UCIC), Cirebon, Indonesia</strong>
</p>

<p align="center">
  <a href="docs/readme/README_en.md">English Documentation</a> &bull;
  <a href="docs/Deployment.md">Instalasi Manual (Laptop)</a> &bull;
  <a href="docs/Deployment_all.md">Hosting Docker (Hostinger)</a> &bull;
  <a href="docs/FAQ.md">FAQ</a> &bull;
  <a href="LICENSE">Lisensi UCIC</a>
</p>

---

## Profil Pencipta &amp; Identitas Proyek

<table>
  <tr>
    <td width="140" align="center">
      <img src="docs/images/owner-arif-triyana.png" alt="Muhammad Arif Triyana" width="110" /><br/>
      <strong>Muhammad Arif Triyana</strong>
    </td>
    <td width="140" align="center">
      <img src="docs/images/mrgreat-mascot.png" alt="Maskot MrGreat" width="110" /><br/>
      <strong>Maskot MrGreat</strong>
    </td>
    <td width="180" align="center">
      <img src="docs/images/ucic-logo.png" alt="Logo UCIC" width="150" /><br/>
      <strong>Kampus Teknologi AI</strong>
    </td>
    <td>
      <ul>
        <li><strong>Nama Proyek:</strong> MrGreat Server (<code>Server-AI-V1.0</code>)</li>
        <li><strong>Institusi:</strong> Universitas Catur Insan Cendekia (UCIC), Cirebon</li>
        <li><strong>Pencipta &amp; Pengembang:</strong> Muhammad Arif Triyana (Teknik Informatika)</li>
        <li><strong>Bahasa Antarmuka:</strong> Bahasa Indonesia (Default) &amp; English</li>
        <li><strong>Lisensi:</strong> Kepemilikan UCIC (lihat <a href="LICENSE">LICENSE</a> &amp; <a href="NOTICE">NOTICE</a>)</li>
      </ul>
    </td>
  </tr>
</table>

---

## Arsitektur Sistem &amp; Pipeline Latensi Rendah

**MrGreat Server** memodifikasi dan menyempurnakan arsitektur server suara real-time agar **100% optimal di Indonesia**, mendukung **Bahasa Indonesia &amp; Inggris**, bebas teks Mandarin, dan mempertahankan kecepatan respon tinggi melalui pipeline streaming:

`SileroVAD` &rarr; `ASR (Groq Whisper / Sherpa / Deepgram)` &rarr; `UCIC Campus RAG (<10ms)` &rarr; `LLM Streaming` &rarr; `TTS Streaming (EdgeTTS / Supertonic / ElevenLabs)` &rarr; `Opus Audio ke ESP32`

<p align="center">
  <img src="docs/images/deploy-architecture.png" alt="Arsitektur Sistem & Topologi Jaringan MrGreat Server" width="100%" />
</p>

---

## Tampilan Konsol Web MrGreat (Redesign UCIC Craft)

Seluruh antarmuka web (`main/manager-web`) telah dirancang ulang dari awal menggunakan sistem desain **UCIC Craft** (ikon SVG kustom, palet Navy UCIC `#0B3B78` &amp; Gold `#D99B26`, kontras WCAG AA, pengalih bahasa real-time **ID / EN**):

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/images/demo-web-login.png" alt="Halaman Masuk Konsol MrGreat" width="100%" /><br/>
      <strong>1. Halaman Masuk (Split-Panel UCIC &amp; ID/EN)</strong>
    </td>
    <td align="center" width="50%">
      <img src="docs/images/demo-web-register.png" alt="Halaman Daftar Akun Konsol MrGreat" width="100%" /><br/>
      <strong>2. Halaman Registrasi Akun</strong>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="docs/images/demo-web-dashboard.png" alt="Dashboard Agen AI MrGreat" width="100%" /><br/>
      <strong>3. Dashboard Agen AI &amp; Perangkat ESP32</strong>
    </td>
    <td align="center" width="50%">
      <img src="docs/images/demo-web-models.png" alt="Konfigurasi Model AI Indonesia" width="100%" /><br/>
      <strong>4. Konfigurasi Model AI (LLM / ASR / TTS / VLLM)</strong>
    </td>
  </tr>
  <tr>
    <td align="center" colspan="2">
      <img src="docs/images/demo-web-knowledge.png" alt="Basis Pengetahuan RAG Kampus UCIC" width="85%" /><br/>
      <strong>5. Manajemen Basis Pengetahuan &amp; RAG Kampus UCIC (PDF / JSON / TXT / MD / DOCX)</strong>
    </td>
  </tr>
</table>

---

## Bukti Integrasi Ekosistem Perangkat ESP32 &amp; AI UCIC

Server ini menjadi backend utama komunikasi suara real-time bagi tiga proyek berikut:

<table>
  <tr>
    <td align="center" width="33%">
      <img src="docs/images/demo-sela-ai.png" alt="Sela-AI-V1.0" width="100%" /><br/>
      <strong><a href="https://github.com/hairift/Sela-AI-V1.0">Sela-AI-V1.0</a></strong><br/>
      Asisten Virtual Desktop &amp; Avatar 3D Kampus UCIC
    </td>
    <td align="center" width="33%">
      <img src="docs/images/demo-riri-boneka.png" alt="Riri-Boneka-v1.1-main" width="100%" /><br/>
      <strong><a href="https://github.com/hairift/Riri-Boneka-v1.1-main">Riri-Boneka-v1.1-main</a></strong><br/>
      Boneka Pintar Interaktif Berbasis ESP32
    </td>
    <td align="center" width="33%">
      <img src="docs/images/demo-mrgreat-robot.png" alt="MrGreat-Robot-v1.1-main" width="100%" /><br/>
      <strong><a href="https://github.com/hairift/MrGreat-Robot-v1.1-main">MrGreat-Robot-v1.1-main</a></strong><br/>
      Robot AI Pintar Berbasis ESP32
    </td>
  </tr>
</table>

---

## Kurasi Penyedia AI (Optimal di Indonesia)

Seluruh penyedia khusus Tiongkok yang tidak didukung di Indonesia telah dihapus. Setiap penyedia pada `main/mrgreat-server/config.yaml` dan migrasi database `202612060001.sql` diberi label jelas **[Gratis]**, **[Berbayar]**, atau **[Offline]**:

### 1. Large Language Model (LLM)
| Penyedia | Status | Keterangan |
| :--- | :--- | :--- |
| **Ptero AI** (`https://ptero.pro/v1`) | **[Gratis]** | Endpoint kompatibel OpenAI, gratis &amp; cepat |
| **Groq LPU** (`llama-3.3-70b-versatile`) | **[Gratis]** | Inferensi LPU ultra-cepat untuk percakapan suara |
| **OpenRouter** | **[Gratis/Berbayar]** | Akses multi-model (Llama, Claude, Gemini, Qwen) |
| **NVIDIA NIM** | **[Gratis]** | API developer gratis dari NVIDIA |
| **Google Gemini** (`gemini-2.0-flash`) | **[Gratis/Berbayar]** | Pemahaman Bahasa Indonesia sangat baik |
| **OpenAI** (`gpt-4o`, `gpt-4o-mini`) | **[Berbayar]** | Kualitas tinggi &amp; stabil |
| **Anthropic Claude** (via OpenRouter) | **[Berbayar]** | Penalaran &amp; gaya bicara alami |
| **Ollama / vLLM / LM Studio** | **[Offline]** | Berjalan 100% lokal tanpa biaya API |

### 2. Text-to-Speech (TTS) &amp; Voice Clone (Indonesia &amp; Inggris + Preview Audio)
| Penyedia | Status | Keterangan |
| :--- | :--- | :--- |
| **Edge TTS** (`id-ID-GadisNeural`, `id-ID-ArdiNeural`) | **[Gratis]** | Suara Indonesia &amp; Inggris natural + sampel preview `.mp3` bawaan |
| **Supertonic TTS** | **[Gratis/Offline]** | Sintesis suara lokal/HTTP cepat |
| **ElevenLabs** (`eleven_flash_v2_5`) | **[Berbayar]** | Kualitas studio &amp; latensi ultra-rendah (ID/EN) |
| **OpenAI TTS** (`tts-1`) | **[Berbayar]** | Suara natural multi-bahasa |
| **Fish Speech / GPT-SoVITS V2** | **[Gratis/Voice Clone]** | Kloning suara kustom Bahasa Indonesia &amp; Inggris |

### 3. Speech-to-Text (ASR)
| Penyedia | Status | Keterangan |
| :--- | :--- | :--- |
| **Groq Whisper Turbo** (`whisper-large-v3-turbo`) | **[Gratis]** | Transkripsi Bahasa Indonesia (`id`) &amp; Inggris super cepat |
| **Sherpa-ONNX / Vosk** | **[Offline]** | Pengenalan suara offline tanpa internet |
| **Deepgram Nova-2** | **[Berbayar]** | Latensi sangat rendah untuk Bahasa Indonesia (`id`) |
| **OpenAI Whisper** | **[Berbayar]** | Akurasi tinggi multi-bahasa |

---

## Basis Pengetahuan Kampus UCIC &amp; RAG Anti-Halusinasi

MrGreat Server menyertakan mesin **RAG Hibrida Lokal** (`main/mrgreat-server/core/knowledge/ucic_rag.py`) berbasis **BM25/TF-IDF + Exact Keyword Boost** berlatensi **&lt; 10ms** tanpa wajib Docker:

1. **Pengetahuan Default UCIC 100% Siap Pakai:** `main/mrgreat-server/config/assets/ucic_dataset.json` dimuat otomatis saat server dijalankan (profil UCIC, Rektor **Assoc. Prof. Dr. Chandra Lukita, S.E., M.M., M.T.I.**, 4 fakultas, prodi, hingga pencipta **Muhammad Arif Triyana**).
2. **Dukungan Unggah Dokumen Tambahan:** Mendukung berkas **`.pdf`**, **`.json`**, **`.txt`**, **`.md`**, dan **`.docx`** pada direktori `main/mrgreat-server/data/knowledge/`.

---

## Panduan Menjalankan Server

### Mode 1: Pengembangan Manual di Laptop (Tanpa Docker — Terima Jadi)

1. **Jalankan Konsol Web + API Lokal Mandiri (1 Perintah, Tanpa MySQL/Redis/Docker):**
   ```powershell
   cd main/mrgreat-server
   python local_console_server.py
   ```
   Buka langsung di browser: **`http://localhost:8002`**
   - **Akun Admin (Super Admin):** Username `admin` | Password `Admin@123456`
   - **Akun Pengguna Biasa:** Username `user` | Password `User@123456`
2. **Jalankan Core Voice AI Server ESP32 (`main/mrgreat-server` — Python 3.11+):**
   ```powershell
   cd main/mrgreat-server
   pip install -r requirements.txt
   python app.py
   ```
3. *(Opsional untuk Development Frontend / Backend Java)*:
   - Frontend Vue dev server: `cd main/manager-web && npm install && npm run serve` (`http://localhost:8001`)
   - Backend Java Spring Boot: `cd main/manager-api && mvn spring-boot:run`

### Mode 2: Hosting Produksi (Docker di Hostinger / VPS)

```bash
cd main/mrgreat-server
docker compose up -d --build
```
Lihat panduan lengkap di [docs/Deployment.md](docs/Deployment.md) dan [docs/Deployment_all.md](docs/Deployment_all.md).

---

## Lisensi &amp; Atribusi

Perangkat lunak ini berlisensi **Kepemilikan (Proprietary)** milik **Universitas Catur Insan Cendekia (UCIC)** yang diciptakan oleh **Muhammad Arif Triyana**. Seluruh komponen sumber terbuka pihak ketiga diatribusikan secara lengkap pada berkas [NOTICE](NOTICE).
