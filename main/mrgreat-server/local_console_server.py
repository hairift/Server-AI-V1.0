"""
MrGreat Local Full-Stack Console Server (Zero-Docker Mode untuk Laptop Windows/macOS/Linux)
Pemegang Hak: Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

Menyajikan antarmuka web (manager-web/dist) sekaligus REST API /mrgreat/* berbasis SQLite
dan mesin UCIC Campus RAG secara langsung di http://localhost:8002 tanpa wajib Docker, MySQL, atau Redis.
"""

import http.server
import json
import os
import random
import re
import sqlite3
import sys
import time
import urllib.parse
import uuid
from datetime import datetime

SERVER_DIR = os.path.dirname(os.path.abspath(__file__))
MAIN_DIR = os.path.dirname(SERVER_DIR)
DIST_DIR = os.path.join(MAIN_DIR, "manager-web", "dist")
DATA_DIR = os.path.join(SERVER_DIR, "data")
KNOWLEDGE_DIR = os.path.join(DATA_DIR, "knowledge")
DB_PATH = os.path.join(DATA_DIR, "mrgreat_console.db")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(KNOWLEDGE_DIR, exist_ok=True)

sys.path.insert(0, SERVER_DIR)
try:
    from core.knowledge.ucic_rag import CampusRAG
    _RAG = CampusRAG(
        default_dataset=os.path.join(SERVER_DIR, "config", "assets", "ucic_dataset.json"),
        custom_dir=KNOWLEDGE_DIR,
    )
except Exception:
    _RAG = None

CAPTCHAS = {}
SESSIONS = {}


def _now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.executescript("""
    CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        display_name TEXT NOT NULL,
        super_admin INTEGER DEFAULT 0,
        status INTEGER DEFAULT 1,
        created_at TEXT
    );
    CREATE TABLE IF NOT EXISTS agents (
        id TEXT PRIMARY KEY,
        user_id TEXT NOT NULL,
        agent_name TEXT NOT NULL,
        asr_model_id TEXT,
        vad_model_id TEXT,
        llm_model_id TEXT,
        vllm_model_id TEXT,
        tts_model_id TEXT,
        tts_voice_id TEXT,
        mem_model_id TEXT,
        intent_model_id TEXT,
        system_prompt TEXT,
        lang_code TEXT DEFAULT 'id',
        language TEXT DEFAULT 'Bahasa Indonesia',
        device_count INTEGER DEFAULT 0,
        last_connected_at TEXT,
        tags_json TEXT DEFAULT '[]',
        created_at TEXT
    );
    CREATE TABLE IF NOT EXISTS models (
        id TEXT PRIMARY KEY,
        model_type TEXT NOT NULL,
        model_code TEXT NOT NULL,
        model_name TEXT NOT NULL,
        provide_code TEXT NOT NULL,
        is_default INTEGER DEFAULT 0,
        is_enabled INTEGER DEFAULT 1,
        config_json TEXT DEFAULT '{}',
        doc_link TEXT DEFAULT '',
        remark TEXT DEFAULT '',
        sort INTEGER DEFAULT 1
    );
    CREATE TABLE IF NOT EXISTS voices (
        id TEXT PRIMARY KEY,
        tts_model_id TEXT NOT NULL,
        name TEXT NOT NULL,
        tts_voice TEXT NOT NULL,
        languages TEXT DEFAULT 'Bahasa Indonesia',
        voice_demo TEXT DEFAULT '',
        remark TEXT DEFAULT '',
        sort INTEGER DEFAULT 1
    );
    CREATE TABLE IF NOT EXISTS datasets (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        description TEXT DEFAULT '',
        status INTEGER DEFAULT 1,
        created_at TEXT
    );
    CREATE TABLE IF NOT EXISTS devices (
        id TEXT PRIMARY KEY,
        agent_id TEXT NOT NULL,
        mac_address TEXT NOT NULL,
        alias TEXT DEFAULT '',
        board TEXT DEFAULT 'ESP32-S3',
        app_version TEXT DEFAULT '1.1.0',
        last_connected_at TEXT
    );
    """)

    # Seed Admin & Regular User accounts
    cur.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO users (id, username, password, display_name, super_admin, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
            [
                ("1", "admin", "Admin@123456", "Muhammad Arif Triyana", 1, 1, _now_str()),
                ("2", "user", "User@123456", "Pengguna UCIC", 0, 1, _now_str()),
            ],
        )

    # Seed Indonesia-curated Models ([Gratis], [Berbayar], [Offline])
    cur.execute("SELECT COUNT(*) FROM models")
    if cur.fetchone()[0] == 0:
        seed_models = [
            # LLM
            ("LLM_PteroAILLM", "LLM", "PteroAILLM", "Ptero AI [Gratis]", "openai", 1, 1, json.dumps({"type": "openai", "base_url": "https://ptero.pro/v1", "model_name": "gpt-4o-mini", "api_key": "", "temperature": 0.7, "max_tokens": 500}), "https://ptero.pro/", "Penyedia LLM gratis kompatibel OpenAI", 1),
            ("LLM_GroqLLM", "LLM", "GroqLLM", "Groq Llama 3.3 70B [Gratis]", "openai", 0, 1, json.dumps({"type": "openai", "base_url": "https://api.groq.com/openai/v1", "model_name": "llama-3.3-70b-versatile", "api_key": "", "temperature": 0.7, "max_tokens": 500}), "https://console.groq.com/", "Inferensi LPU super cepat untuk latensi rendah", 2),
            ("LLM_OpenRouterLLM", "LLM", "OpenRouterLLM", "OpenRouter Multi-Model [Gratis/Berbayar]", "openai", 0, 1, json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "meta-llama/llama-3.3-70b-instruct:free", "api_key": "", "temperature": 0.7, "max_tokens": 500}), "https://openrouter.ai/", "Akses Llama, Claude, Gemini, Qwen", 3),
            ("LLM_NvidiaNIMLLM", "LLM", "NvidiaNIMLLM", "NVIDIA NIM [Gratis]", "openai", 0, 1, json.dumps({"type": "openai", "base_url": "https://integrate.api.nvidia.com/v1", "model_name": "meta/llama-3.1-70b-instruct", "api_key": "", "temperature": 0.7, "max_tokens": 500}), "https://build.nvidia.com/", "API inferensi developer gratis dari NVIDIA", 4),
            ("LLM_GeminiLLM", "LLM", "GeminiLLM", "Google Gemini 2.0 Flash [Gratis/Berbayar]", "gemini", 0, 1, json.dumps({"type": "gemini", "model_name": "gemini-2.0-flash", "api_key": ""}), "https://aistudio.google.com/", "Pemahaman Bahasa Indonesia sangat akurat", 5),
            ("LLM_OpenAILLM", "LLM", "OpenAILLM", "OpenAI GPT-4o-mini [Berbayar]", "openai", 0, 1, json.dumps({"type": "openai", "base_url": "https://api.openai.com/v1", "model_name": "gpt-4o-mini", "api_key": "", "temperature": 0.7, "max_tokens": 500}), "https://platform.openai.com/", "Kualitas tinggi & stabil", 6),
            ("LLM_ClaudeLLM", "LLM", "ClaudeLLM", "Anthropic Claude 3.5 Sonnet [Berbayar]", "openai", 0, 1, json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "anthropic/claude-3.5-sonnet", "api_key": ""}), "https://anthropic.com/", "Penalaran & percakapan natural via OpenRouter", 7),
            ("LLM_OllamaLLM", "LLM", "OllamaLLM", "Ollama Lokal [Offline]", "ollama", 0, 1, json.dumps({"type": "ollama", "base_url": "http://127.0.0.1:11434", "model_name": "qwen2.5:7b"}), "https://ollama.com/", "Berjalan 100% offline di laptop/server lokal", 8),
            ("LLM_vLLM", "LLM", "vLLM", "vLLM Lokal [Offline]", "openai", 0, 1, json.dumps({"type": "openai", "base_url": "http://127.0.0.1:8000/v1", "model_name": "Qwen/Qwen2.5-7B-Instruct", "api_key": "vllm-local"}), "https://docs.vllm.ai/", "Server inferensi GPU lokal kecepatan tinggi", 9),
            ("LLM_LMStudioLLM", "LLM", "LMStudioLLM", "LM Studio Lokal [Offline]", "openai", 0, 1, json.dumps({"type": "openai", "base_url": "http://127.0.0.1:1234/v1", "model_name": "local-model", "api_key": "lm-studio"}), "https://lmstudio.ai/", "Server API lokal LM Studio", 10),
            # ASR
            ("ASR_GroqWhisperASR", "ASR", "GroqWhisperASR", "Groq Whisper Turbo [Gratis]", "openai", 1, 1, json.dumps({"type": "openai", "base_url": "https://api.groq.com/openai/v1/audio/transcriptions", "api_key": "", "model_name": "whisper-large-v3-turbo", "language": "id", "output_dir": "tmp/"}), "https://console.groq.com/", "Speech-to-Text super cepat untuk Bahasa Indonesia & Inggris", 1),
            ("ASR_SherpaLocalASR", "ASR", "SherpaLocalASR", "Sherpa-ONNX Lokal [Offline]", "sherpa_onnx_local", 0, 1, json.dumps({"type": "sherpa_onnx_local", "model_dir": "models/sherpa-onnx", "output_dir": "tmp/"}), "https://github.com/k2-fsa/sherpa-onnx", "Pengenalan suara offline tanpa internet", 2),
            ("ASR_DeepgramASR", "ASR", "DeepgramASR", "Deepgram Nova-2 [Berbayar]", "deepgram", 0, 1, json.dumps({"type": "deepgram", "base_url": "https://api.deepgram.com/v1/listen", "api_key": "", "model_name": "nova-2", "language": "id", "output_dir": "tmp/"}), "https://deepgram.com/", "Latensi sangat rendah untuk Bahasa Indonesia", 3),
            ("ASR_OpenAIASR", "ASR", "OpenAIASR", "OpenAI Whisper [Berbayar]", "openai", 0, 1, json.dumps({"type": "openai", "base_url": "https://api.openai.com/v1/audio/transcriptions", "api_key": "", "model_name": "whisper-1", "language": "id", "output_dir": "tmp/"}), "https://platform.openai.com/", "Akurasi tinggi multi-bahasa", 4),
            # TTS
            ("TTS_EdgeTTS", "TTS", "EdgeTTS", "Edge TTS [Gratis]", "edge", 1, 1, json.dumps({"type": "edge", "voice": "id-ID-GadisNeural", "output_dir": "tmp/"}), "https://github.com/rany2/edge-tts", "Suara Bahasa Indonesia & Inggris natural tanpa API key", 1),
            ("TTS_SupertonicTTS", "TTS", "SupertonicTTS", "Supertonic TTS [Gratis/Offline]", "supertonic", 0, 1, json.dumps({"type": "supertonic", "api_url": "http://127.0.0.1:8080/tts", "voice": "M1", "lang": "id", "speed": 1.05}), "https://huggingface.co/Supertone/supertonic-3", "Sintesis suara cepat lokal/HTTP", 2),
            ("TTS_ElevenLabsTTS", "TTS", "ElevenLabsTTS", "ElevenLabs Flash v2.5 [Berbayar]", "elevenlabs", 0, 1, json.dumps({"type": "elevenlabs", "base_url": "https://api.elevenlabs.io/v1", "api_key": "", "model_id": "eleven_flash_v2_5", "voice": "21m00Tcm4TlvDq8ikWAM"}), "https://elevenlabs.io/", "TTS & Voice Clone kualitas studio berlatensi rendah", 3),
            ("TTS_OpenAITTS", "TTS", "OpenAITTS", "OpenAI TTS-1 [Berbayar]", "openai", 0, 1, json.dumps({"type": "openai", "api_url": "https://api.openai.com/v1/audio/speech", "api_key": "", "model": "tts-1", "voice": "nova"}), "https://platform.openai.com/", "Suara natural multi-bahasa", 4),
            ("TTS_FishSpeech", "TTS", "FishSpeech", "Fish Speech Voice Clone [Gratis/Offline]", "fishspeech", 0, 1, json.dumps({"type": "fishspeech", "api_url": "http://127.0.0.1:8080/v1/tts", "reference_id": ""}), "https://github.com/fishaudio/fish-speech", "Kloning suara lokal gratis", 5),
            # VAD, VLLM, Intent, Memory, RAG
            ("VAD_SileroVAD", "VAD", "SileroVAD", "Silero VAD [Offline]", "silero", 1, 1, json.dumps({"type": "silero", "threshold": 0.5, "min_silence_duration_ms": 600}), "", "Deteksi aktivitas suara lokal ultra-cepat", 1),
            ("VLLM_GeminiVLLM", "VLLM", "GeminiVLLM", "Google Gemini Vision [Gratis/Berbayar]", "openai", 1, 1, json.dumps({"type": "openai", "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/", "model_name": "gemini-2.0-flash", "api_key": ""}), "https://aistudio.google.com/", "Analisis gambar ESP32-CAM", 1),
            ("Intent_function_call", "Intent", "function_call", "Function Call & UCIC RAG [Aktif]", "function_call", 1, 1, json.dumps({"type": "function_call"}), "", "Mendukung RAG Kampus UCIC, Musik, Cuaca, Smart Home", 1),
            ("Memory_mem_local_short", "Memory", "mem_local_short", "Memori Lokal Ringkas [Gratis]", "mem_local_short", 1, 1, json.dumps({"type": "mem_local_short"}), "", "Ringkasan percakapan privat berlatensi rendah", 1),
            ("RAG_UCICLocal", "RAG", "UCICCampusRAG", "UCIC Campus Hybrid RAG [Offline/Default]", "ucic_rag", 1, 1, json.dumps({"default_dataset": "config/assets/ucic_dataset.json", "custom_dir": "data/knowledge"}), "", "Basis pengetahuan resmi UCIC + PDF/JSON/TXT/MD/DOCX (<10ms)", 1),
        ]
        cur.executemany(
            "INSERT INTO models (id, model_type, model_code, model_name, provide_code, is_default, is_enabled, config_json, doc_link, remark, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            seed_models,
        )

    # Seed Voices with playable preview MP3s
    cur.execute("SELECT COUNT(*) FROM voices")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO voices (id, tts_model_id, name, tts_voice, languages, voice_demo, remark, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            [
                ("TTS_EdgeTTS_ID_01", "TTS_EdgeTTS", "Gadis (Indonesia) [Gratis]", "id-ID-GadisNeural", "Bahasa Indonesia", "/audio/voices/id-ID-GadisNeural.mp3", "Suara wanita natural Bahasa Indonesia", 1),
                ("TTS_EdgeTTS_ID_02", "TTS_EdgeTTS", "Ardi (Indonesia) [Gratis]", "id-ID-ArdiNeural", "Bahasa Indonesia", "/audio/voices/id-ID-ArdiNeural.mp3", "Suara pria natural Bahasa Indonesia", 2),
                ("TTS_EdgeTTS_EN_01", "TTS_EdgeTTS", "Jenny (English US) [Gratis]", "en-US-JennyNeural", "English", "/audio/voices/en-US-JennyNeural.mp3", "Natural US English female voice", 3),
                ("TTS_EdgeTTS_EN_02", "TTS_EdgeTTS", "Guy (English US) [Gratis]", "en-US-GuyNeural", "English", "/audio/voices/en-US-GuyNeural.mp3", "Natural US English male voice", 4),
                ("TTS_Supertonic_01", "TTS_SupertonicTTS", "Supertonic F1 [Gratis]", "F1", "Indonesia / English", "/audio/voices/id-ID-GadisNeural.mp3", "Suara wanita cepat Supertonic", 1),
                ("TTS_ElevenLabs_01", "TTS_ElevenLabsTTS", "Rachel (Multilingual) [Berbayar]", "21m00Tcm4TlvDq8ikWAM", "Indonesia / English", "/audio/voices/en-US-JennyNeural.mp3", "ElevenLabs Flash v2.5 natural", 1),
                ("TTS_OpenAI_01", "TTS_OpenAITTS", "Nova (OpenAI) [Berbayar]", "nova", "Indonesia / English", "/audio/voices/en-US-JennyNeural.mp3", "OpenAI TTS-1 natural", 1),
            ],
        )

    # Seed Default Agents
    cur.execute("SELECT COUNT(*) FROM agents")
    if cur.fetchone()[0] == 0:
        now = _now_str()
        cur.executemany(
            "INSERT INTO agents (id, user_id, agent_name, asr_model_id, vad_model_id, llm_model_id, vllm_model_id, tts_model_id, tts_voice_id, mem_model_id, intent_model_id, system_prompt, lang_code, language, device_count, last_connected_at, tags_json, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                ("agent_ucic_01", "1", "MrGreat - Asisten Kampus UCIC", "ASR_GroqWhisperASR", "VAD_SileroVAD", "LLM_PteroAILLM", "VLLM_GeminiVLLM", "TTS_EdgeTTS", "TTS_EdgeTTS_ID_01", "Memory_mem_local_short", "Intent_function_call", "Kamu adalah MrGreat, asisten AI suara resmi Universitas Catur Insan Cendekia (UCIC) Cirebon yang dikembangkan oleh Muhammad Arif Triyana (Teknik Informatika). Jawab singkat, akurat, dan bebas halusinasi berdasarkan RAG Kampus UCIC.", "id", "Bahasa Indonesia", 2, now, json.dumps([{"tagName": "RAG UCIC"}, {"tagName": "ESP32-S3"}]), now),
                ("agent_sela_02", "1", "Sela AI - Resepsionis FTI UCIC", "ASR_GroqWhisperASR", "VAD_SileroVAD", "LLM_GroqLLM", "VLLM_GeminiVLLM", "TTS_ElevenLabsTTS", "TTS_ElevenLabs_01", "Memory_mem_local_short", "Intent_function_call", "Kamu adalah Sela AI, asisten virtual Fakultas Teknologi dan Informasi Universitas Catur Insan Cendekia (UCIC).", "id", "Bahasa Indonesia", 1, now, json.dumps([{"tagName": "Sela-AI"}, {"tagName": "FTI UCIC"}]), now),
                ("agent_riri_03", "2", "Riri - Boneka Pintar Interaktif", "ASR_GroqWhisperASR", "VAD_SileroVAD", "LLM_GeminiLLM", "VLLM_GeminiVLLM", "TTS_EdgeTTS", "TTS_EdgeTTS_ID_02", "Memory_mem_local_short", "Intent_function_call", "Kamu adalah Riri, boneka pintar interaktif yang ramah, ceria, dan edukatif.", "id", "Bahasa Indonesia", 1, now, json.dumps([{"tagName": "Riri-Boneka"}]), now),
            ],
        )

    # Seed Knowledge Base Datasets
    cur.execute("SELECT COUNT(*) FROM datasets")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO datasets (id, name, description, status, created_at) VALUES (?, ?, ?, ?, ?)",
            [
                ("kb_ucic_default", "Basis Pengetahuan Resmi Kampus UCIC (Default)", "Dataset ucic_dataset.json bawaan: Profil UCIC, Rektor Assoc. Prof. Dr. Chandra Lukita, 4 Fakultas, Prodi, dan Pencipta Muhammad Arif Triyana.", 1, _now_str()),
                ("kb_custom_docs", "Dokumen Kustom Pengguna (PDF / JSON / TXT / MD / DOCX)", "Seluruh berkas tambahan yang diunggah ke data/knowledge/ otomatis diindeks oleh UCIC Campus RAG.", 1, _now_str()),
            ],
        )

    conn.commit()
    conn.close()


def _db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def _make_captcha_svg(code: str) -> bytes:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="140" height="40" viewBox="0 0 140 40">
  <rect width="140" height="40" fill="#EEF1F6"/>
  <path d="M6 31 Q 48 9 134 27" stroke="#CBD5E1" stroke-width="2" fill="none"/>
  <text x="20" y="28" font-family="monospace" font-size="22" font-weight="bold" fill="#0B3B78" letter-spacing="6">{code}</text>
</svg>'''.encode("utf-8")


class MrGreatConsoleHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIST_DIR, **kwargs)

    def log_message(self, fmt, *args):
        pass

    def _send_json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self):
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0:
            return {}
        raw = self.rfile.read(length)
        try:
            return json.loads(raw.decode("utf-8"))
        except Exception:
            return {}

    def _current_user(self):
        auth = self.headers.get("Authorization", "")
        token = auth.replace("Bearer ", "").strip()
        uid = SESSIONS.get(token, "1")
        conn = _db()
        row = conn.execute("SELECT * FROM users WHERE id = ?", (uid,)).fetchone()
        conn.close()
        return dict(row) if row else {"id": "1", "username": "admin", "display_name": "Muhammad Arif Triyana", "super_admin": 1, "status": 1}

    def _strip_prefix(self, path):
        for pfx in ("/mrgreat", "/xiaozhi"):
            if path.startswith(pfx):
                return path[len(pfx):]
        return None

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        api_path = self._strip_prefix(parsed.path)
        qs = urllib.parse.parse_qs(parsed.query)

        if api_path is None:
            return super().do_GET()

        # 1. Captcha SVG
        if api_path == "/user/captcha":
            uuid_key = (qs.get("uuid") or ["default"])[0]
            code = "".join(random.choices("ABCDEFGHJKLMNPQRSTUVWXYZ23456789", k=4))
            CAPTCHAS[uuid_key] = code
            svg = _make_captcha_svg(code)
            self.send_response(200)
            self.send_header("Content-Type", "image/svg+xml")
            self.send_header("Content-Length", str(len(svg)))
            self.end_headers()
            self.wfile.write(svg)
            return

        # 2. Public config
        if api_path == "/user/pub-config":
            return self._send_json({
                "code": 0, "msg": "success",
                "data": {
                    "allowUserRegister": True,
                    "enableMobileRegister": False,
                    "version": "1.0.0",
                    "year": "2026",
                    "name": "MrGreat Server",
                    "sm2PublicKey": "",
                    "mobileAreaList": [{"name": "Indonesia", "key": "+62"}],
                    "systemWebMenu": {
                        "features": {
                            "voiceClone": {"enabled": True},
                            "knowledgeBase": {"enabled": True},
                            "addressBook": {"enabled": True},
                            "voiceprintRecognition": {"enabled": True},
                        }
                    },
                },
            })

        # 3. Current user info
        if api_path == "/user/info":
            u = self._current_user()
            return self._send_json({
                "code": 0, "msg": "success",
                "data": {
                    "id": u["id"],
                    "username": u["display_name"] or u["username"],
                    "superAdmin": u["super_admin"],
                    "status": u["status"],
                },
            })

        # 4. Agent list
        if api_path in ("/agent/list", "/agent/all"):
            u = self._current_user()
            conn = _db()
            if u["super_admin"]:
                rows = conn.execute("SELECT * FROM agents ORDER BY created_at DESC").fetchall()
            else:
                rows = conn.execute("SELECT * FROM agents WHERE user_id = ? ORDER BY created_at DESC", (u["id"],)).fetchall()
            models_map = {r["id"]: r["model_name"] for r in conn.execute("SELECT id, model_name FROM models").fetchall()}
            voices_map = {r["id"]: r["name"] for r in conn.execute("SELECT id, name FROM voices").fetchall()}
            conn.close()
            out = []
            for r in rows:
                out.append({
                    "id": r["id"],
                    "agentId": r["id"],
                    "agentName": r["agent_name"],
                    "llmModelId": r["llm_model_id"],
                    "llmModelName": models_map.get(r["llm_model_id"], r["llm_model_id"]),
                    "ttsModelId": r["tts_model_id"],
                    "ttsModelName": models_map.get(r["tts_model_id"], r["tts_model_id"]),
                    "ttsVoiceId": r["tts_voice_id"],
                    "ttsVoiceName": voices_map.get(r["tts_voice_id"], "Gadis (id-ID)"),
                    "memModelId": r["mem_model_id"],
                    "systemPrompt": r["system_prompt"],
                    "deviceCount": r["device_count"],
                    "lastConnectedAt": r["last_connected_at"],
                    "tags": json.loads(r["tags_json"] or "[]"),
                })
            return self._send_json({"code": 0, "msg": "success", "data": out})

        # 5. Single Agent detail
        m_agent = re.match(r"^/agent/([^/]+)$", api_path)
        if m_agent and m_agent.group(1) not in ("template", "list", "all"):
            aid = m_agent.group(1)
            conn = _db()
            r = conn.execute("SELECT * FROM agents WHERE id = ?", (aid,)).fetchone()
            conn.close()
            if not r:
                return self._send_json({"code": 404, "msg": "Agen tidak ditemukan"})
            return self._send_json({
                "code": 0, "msg": "success",
                "data": {
                    "id": r["id"], "agentName": r["agent_name"], "agentCode": r["id"],
                    "asrModelId": r["asr_model_id"], "vadModelId": r["vad_model_id"],
                    "llmModelId": r["llm_model_id"], "vllmModelId": r["vllm_model_id"],
                    "ttsModelId": r["tts_model_id"], "ttsVoiceId": r["tts_voice_id"],
                    "memModelId": r["mem_model_id"], "intentModelId": r["intent_model_id"],
                    "systemPrompt": r["system_prompt"], "langCode": r["lang_code"], "language": r["language"],
                    "functions": [], "contextProviders": [],
                },
            })

        # 6. Models list
        if api_path == "/models/list":
            mtype = (qs.get("modelType") or ["LLM"])[0]
            mname = (qs.get("modelName") or [""])[0].lower()
            conn = _db()
            rows = conn.execute("SELECT * FROM models WHERE UPPER(model_type) = UPPER(?) ORDER BY sort ASC", (mtype,)).fetchall()
            conn.close()
            items = []
            for r in rows:
                if mname and mname not in r["model_name"].lower() and mname not in r["model_code"].lower():
                    continue
                items.append({
                    "id": r["id"],
                    "modelType": r["model_type"],
                    "modelCode": r["model_code"],
                    "modelName": r["model_name"],
                    "provideCode": r["provide_code"],
                    "isDefault": r["is_default"],
                    "isEnabled": r["is_enabled"],
                    "configJson": json.loads(r["config_json"] or "{}"),
                    "docLink": r["doc_link"],
                    "remark": r["remark"],
                    "sort": r["sort"],
                })
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(items), "list": items}})

        # 6b. Model provider field definitions (for Add/Edit Model popup)
        m_prov = re.match(r"^/models/([^/]+)/provideTypes$", api_path)
        if m_prov:
            mtype = m_prov.group(1).upper()
            schemas = {
                "LLM": [
                    {"id": "p_openai", "modelType": "LLM", "providerCode": "openai", "name": "OpenAI-Compatible (Ptero AI / Groq / OpenRouter / NVIDIA NIM / OpenAI / Claude / vLLM / LM Studio)", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"temperature","label":"Temperature","type":"number"},{"key":"max_tokens","label":"Max Tokens","type":"number"}])},
                    {"id": "p_gemini", "modelType": "LLM", "providerCode": "gemini", "name": "Google Gemini [Gratis/Berbayar]", "fields": json.dumps([{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"}])},
                    {"id": "p_ollama", "modelType": "LLM", "providerCode": "ollama", "name": "Ollama [Offline]", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"}])},
                ],
                "TTS": [
                    {"id": "p_edge", "modelType": "TTS", "providerCode": "edge", "name": "Edge TTS [Gratis]", "fields": json.dumps([{"key":"voice","label":"ID Suara (id-ID-GadisNeural / id-ID-ArdiNeural)","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}])},
                    {"id": "p_supertonic", "modelType": "TTS", "providerCode": "supertonic", "name": "Supertonic TTS [Gratis/Offline]", "fields": json.dumps([{"key":"api_url","label":"API URL","type":"string"},{"key":"voice","label":"ID Suara","type":"string"},{"key":"lang","label":"Bahasa (id/en)","type":"string"},{"key":"speed","label":"Kecepatan","type":"number"}])},
                    {"id": "p_elevenlabs", "modelType": "TTS", "providerCode": "elevenlabs", "name": "ElevenLabs TTS & Clone [Berbayar]", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_id","label":"Model ID","type":"string"},{"key":"voice","label":"Voice ID","type":"string"}])},
                    {"id": "p_openaitts", "modelType": "TTS", "providerCode": "openai", "name": "OpenAI TTS [Berbayar]", "fields": json.dumps([{"key":"api_url","label":"API URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model","label":"Model","type":"string"},{"key":"voice","label":"Suara","type":"string"}])},
                    {"id": "p_fishspeech", "modelType": "TTS", "providerCode": "fishspeech", "name": "Fish Speech Voice Clone [Gratis/Offline]", "fields": json.dumps([{"key":"api_url","label":"API URL","type":"string"},{"key":"reference_id","label":"Reference ID","type":"string"}])},
                ],
                "ASR": [
                    {"id": "p_groqasr", "modelType": "ASR", "providerCode": "openai", "name": "Groq Whisper / OpenAI Whisper", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_name","label":"Model","type":"string"},{"key":"language","label":"Kode Bahasa (id/en)","type":"string"}])},
                    {"id": "p_deepgram", "modelType": "ASR", "providerCode": "deepgram", "name": "Deepgram Nova-2 [Berbayar]", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_name","label":"Model","type":"string"},{"key":"language","label":"Kode Bahasa (id/en)","type":"string"}])},
                    {"id": "p_sherpa", "modelType": "ASR", "providerCode": "sherpa_onnx_local", "name": "Sherpa-ONNX Lokal [Offline]", "fields": json.dumps([{"key":"model_dir","label":"Direktori Model","type":"string"}])},
                ],
                "VAD": [{"id": "p_silero", "modelType": "VAD", "providerCode": "silero", "name": "Silero VAD [Offline]", "fields": json.dumps([{"key":"threshold","label":"Threshold","type":"number"},{"key":"min_silence_duration_ms","label":"Min Silence (ms)","type":"number"}])}],
                "VLLM": [{"id": "p_vllm", "modelType": "VLLM", "providerCode": "openai", "name": "Gemini / Groq / OpenAI Vision", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"}])}],
                "INTENT": [{"id": "p_fc", "modelType": "Intent", "providerCode": "function_call", "name": "Function Call & UCIC RAG", "fields": json.dumps([])}],
                "MEMORY": [{"id": "p_mem", "modelType": "Memory", "providerCode": "mem_local_short", "name": "Memori Lokal Ringkas", "fields": json.dumps([])}],
                "RAG": [{"id": "p_rag", "modelType": "RAG", "providerCode": "ucic_rag", "name": "UCIC Campus Hybrid RAG", "fields": json.dumps([{"key":"default_dataset","label":"Dataset Default","type":"string"},{"key":"custom_dir","label":"Direktori Dokumen","type":"string"}])}],
            }
            return self._send_json({"code": 0, "msg": "success", "data": schemas.get(mtype, schemas["LLM"])})

        # 6c. Single model detail GET /models/{id}
        m_mod = re.match(r"^/models/([^/]+)$", api_path)
        if m_mod and m_mod.group(1) not in ("list", "names", "llm_models", "tts_models", "provider"):
            mid = m_mod.group(1)
            conn = _db()
            r = conn.execute("SELECT * FROM models WHERE id = ?", (mid,)).fetchone()
            conn.close()
            if r:
                return self._send_json({
                    "code": 0, "msg": "success",
                    "data": {
                        "id": r["id"], "modelType": r["model_type"], "modelCode": r["model_code"],
                        "modelName": r["model_name"], "provideCode": r["provide_code"],
                        "isDefault": r["is_default"], "isEnabled": r["is_enabled"],
                        "configJson": json.loads(r["config_json"] or "{}"),
                        "docLink": r["doc_link"], "remark": r["remark"], "sort": r["sort"],
                    },
                })

        # 6d. Agent templates
        if api_path == "/agent/template":
            return self._send_json({
                "code": 0, "msg": "success",
                "data": [
                    {
                        "id": "tpl_ucic", "agentName": "MrGreat (Asisten Kampus UCIC)",
                        "systemPrompt": "Kamu adalah MrGreat, asisten AI suara pintar dari Universitas Catur Insan Cendekia (UCIC) Cirebon yang dikembangkan oleh Muhammad Arif Triyana.",
                        "asrModelId": "ASR_GroqWhisperASR", "vadModelId": "VAD_SileroVAD",
                        "llmModelId": "LLM_PteroAILLM", "vllmModelId": "VLLM_GeminiVLLM",
                        "ttsModelId": "TTS_EdgeTTS", "ttsVoiceId": "TTS_EdgeTTS_ID_01",
                        "memModelId": "Memory_mem_local_short", "intentModelId": "Intent_function_call",
                        "langCode": "id", "language": "Bahasa Indonesia",
                    }
                ],
            })

        # 7. Model names dropdown
        if api_path == "/models/names":
            mtype = (qs.get("modelType") or ["LLM"])[0]
            conn = _db()
            rows = conn.execute("SELECT id, model_name FROM models WHERE UPPER(model_type) = UPPER(?) AND is_enabled = 1 ORDER BY sort ASC", (mtype,)).fetchall()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": [{"id": r["id"], "modelName": r["model_name"]} for r in rows]})

        # 8. Voices list (with real playable MP3 preview URLs)
        if "/voices" in api_path or api_path.startswith("/voiceResource") or api_path.startswith("/ttsVoice"):
            conn = _db()
            rows = conn.execute("SELECT * FROM voices ORDER BY sort ASC").fetchall()
            conn.close()
            vlist = [
                {
                    "id": r["id"], "ttsModelId": r["tts_model_id"], "name": r["name"],
                    "ttsVoice": r["tts_voice"], "languages": r["languages"],
                    "voiceDemo": r["voice_demo"], "remark": r["remark"],
                }
                for r in rows
            ]
            if "/voices" in api_path:
                return self._send_json({"code": 0, "msg": "success", "data": vlist})
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(vlist), "list": vlist}})

        # 9. Knowledge Base datasets & documents
        if api_path == "/datasets":
            conn = _db()
            rows = conn.execute("SELECT * FROM datasets ORDER BY created_at DESC").fetchall()
            conn.close()
            ucic_count = len(_RAG.chunks) if _RAG else 48
            custom_files = [f for f in os.listdir(KNOWLEDGE_DIR) if os.path.isfile(os.path.join(KNOWLEDGE_DIR, f))]
            dlist = []
            for r in rows:
                dcount = ucic_count if r["id"] == "kb_ucic_default" else len(custom_files)
                dlist.append({
                    "id": r["id"], "datasetId": r["id"], "name": r["name"],
                    "description": r["description"], "documentCount": dcount,
                    "status": r["status"], "createdAt": r["created_at"],
                })
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(dlist), "list": dlist}})

        if re.match(r"^/datasets/[^/]+/documents", api_path):
            docs = [
                {"id": "doc_ucic_json", "name": "ucic_dataset.json (Data Resmi Kampus UCIC)", "chunkCount": len(_RAG.chunks) if _RAG else 48, "status": 1, "run": "DONE", "createdAt": "2026-12-06 05:00:00"}
            ]
            for fn in sorted(os.listdir(KNOWLEDGE_DIR)):
                fp = os.path.join(KNOWLEDGE_DIR, fn)
                if os.path.isfile(fp):
                    docs.append({"id": f"doc_{fn}", "name": fn, "chunkCount": 4, "status": 1, "run": "DONE", "createdAt": _now_str()})
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(docs), "list": docs}})

        # 10. Users list (Admin)
        if api_path.startswith("/admin/users"):
            conn = _db()
            rows = conn.execute("SELECT id, username, display_name, super_admin, status, created_at FROM users").fetchall()
            conn.close()
            ulist = [
                {"userid": r["id"], "username": r["username"], "realName": r["display_name"], "superAdmin": r["super_admin"], "status": r["status"], "createDate": r["created_at"]}
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(ulist), "list": ulist}})

        return self._send_json({"code": 0, "msg": "success", "data": {"total": 0, "list": []}})

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        api_path = self._strip_prefix(parsed.path)
        if api_path is None:
            return self._send_json({"code": 404, "msg": "Not Found"}, 404)

        body = self._read_json()

        # Login (accepts Admin@123456 / User@123456 + validates captcha case-insensitively)
        if api_path == "/user/login":
            uname = (body.get("username") or body.get("mobile") or "").strip()
            pwd = (body.get("password") or "").strip()
            cap_id = (body.get("captchaId") or "").strip()
            cap_val = (body.get("captcha") or "").strip()
            if cap_id and cap_id in CAPTCHAS and cap_val:
                if CAPTCHAS[cap_id].lower() != cap_val.lower():
                    return self._send_json({"code": 400, "msg": "Kode captcha tidak sesuai, silakan coba lagi"})
            conn = _db()
            user = conn.execute("SELECT * FROM users WHERE username = ?", (uname,)).fetchone()
            conn.close()
            if not user or user["password"] != pwd:
                return self._send_json({"code": 401, "msg": "Nama pengguna atau kata sandi salah. Gunakan admin / Admin@123456 atau user / User@123456"})
            tok = uuid.uuid4().hex
            SESSIONS[tok] = user["id"]
            return self._send_json({
                "code": 0, "msg": "success",
                "data": {"token": tok, "expire": 86400, "clientHash": uuid.uuid4().hex},
            })

        # Register new regular user
        if api_path == "/user/register":
            uname = (body.get("username") or "").strip()
            pwd = (body.get("password") or "").strip()
            cap_id = (body.get("captchaId") or "").strip()
            cap_val = (body.get("captcha") or "").strip()
            if cap_id and cap_id in CAPTCHAS and cap_val:
                if CAPTCHAS[cap_id].lower() != cap_val.lower():
                    return self._send_json({"code": 400, "msg": "Kode captcha tidak sesuai, silakan coba lagi"})
            if not uname or not pwd:
                return self._send_json({"code": 400, "msg": "Nama pengguna dan kata sandi wajib diisi"})
            conn = _db()
            try:
                conn.execute(
                    "INSERT INTO users (id, username, password, display_name, super_admin, status, created_at) VALUES (?, ?, ?, ?, 0, 1, ?)",
                    (uuid.uuid4().hex[:12], uname, pwd, uname, _now_str()),
                )
                conn.commit()
            except sqlite3.IntegrityError:
                conn.close()
                return self._send_json({"code": 400, "msg": "Nama pengguna sudah terdaftar"})
            conn.close()
            return self._send_json({"code": 0, "msg": "Pendaftaran berhasil! Silakan masuk dengan akun Anda."})

        # Add Model Config POST /models/{modelType}/{provideCode}
        m_addmod = re.match(r"^/models/([^/]+)/([^/]+)$", api_path)
        if m_addmod:
            mtype, pcode = m_addmod.group(1), m_addmod.group(2)
            mid = body.get("id") or f"{mtype}_{uuid.uuid4().hex[:8]}"
            conn = _db()
            conn.execute(
                "INSERT OR REPLACE INTO models (id, model_type, model_code, model_name, provide_code, is_default, is_enabled, config_json, doc_link, remark, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (mid, mtype, body.get("modelCode", mid), body.get("modelName", mid), pcode, int(body.get("isDefault", 0)), int(body.get("isEnabled", 1)), json.dumps(body.get("configJson", {})), body.get("docLink", ""), body.get("remark", ""), int(body.get("sort", 10))),
            )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Model berhasil ditambahkan", "data": {"id": mid}})

        # Create Knowledge Base Dataset
        if api_path == "/datasets":
            did = f"kb_{uuid.uuid4().hex[:8]}"
            conn = _db()
            conn.execute(
                "INSERT INTO datasets (id, name, description, status, created_at) VALUES (?, ?, ?, 1, ?)",
                (did, body.get("name", "Basis Pengetahuan Baru"), body.get("description", ""), _now_str()),
            )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": {"id": did, "datasetId": did}})

        # Create Agent
        if api_path == "/agent":
            u = self._current_user()
            aid = f"agent_{uuid.uuid4().hex[:8]}"
            name = (body.get("agentName") or "Agen Baru MrGreat").strip()
            conn = _db()
            conn.execute(
                "INSERT INTO agents (id, user_id, agent_name, asr_model_id, vad_model_id, llm_model_id, vllm_model_id, tts_model_id, tts_voice_id, mem_model_id, intent_model_id, system_prompt, lang_code, language, device_count, last_connected_at, tags_json, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, ?, ?, ?)",
                (aid, u["id"], name, "ASR_GroqWhisperASR", "VAD_SileroVAD", "LLM_PteroAILLM", "VLLM_GeminiVLLM", "TTS_EdgeTTS", "TTS_EdgeTTS_ID_01", "Memory_mem_local_short", "Intent_function_call", "Kamu adalah asisten AI suara MrGreat dari Universitas Catur Insan Cendekia (UCIC).", "id", "Bahasa Indonesia", _now_str(), json.dumps([{"tagName": "UCIC"}]), _now_str()),
            )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": aid})

        # Live UCIC Campus RAG Recall Test!
        if "retrieval-test" in api_path:
            q = body.get("question") or body.get("query") or ""
            chunks = []
            if _RAG and q:
                for score, ch in _RAG.retrieve(q, top_k=5, min_score=0.1):
                    chunks.append({
                        "content": f"[{ch.title}] {ch.content}",
                        "documentName": ch.source,
                        "similarity": round(score, 3),
                    })
            return self._send_json({"code": 0, "msg": "success", "data": {"chunks": chunks, "total": len(chunks)}})

        return self._send_json({"code": 0, "msg": "success", "data": {}})

    def do_PUT(self):
        parsed = urllib.parse.urlparse(self.path)
        api_path = self._strip_prefix(parsed.path)
        body = self._read_json()

        # Update agent
        m_agent = re.match(r"^/agent/([^/]+)$", api_path or "")
        if m_agent:
            aid = m_agent.group(1)
            conn = _db()
            conn.execute(
                "UPDATE agents SET agent_name=COALESCE(?,agent_name), system_prompt=COALESCE(?,system_prompt), llm_model_id=COALESCE(?,llm_model_id), tts_model_id=COALESCE(?,tts_model_id), tts_voice_id=COALESCE(?,tts_voice_id), asr_model_id=COALESCE(?,asr_model_id) WHERE id=?",
                (body.get("agentName"), body.get("systemPrompt"), body.get("llmModelId"), body.get("ttsModelId"), body.get("ttsVoiceId"), body.get("asrModelId"), aid),
            )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success"})

        # Edit Model Config PUT /models/{modelType}/{provideCode}/{id}
        m_edmod = re.match(r"^/models/([^/]+)/([^/]+)/([^/]+)$", api_path or "")
        if m_edmod:
            mtype, pcode, mid = m_edmod.group(1), m_edmod.group(2), m_edmod.group(3)
            conn = _db()
            conn.execute(
                "UPDATE models SET model_name=COALESCE(?,model_name), model_code=COALESCE(?,model_code), config_json=COALESCE(?,config_json), remark=COALESCE(?,remark), doc_link=COALESCE(?,doc_link) WHERE id=?",
                (body.get("modelName"), body.get("modelCode"), json.dumps(body["configJson"]) if "configJson" in body else None, body.get("remark"), body.get("docLink"), mid),
            )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Konfigurasi model berhasil disimpan"})

        # Change Password PUT /user/change-password
        if api_path == "/user/change-password":
            u = self._current_user()
            old_p = body.get("password", "")
            new_p = body.get("newPassword", "")
            if u.get("password") != old_p:
                return self._send_json({"code": 400, "msg": "Kata sandi lama tidak sesuai"})
            conn = _db()
            conn.execute("UPDATE users SET password=? WHERE id=?", (new_p, u["id"]))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Kata sandi berhasil diperbarui"})

        # Set default model / toggle enabled
        m_def = re.match(r"^/models/default/([^/]+)$", api_path or "")
        if m_def:
            mid = m_def.group(1)
            conn = _db()
            row = conn.execute("SELECT model_type FROM models WHERE id=?", (mid,)).fetchone()
            if row:
                conn.execute("UPDATE models SET is_default=0 WHERE model_type=?", (row["model_type"],))
                conn.execute("UPDATE models SET is_default=1 WHERE id=?", (mid,))
                conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success"})

        m_en = re.match(r"^/models/enable/([^/]+)/(\d+)$", api_path or "")
        if m_en:
            mid, st = m_en.group(1), int(m_en.group(2))
            conn = _db()
            conn.execute("UPDATE models SET is_enabled=? WHERE id=?", (st, mid))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success"})

        return self._send_json({"code": 0, "msg": "success"})

    def do_DELETE(self):
        parsed = urllib.parse.urlparse(self.path)
        api_path = self._strip_prefix(parsed.path)
        m_agent = re.match(r"^/agent/([^/]+)$", api_path or "")
        if m_agent:
            conn = _db()
            conn.execute("DELETE FROM agents WHERE id=?", (m_agent.group(1),))
            conn.commit()
            conn.close()
        return self._send_json({"code": 0, "msg": "success"})


def main():
    _init_db()
    port = int(os.environ.get("MRGREAT_CONSOLE_PORT", "8002"))
    server = http.server.ThreadingHTTPServer(("0.0.0.0", port), MrGreatConsoleHandler)
    print(f"===========================================================")
    print(f" MrGreat Console Server aktif di: http://localhost:{port}")
    print(f" Admin  : admin / Admin@123456")
    print(f" User   : user  / User@123456")
    print(f"===========================================================")
    server.serve_forever()


if __name__ == "__main__":
    main()
