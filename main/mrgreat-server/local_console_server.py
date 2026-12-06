"""
MrGreat Local Full-Stack Console Server (Zero-Docker Mode untuk Windows/macOS/Linux)
Pemegang Hak: Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

Menyajikan antarmuka web (manager-web/dist) sekaligus seluruh REST API /mrgreat/* berbasis SQLite
dan mesin UCIC Campus RAG secara langsung di http://localhost:8002 tanpa wajib Docker, MySQL, atau Redis.
"""

import cgi
import http.server
import json
import os
import random
import re
import sqlite3
import sys
import urllib.parse
import urllib.request
import uuid
from datetime import datetime

try:
    import yaml
except Exception:
    yaml = None

SERVER_DIR = os.path.dirname(os.path.abspath(__file__))
MAIN_DIR = os.path.dirname(SERVER_DIR)
DIST_DIR = os.path.join(MAIN_DIR, "manager-web", "dist")
DATA_DIR = os.path.join(SERVER_DIR, "data")
KNOWLEDGE_DIR = os.path.join(DATA_DIR, "knowledge")
DB_PATH = os.path.join(DATA_DIR, "mrgreat_console.db")
LOCAL_CFG_PATH = os.path.join(DATA_DIR, ".config.yaml")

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

DEFAULT_WEB_MENU = {
    "features": {
        "voiceClone": {"enabled": True},
        "knowledgeBase": {"enabled": True},
        "addressBook": {"enabled": True},
        "voiceprintRecognition": {"enabled": True},
        "mcpAccessPoint": {"enabled": True},
        "vad": {"enabled": True},
        "asr": {"enabled": True},
    }
}

PLUGINS_CATALOG = [
    {
        "id": "plugin_search_campus_knowledge",
        "providerCode": "search_campus_knowledge",
        "name": "UCIC Campus RAG (Pencarian Pengetahuan Kampus)",
        "fields": json.dumps([
            {"key": "top_k", "label": "Jumlah Referensi (top_k)", "type": "number", "default": 3},
            {"key": "min_score", "label": "Ambang Skor Minimum", "type": "number", "default": 0.15},
        ]),
    },
    {
        "id": "plugin_get_time",
        "providerCode": "get_time",
        "name": "Informasi Waktu & Tanggal (WIB/WITA/WIT)",
        "fields": json.dumps([
            {"key": "timezone", "label": "Zona Waktu", "type": "string", "default": "Asia/Jakarta"},
        ]),
    },
    {
        "id": "plugin_get_weather",
        "providerCode": "get_weather",
        "name": "Prakiraan Cuaca Real-Time (Cirebon & Indonesia)",
        "fields": json.dumps([
            {"key": "default_location", "label": "Kota Default", "type": "string", "default": "Cirebon"},
        ]),
    },
    {
        "id": "plugin_play_music",
        "providerCode": "play_music",
        "name": "Pemutar Musik Lokal (ESP32 Audio)",
        "fields": json.dumps([
            {"key": "music_dir", "label": "Direktori Musik", "type": "string", "default": "music"},
        ]),
    },
    {
        "id": "plugin_web_search",
        "providerCode": "web_search",
        "name": "Pencarian Web Real-Time (Tavily / DuckDuckGo)",
        "fields": json.dumps([
            {"key": "max_results", "label": "Maksimal Hasil", "type": "number", "default": 5},
        ]),
    },
    {
        "id": "plugin_change_role",
        "providerCode": "change_role",
        "name": "Ubah Peran / Gaya Bicara Agen",
        "fields": json.dumps([]),
    },
    {
        "id": "plugin_handle_exit_intent",
        "providerCode": "handle_exit_intent",
        "name": "Deteksi Perpisahan & Keluar Percakapan",
        "fields": json.dumps([]),
    },
]


def _now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _load_local_secrets():
    """Muat API key lokal dari data/.config.yaml (file diabaikan git) tanpa pernah menulis kunci ke kode sumber."""
    if not yaml or not os.path.exists(LOCAL_CFG_PATH):
        return {}
    try:
        with open(LOCAL_CFG_PATH, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except Exception:
        return {}


def _init_db():
    local_cfg = _load_local_secrets()
    llm_secrets = local_cfg.get("LLM", {}) or {}
    tts_secrets = local_cfg.get("TTS", {}) or {}
    asr_secrets = local_cfg.get("ASR", {}) or {}

    ptero_key = (llm_secrets.get("PteroAILLM") or {}).get("api_key", "")
    or_key = (llm_secrets.get("OpenRouterLLM") or {}).get("api_key", "")
    nim_key = (llm_secrets.get("NvidiaNIMLLM") or {}).get("api_key", "")
    groq_key = (llm_secrets.get("GroqLLM") or {}).get("api_key", "")
    gemini_key = (llm_secrets.get("GeminiLLM") or {}).get("api_key", "")
    el_key = (tts_secrets.get("ElevenLabsTTS") or {}).get("api_key", "")
    groq_asr_key = (asr_secrets.get("GroqWhisperASR") or {}).get("api_key", groq_key)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.executescript("""
    CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        username TEXT UNIQUE NOT NULL,
        mobile TEXT DEFAULT '',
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
        slm_model_id TEXT,
        vllm_model_id TEXT,
        tts_model_id TEXT,
        tts_voice_id TEXT,
        tts_language TEXT DEFAULT 'Bahasa Indonesia',
        mem_model_id TEXT,
        intent_model_id TEXT,
        system_prompt TEXT,
        summary_memory TEXT DEFAULT '',
        lang_code TEXT DEFAULT 'id',
        language TEXT DEFAULT 'Bahasa Indonesia',
        chat_history_conf INTEGER DEFAULT 2,
        tts_volume INTEGER DEFAULT 0,
        tts_rate INTEGER DEFAULT 0,
        tts_pitch INTEGER DEFAULT 0,
        device_count INTEGER DEFAULT 0,
        last_connected_at TEXT,
        tags_json TEXT DEFAULT '[]',
        functions_json TEXT DEFAULT '[]',
        context_providers_json TEXT DEFAULT '[]',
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
        rag_model_id TEXT DEFAULT 'RAG_UCICLocal',
        status INTEGER DEFAULT 1,
        created_at TEXT
    );
    CREATE TABLE IF NOT EXISTS devices (
        id TEXT PRIMARY KEY,
        agent_id TEXT NOT NULL,
        user_id TEXT DEFAULT '1',
        mac_address TEXT NOT NULL,
        alias TEXT DEFAULT '',
        board TEXT DEFAULT 'ESP32-S3',
        app_version TEXT DEFAULT '1.1.0',
        auto_update INTEGER DEFAULT 1,
        last_connected_at TEXT,
        created_at TEXT
    );
    CREATE TABLE IF NOT EXISTS params (
        id TEXT PRIMARY KEY,
        param_code TEXT UNIQUE NOT NULL,
        param_value TEXT DEFAULT '',
        value_type TEXT DEFAULT 'string',
        remark TEXT DEFAULT ''
    );
    CREATE TABLE IF NOT EXISTS dict_types (
        id TEXT PRIMARY KEY,
        dict_type TEXT UNIQUE NOT NULL,
        dict_name TEXT NOT NULL,
        remark TEXT DEFAULT ''
    );
    CREATE TABLE IF NOT EXISTS dict_data (
        id TEXT PRIMARY KEY,
        dict_type_id TEXT NOT NULL,
        dict_type TEXT NOT NULL,
        dict_label TEXT NOT NULL,
        dict_value TEXT NOT NULL,
        sort INTEGER DEFAULT 1,
        remark TEXT DEFAULT ''
    );
    CREATE TABLE IF NOT EXISTS providers (
        id TEXT PRIMARY KEY,
        model_type TEXT NOT NULL,
        provider_code TEXT NOT NULL,
        name TEXT NOT NULL,
        fields TEXT DEFAULT '[]',
        sort INTEGER DEFAULT 1
    );
    CREATE TABLE IF NOT EXISTS ota_packages (
        id TEXT PRIMARY KEY,
        firmware_name TEXT NOT NULL,
        type TEXT NOT NULL,
        version TEXT NOT NULL,
        size INTEGER DEFAULT 0,
        remark TEXT DEFAULT '',
        firmware_path TEXT DEFAULT '',
        create_date TEXT,
        update_date TEXT
    );
    CREATE TABLE IF NOT EXISTS agent_templates (
        id TEXT PRIMARY KEY,
        agent_name TEXT NOT NULL,
        system_prompt TEXT DEFAULT '',
        asr_model_id TEXT DEFAULT 'ASR_VoskASR',
        vad_model_id TEXT DEFAULT 'VAD_SileroVAD',
        llm_model_id TEXT DEFAULT 'LLM_PteroAILLM',
        vllm_model_id TEXT DEFAULT 'VLLM_GeminiVLLM',
        tts_model_id TEXT DEFAULT 'TTS_EdgeTTS',
        tts_voice_id TEXT DEFAULT 'TTS_EdgeTTS_ID_01',
        mem_model_id TEXT DEFAULT 'Memory_mem_local_short',
        intent_model_id TEXT DEFAULT 'Intent_function_call',
        lang_code TEXT DEFAULT 'id',
        language TEXT DEFAULT 'Bahasa Indonesia',
        sort INTEGER DEFAULT 1
    );
    CREATE TABLE IF NOT EXISTS replacement_words (
        id TEXT PRIMARY KEY,
        file_name TEXT NOT NULL,
        content TEXT NOT NULL,
        word_count INTEGER DEFAULT 0,
        created_at TEXT,
        updated_at TEXT
    );
    """)

    # Seed Admin & Regular User accounts
    cur.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO users (id, username, mobile, password, display_name, super_admin, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            [
                ("1", "admin", "admin (Muhammad Arif Triyana)", "Admin@123456", "Muhammad Arif Triyana", 1, 1, _now_str()),
                ("2", "user", "user (Pengguna UCIC)", "User@123456", "Pengguna UCIC", 0, 1, _now_str()),
            ],
        )

    # Seed Indonesia-curated Models ([Gratis], [Berbayar], [Offline])
    cur.execute("SELECT COUNT(*) FROM models")
    if cur.fetchone()[0] == 0:
        seed_models = [
            # LLM — Ptero AI (Verified live https://ptero.pro/wp-json/mlp/v1)
            ("LLM_PteroAILLM", "LLM", "PteroAILLM", "Ptero AI - Agnes 2.5 Flash [Gratis]", "openai", 1, 1,
             json.dumps({"type": "openai", "base_url": "https://ptero.pro/wp-json/mlp/v1", "model_name": "agnes-2.5-flash:agnes", "api_key": ptero_key, "temperature": 0.7, "max_tokens": 500}),
             "https://ptero.pro/", "Terverifikasi aktif: respons sangat cepat & gratis untuk ESP32", 1),
            ("LLM_PteroAgnes3", "LLM", "PteroAgnes3", "Ptero AI - Agnes 3.0 Flash [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://ptero.pro/wp-json/mlp/v1", "model_name": "agnes-3.0-flash:agnes", "api_key": ptero_key, "temperature": 0.7, "max_tokens": 500}),
             "https://ptero.pro/", "Model generasi terbaru Ptero AI (Gratis)", 2),
            ("LLM_PteroDeepSeek", "LLM", "PteroDeepSeek", "Ptero AI - DeepSeek v4.1 Flash [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://ptero.pro/wp-json/mlp/v1", "model_name": "deepseek-v4.1-flash-1017-free:kiraai", "api_key": ptero_key, "temperature": 0.7, "max_tokens": 500}),
             "https://ptero.pro/", "DeepSeek v4.1 Flash gratis melalui gateway Ptero AI", 3),
            # LLM — OpenRouter (Verified live: Free + Popular Paid)
            ("LLM_OpenRouterFree", "LLM", "OpenRouterFree", "OpenRouter - Free Models Router [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "openrouter/free", "api_key": or_key, "temperature": 0.7, "max_tokens": 500}),
             "https://openrouter.ai/models?max_price=0", "Router otomatis memilih model gratis aktif terbaik di OpenRouter", 4),
            ("LLM_OpenRouterNemotron", "LLM", "OpenRouterNemotron", "OpenRouter - NVIDIA Nemotron 3.5 Lightning [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "nvidia/nemotron-3.5-lightning:free", "api_key": or_key, "temperature": 0.7, "max_tokens": 500}),
             "https://openrouter.ai/", "Model Nemotron 3.5 Lightning gratis di OpenRouter", 5),
            ("LLM_OpenRouterGemma4", "LLM", "OpenRouterGemma4", "OpenRouter - Google Gemma 4 31B [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "google/gemma-4-31b-it:free", "api_key": or_key, "temperature": 0.7, "max_tokens": 500}),
             "https://openrouter.ai/", "Google Gemma 4 31B gratis di OpenRouter", 6),
            ("LLM_OpenRouterGPT4oMini", "LLM", "OpenRouterGPT4oMini", "OpenRouter - OpenAI GPT-4o-mini [Berbayar]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "openai/gpt-4o-mini", "api_key": or_key, "temperature": 0.7, "max_tokens": 500}),
             "https://openrouter.ai/", "OpenAI GPT-4o-mini stabil via OpenRouter", 7),
            ("LLM_OpenRouterClaude", "LLM", "OpenRouterClaude", "OpenRouter - Claude 3.5 Sonnet [Berbayar]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "anthropic/claude-3.5-sonnet", "api_key": or_key, "temperature": 0.7, "max_tokens": 500}),
             "https://openrouter.ai/", "Anthropic Claude 3.5 Sonnet via OpenRouter", 8),
            # LLM — NVIDIA NIM (Verified live active models)
            ("LLM_NvidiaNIMLLM", "LLM", "NvidiaNIMLLM", "NVIDIA NIM - Nemotron 3.5 Bolt [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://integrate.api.nvidia.com/v1", "model_name": "nvidia/nemotron-3.5-bolt-e4b", "api_key": nim_key, "temperature": 0.7, "max_tokens": 500}),
             "https://build.nvidia.com/", "Terverifikasi aktif: respons Bahasa Indonesia ringkas & latensi sangat rendah", 9),
            ("LLM_NvidiaNIMUltra", "LLM", "NvidiaNIMUltra", "NVIDIA NIM - Nemotron 3 Ultra [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://integrate.api.nvidia.com/v1", "model_name": "nvidia/nemotron-3-ultra-550b-a55b", "api_key": nim_key, "temperature": 0.7, "max_tokens": 500}),
             "https://build.nvidia.com/", "Model flagship NVIDIA NIM (Bahasa Indonesia sangat natural)", 10),
            # LLM — Other Global & Offline
            ("LLM_GroqLLM", "LLM", "GroqLLM", "Groq - Llama 3.3 70B Versatile [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://api.groq.com/openai/v1", "model_name": "llama-3.3-70b-versatile", "api_key": groq_key, "temperature": 0.7, "max_tokens": 500}),
             "https://console.groq.com/", "Inferensi LPU super cepat untuk latensi rendah", 11),
            ("LLM_GeminiLLM", "LLM", "GeminiLLM", "Google Gemini 2.0 Flash [Gratis/Berbayar]", "gemini", 0, 1,
             json.dumps({"type": "gemini", "model_name": "gemini-2.0-flash", "api_key": gemini_key}),
             "https://aistudio.google.com/", "Pemahaman Bahasa Indonesia sangat akurat", 12),
            ("LLM_OpenAILLM", "LLM", "OpenAILLM", "OpenAI GPT-4o-mini [Berbayar]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://api.openai.com/v1", "model_name": "gpt-4o-mini", "api_key": "", "temperature": 0.7, "max_tokens": 500}),
             "https://platform.openai.com/", "API resmi OpenAI GPT-4o-mini", 13),
            ("LLM_OllamaLLM", "LLM", "OllamaLLM", "Ollama Lokal [Offline]", "ollama", 0, 1,
             json.dumps({"type": "ollama", "base_url": "http://127.0.0.1:11434", "model_name": "qwen2.5:7b"}),
             "https://ollama.com/", "Berjalan 100% offline di laptop/server lokal", 14),
            ("LLM_vLLM", "LLM", "vLLM", "vLLM Lokal [Offline]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "http://127.0.0.1:8000/v1", "model_name": "Qwen/Qwen2.5-7B-Instruct", "api_key": "vllm-local"}),
             "https://docs.vllm.ai/", "Server inferensi GPU lokal kecepatan tinggi", 15),
            ("LLM_LMStudioLLM", "LLM", "LMStudioLLM", "LM Studio Lokal [Offline]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "http://127.0.0.1:1234/v1", "model_name": "local-model", "api_key": "lm-studio"}),
             "https://lmstudio.ai/", "Server API lokal LM Studio", 16),

            # ASR (5 models)
            ("ASR_GroqWhisperASR", "ASR", "GroqWhisperASR", "Groq Whisper Turbo [Gratis]", "openai", 1, 1,
             json.dumps({"type": "openai", "base_url": "https://api.groq.com/openai/v1/audio/transcriptions", "api_key": groq_asr_key, "model_name": "whisper-large-v3-turbo", "language": "id", "output_dir": "tmp/"}),
             "https://console.groq.com/", "Speech-to-Text super cepat untuk Bahasa Indonesia & Inggris", 1),
            ("ASR_VoskASR", "ASR", "VoskASR", "Vosk ASR Lokal [Offline]", "vosk", 0, 1,
             json.dumps({"type": "vosk", "model_path": "models/vosk-model-small-en-us-0.15", "output_dir": "tmp/"}),
             "https://alphacephei.com/vosk/models", "Pengenalan suara offline ringan (vosk sudah terpasang)", 2),
            ("ASR_SherpaLocalASR", "ASR", "SherpaLocalASR", "Sherpa-ONNX Lokal [Offline]", "sherpa_onnx_local", 0, 1,
             json.dumps({"type": "sherpa_onnx_local", "model_dir": "models/sherpa-onnx", "output_dir": "tmp/"}),
             "https://github.com/k2-fsa/sherpa-onnx", "Pengenalan suara offline multi-bahasa tanpa internet", 3),
            ("ASR_DeepgramASR", "ASR", "DeepgramASR", "Deepgram Nova-2 [Berbayar]", "deepgram", 0, 1,
             json.dumps({"type": "deepgram", "base_url": "https://api.deepgram.com/v1/listen", "api_key": "", "model_name": "nova-2", "language": "id", "output_dir": "tmp/"}),
             "https://deepgram.com/", "Latensi sangat rendah untuk Bahasa Indonesia", 4),
            ("ASR_OpenAIASR", "ASR", "OpenAIASR", "OpenAI Whisper [Berbayar]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://api.openai.com/v1/audio/transcriptions", "api_key": "", "model_name": "whisper-1", "language": "id", "output_dir": "tmp/"}),
             "https://platform.openai.com/", "Akurasi tinggi multi-bahasa", 5),

            # TTS (6 models)
            ("TTS_EdgeTTS", "TTS", "EdgeTTS", "Edge TTS [Gratis]", "edge", 1, 1,
             json.dumps({"type": "edge", "voice": "id-ID-GadisNeural", "output_dir": "tmp/"}),
             "https://github.com/rany2/edge-tts", "Suara Bahasa Indonesia & Inggris natural tanpa API key (aktif)", 1),
            ("TTS_ElevenLabsTTS", "TTS", "ElevenLabsTTS", "ElevenLabs Flash v2.5 [Free Tier/Berbayar]", "elevenlabs", 0, 1,
             json.dumps({"type": "elevenlabs", "base_url": "https://api.elevenlabs.io/v1", "api_key": el_key, "model_id": "eleven_flash_v2_5", "voice": "pNInz6obpgDQGcFmaJgB", "output_dir": "tmp/"}),
             "https://elevenlabs.io/", "Terverifikasi aktif: 6 suara Free Tier & suara Premium berlatensi rendah", 2),
            ("TTS_SupertonicTTS", "TTS", "SupertonicTTS", "Supertonic TTS [Gratis/Offline]", "supertonic", 0, 1,
             json.dumps({"type": "supertonic", "api_url": "http://127.0.0.1:8080/tts", "voice": "F1", "lang": "id", "speed": 1.05}),
             "https://huggingface.co/Supertone/supertonic-3", "Sintesis suara cepat lokal/HTTP", 3),
            ("TTS_OpenAITTS", "TTS", "OpenAITTS", "OpenAI TTS-1 [Berbayar]", "openai", 0, 1,
             json.dumps({"type": "openai", "api_url": "https://api.openai.com/v1/audio/speech", "api_key": "", "model": "tts-1", "voice": "nova"}),
             "https://platform.openai.com/", "Suara natural multi-bahasa", 4),
            ("TTS_FishSpeech", "TTS", "FishSpeech", "Fish Speech Voice Clone [Gratis/Offline]", "fishspeech", 0, 1,
             json.dumps({"type": "fishspeech", "api_url": "http://127.0.0.1:8080/v1/tts", "reference_id": ""}),
             "https://github.com/fishaudio/fish-speech", "Kloning suara lokal gratis", 5),
            ("TTS_GPTSoVITS", "TTS", "GPT_SOVITS_V2", "GPT-SoVITS V2 Voice Clone [Gratis/Offline]", "gpt_sovits_v2", 0, 1,
             json.dumps({"type": "gpt_sovits_v2", "url": "http://127.0.0.1:9880/tts", "text_lang": "id", "prompt_lang": "id"}),
             "https://github.com/RVC-Boss/GPT-SoVITS", "Kloning suara ekspresif lokal gratis", 6),

            # VAD
            ("VAD_SileroVAD", "VAD", "SileroVAD", "Silero VAD [Offline]", "silero", 1, 1,
             json.dumps({"type": "silero", "threshold": 0.5, "min_silence_duration_ms": 600}), "", "Deteksi aktivitas suara lokal ultra-cepat", 1),

            # VLLM (3 options)
            ("VLLM_GeminiVLLM", "VLLM", "GeminiVLLM", "Google Gemini Vision [Gratis/Berbayar]", "openai", 1, 1,
             json.dumps({"type": "openai", "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/", "model_name": "gemini-2.0-flash", "api_key": gemini_key}),
             "https://aistudio.google.com/", "Analisis gambar ESP32-CAM dengan Gemini Vision", 1),
            ("VLLM_GroqVLLM", "VLLM", "GroqVLLM", "Groq Llama 3.2 Vision [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://api.groq.com/openai/v1", "model_name": "llama-3.2-11b-vision-preview", "api_key": groq_key}),
             "https://console.groq.com/", "Analisis gambar cepat gratis via Groq", 2),
            ("VLLM_OpenAIVLLM", "VLLM", "OpenAIVLLM", "OpenAI GPT-4o Vision [Berbayar]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://api.openai.com/v1", "model_name": "gpt-4o-mini", "api_key": ""}),
             "https://platform.openai.com/", "Analisis gambar akurasi tinggi via OpenAI", 3),

            # Intent (2 options)
            ("Intent_function_call", "Intent", "function_call", "Function Call & UCIC RAG [Aktif]", "function_call", 1, 1,
             json.dumps({"type": "function_call"}), "", "Mendukung RAG Kampus UCIC, Cuaca, Waktu, Musik, & MCP", 1),
            ("Intent_nointent", "Intent", "nointent", "Direct Chat / Tanpa Intent [Latensi Tercepat]", "nointent", 0, 1,
             json.dumps({"type": "nointent"}), "", "Langsung ke LLM tanpa pengecekan plugin (paling cepat)", 2),

            # Memory (3 options)
            ("Memory_mem_local_short", "Memory", "mem_local_short", "Memori Lokal Ringkas [Gratis]", "mem_local_short", 1, 1,
             json.dumps({"type": "mem_local_short"}), "", "Ringkasan percakapan privat berlatensi rendah", 1),
            ("Memory_mem0ai", "Memory", "mem0ai", "Mem0 AI Cloud Memory [Berbayar]", "mem0ai", 0, 1,
             json.dumps({"type": "mem0ai", "api_key": ""}), "https://mem0.ai/", "Memori jangka panjang berbasis cloud Mem0", 2),
            ("Memory_nomem", "Memory", "nomem", "Tanpa Memori [Latensi Tercepat]", "nomem", 0, 1,
             json.dumps({"type": "nomem"}), "", "Hemat token & waktu respons paling singkat", 3),

            # RAG (1 default)
            ("RAG_UCICLocal", "RAG", "UCICCampusRAG", "UCIC Campus Hybrid RAG [Offline/Default]", "ucic_rag", 1, 1,
             json.dumps({"default_dataset": "config/assets/ucic_dataset.json", "custom_dir": "data/knowledge"}), "", "Basis pengetahuan resmi UCIC + PDF/JSON/TXT/MD/DOCX (<10ms)", 1),
        ]
        cur.executemany(
            "INSERT INTO models (id, model_type, model_code, model_name, provide_code, is_default, is_enabled, config_json, doc_link, remark, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            seed_models,
        )

    # Seed Voices — Comma-separated languages + REAL playable preview MP3s for Edge TTS & ElevenLabs!
    cur.execute("SELECT COUNT(*) FROM voices")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO voices (id, tts_model_id, name, tts_voice, languages, voice_demo, remark, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            [
                # Edge TTS (5 real MP3s)
                ("TTS_EdgeTTS_ID_01", "TTS_EdgeTTS", "Gadis (Indonesia) [Gratis]", "id-ID-GadisNeural", "Bahasa Indonesia", "/audio/voices/id-ID-GadisNeural.mp3", "Suara wanita natural Bahasa Indonesia (Microsoft Edge)", 1),
                ("TTS_EdgeTTS_ID_02", "TTS_EdgeTTS", "Ardi (Indonesia) [Gratis]", "id-ID-ArdiNeural", "Bahasa Indonesia", "/audio/voices/id-ID-ArdiNeural.mp3", "Suara pria natural Bahasa Indonesia (Microsoft Edge)", 2),
                ("TTS_EdgeTTS_EN_01", "TTS_EdgeTTS", "Jenny (English US) [Gratis]", "en-US-JennyNeural", "English", "/audio/voices/en-US-JennyNeural.mp3", "Natural US English female voice", 3),
                ("TTS_EdgeTTS_EN_02", "TTS_EdgeTTS", "Guy (English US) [Gratis]", "en-US-GuyNeural", "English", "/audio/voices/en-US-GuyNeural.mp3", "Natural US English male voice", 4),
                ("TTS_EdgeTTS_EN_03", "TTS_EdgeTTS", "Aria (English US) [Gratis]", "en-US-AriaNeural", "English", "/audio/voices/en-US-AriaNeural.mp3", "Expressive US English female voice", 5),
                # ElevenLabs Flash v2.5 (6 verified Free-Tier MP3s + 1 Paid voice)
                ("TTS_ElevenLabs_01", "TTS_ElevenLabsTTS", "Adam (ElevenLabs) [Free Tier]", "pNInz6obpgDQGcFmaJgB", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-adam.mp3", "ElevenLabs Flash v2.5 narator pria jernih (terverifikasi aktif)", 1),
                ("TTS_ElevenLabs_02", "TTS_ElevenLabsTTS", "Sarah (ElevenLabs) [Free Tier]", "EXAVITQu4vr4xnSDxMaL", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-sarah.mp3", "ElevenLabs Flash v2.5 suara wanita hangat (terverifikasi aktif)", 2),
                ("TTS_ElevenLabs_03", "TTS_ElevenLabsTTS", "Antoni (ElevenLabs) [Free Tier]", "ErXwobaYiN019PkySvjV", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-antoni.mp3", "ElevenLabs Flash v2.5 suara pria ramah (terverifikasi aktif)", 3),
                ("TTS_ElevenLabs_04", "TTS_ElevenLabsTTS", "Charlie (ElevenLabs) [Free Tier]", "IKne3meq5aSn9XLyUdCD", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-charlie.mp3", "ElevenLabs Flash v2.5 suara pria kasual (terverifikasi aktif)", 4),
                ("TTS_ElevenLabs_05", "TTS_ElevenLabsTTS", "George (ElevenLabs) [Free Tier]", "JBFqnCBsd6RMkjVDRZzb", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-george.mp3", "ElevenLabs Flash v2.5 suara profesional (terverifikasi aktif)", 5),
                ("TTS_ElevenLabs_06", "TTS_ElevenLabsTTS", "Lily (ElevenLabs) [Free Tier]", "pFZP5JQG7iQjIQuC4Bku", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-lily.mp3", "ElevenLabs Flash v2.5 suara wanita ekspresif (terverifikasi aktif)", 6),
                ("TTS_ElevenLabs_07", "TTS_ElevenLabsTTS", "Rachel (ElevenLabs Library) [Berbayar]", "21m00Tcm4TlvDq8ikWAM", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-sarah.mp3", "Memerlukan paket ElevenLabs berbayar (Starter/Creator)", 7),
                # Supertonic TTS
                ("TTS_Supertonic_01", "TTS_SupertonicTTS", "Supertonic F1 (Wanita) [Gratis/Offline]", "F1", "Bahasa Indonesia, English", "/audio/voices/id-ID-GadisNeural.mp3", "Suara wanita cepat Supertonic", 1),
                ("TTS_Supertonic_02", "TTS_SupertonicTTS", "Supertonic M1 (Pria) [Gratis/Offline]", "M1", "Bahasa Indonesia, English", "/audio/voices/id-ID-ArdiNeural.mp3", "Suara pria cepat Supertonic", 2),
                # OpenAI TTS
                ("TTS_OpenAI_01", "TTS_OpenAITTS", "Nova (OpenAI TTS-1) [Berbayar]", "nova", "Bahasa Indonesia, English", "/audio/voices/en-US-JennyNeural.mp3", "Suara wanita natural OpenAI TTS-1", 1),
                ("TTS_OpenAI_02", "TTS_OpenAITTS", "Alloy (OpenAI TTS-1) [Berbayar]", "alloy", "Bahasa Indonesia, English", "/audio/voices/en-US-GuyNeural.mp3", "Suara netral OpenAI TTS-1", 2),
                # Fish Speech & GPT-SoVITS
                ("TTS_Fish_01", "TTS_FishSpeech", "Suara Kloning Kampus UCIC [Offline]", "ucic_clone_01", "Bahasa Indonesia, English", "/audio/voices/id-ID-GadisNeural.mp3", "Referensi kloning suara Fish Speech lokal", 1),
                ("TTS_SoVITS_01", "TTS_GPTSoVITS", "Suara GPT-SoVITS UCIC [Offline]", "ucic_sovits_01", "Bahasa Indonesia, English", "/audio/voices/id-ID-ArdiNeural.mp3", "Referensi kloning suara GPT-SoVITS V2 lokal", 1),
            ],
        )

    # Seed ONLY ONE clean default Agent for testing (as requested by user!)
    cur.execute("SELECT COUNT(*) FROM agents")
    if cur.fetchone()[0] == 0:
        now = _now_str()
        default_funcs = [
            {"pluginId": "plugin_search_campus_knowledge", "name": "UCIC Campus RAG (Pencarian Pengetahuan Kampus)", "paramInfo": {"top_k": 3, "min_score": 0.15}},
            {"pluginId": "plugin_get_time", "name": "Informasi Waktu & Tanggal (WIB/WITA/WIT)", "paramInfo": {"timezone": "Asia/Jakarta"}},
            {"pluginId": "plugin_get_weather", "name": "Prakiraan Cuaca Real-Time (Cirebon & Indonesia)", "paramInfo": {"default_location": "Cirebon"}},
            {"pluginId": "plugin_play_music", "name": "Pemutar Musik Lokal (ESP32 Audio)", "paramInfo": {"music_dir": "music"}},
        ]
        cur.execute(
            """INSERT INTO agents (
                id, user_id, agent_name, asr_model_id, vad_model_id, llm_model_id, slm_model_id,
                vllm_model_id, tts_model_id, tts_voice_id, tts_language, mem_model_id, intent_model_id,
                system_prompt, summary_memory, lang_code, language, chat_history_conf,
                device_count, last_connected_at, tags_json, functions_json, context_providers_json, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                "agent_ucic_01", "1", "MrGreat - Asisten Kampus UCIC",
                "ASR_GroqWhisperASR", "VAD_SileroVAD", "LLM_PteroAILLM", "LLM_NvidiaNIMLLM",
                "VLLM_GeminiVLLM", "TTS_EdgeTTS", "TTS_EdgeTTS_ID_01", "Bahasa Indonesia",
                "Memory_mem_local_short", "Intent_function_call",
                "Kamu adalah MrGreat, asisten AI suara resmi Universitas Catur Insan Cendekia (UCIC) Cirebon yang dikembangkan oleh Muhammad Arif Triyana (Teknik Informatika UCIC). Jawab singkat, ramah, akurat, dan bebas halusinasi berdasarkan RAG Kampus UCIC.",
                "Pengguna aktif menguji MrGreat Server v1.0.0 untuk asisten suara kampus UCIC berbasis ESP32.",
                "id", "Bahasa Indonesia", 2, 1, now,
                json.dumps([{"id": "tag_1", "tagName": "RAG UCIC"}, {"id": "tag_2", "tagName": "ESP32-S3"}]),
                json.dumps(default_funcs),
                json.dumps([]),
                now,
            ),
        )

    # Seed 1 default ESP32 device bound to MrGreat - Asisten Kampus UCIC
    cur.execute("SELECT COUNT(*) FROM devices")
    if cur.fetchone()[0] == 0:
        now = _now_str()
        cur.execute(
            "INSERT INTO devices (id, agent_id, user_id, mac_address, alias, board, app_version, auto_update, last_connected_at, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            ("dev_esp32_01", "agent_ucic_01", "1", "AA:BB:CC:DD:EE:01", "MrGreat Robot ESP32-S3 UCIC", "ESP32-S3-Box3", "1.1.0", 1, now, now),
        )

    # Seed Knowledge Base Datasets
    cur.execute("SELECT COUNT(*) FROM datasets")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO datasets (id, name, description, rag_model_id, status, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            [
                ("kb_ucic_default", "Basis Pengetahuan Resmi Kampus UCIC (Default)", "Dataset ucic_dataset.json bawaan: Profil UCIC, Rektor Assoc. Prof. Dr. Chandra Lukita, 4 Fakultas, Prodi, dan Pencipta Muhammad Arif Triyana.", "RAG_UCICLocal", 1, _now_str()),
                ("kb_custom_docs", "Dokumen Kustom Pengguna (PDF / JSON / TXT / MD / DOCX)", "Seluruh berkas tambahan yang diunggah ke data/knowledge/ otomatis diindeks oleh UCIC Campus RAG.", "RAG_UCICLocal", 1, _now_str()),
            ],
        )

    # Seed System Parameters
    cur.execute("SELECT COUNT(*) FROM params")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO params (id, param_code, param_value, value_type, remark) VALUES (?, ?, ?, ?, ?)",
            [
                ("param_1", "server.websocket", "ws://localhost:8000/mrgreat/v1/", "string", "Alamat WebSocket MrGreat Server untuk perangkat ESP32"),
                ("param_2", "server.ota", "http://localhost:8002/mrgreat/ota/", "string", "Alamat OTA firmware ESP32"),
                ("param_3", "server.name", "MrGreat Server - UCIC AI Platform", "string", "Nama sistem konsol manajemen"),
                ("param_4", "server.allow_user_register", "true", "boolean", "Izinkan pendaftaran akun pengguna baru"),
                ("param_5", "system.web.menu", json.dumps(DEFAULT_WEB_MENU), "json", "Konfigurasi fitur antarmuka web MrGreat"),
                ("param_6", "rag.default_dataset", "config/assets/ucic_dataset.json", "string", "Berkas dataset kampus UCIC bawaan"),
            ],
        )

    # Seed Dictionary Types & Data
    cur.execute("SELECT COUNT(*) FROM dict_types")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO dict_types (id, dict_type, dict_name, remark) VALUES (?, ?, ?, ?)",
            [
                ("dt_firmware", "FIRMWARE_TYPE", "Tipe Board Hardware ESP32", "Daftar papan mikrokontroler yang didukung MrGreat"),
                ("dt_lang", "INTERACTION_LANG", "Bahasa Interaksi", "Bahasa utama percakapan suara MrGreat"),
            ],
        )
        cur.executemany(
            "INSERT INTO dict_data (id, dict_type_id, dict_type, dict_label, dict_value, sort, remark) VALUES (?, ?, ?, ?, ?, ?, ?)",
            [
                ("dd_1", "dt_firmware", "FIRMWARE_TYPE", "ESP32-S3-Box3 (MrGreat Robot)", "esp32-s3-box3", 1, "Papan ESP32-S3 dengan layar & audio"),
                ("dd_2", "dt_firmware", "FIRMWARE_TYPE", "ESP32-S3-N16R8 Breadboard", "esp32-s3-bread", 2, "Perakitan kustom Sela AI / Riri Boneka"),
                ("dd_3", "dt_firmware", "FIRMWARE_TYPE", "M5Stack CoreS3", "m5stack-cores3", 3, "Perangkat M5Stack CoreS3"),
                ("dd_4", "dt_lang", "INTERACTION_LANG", "Bahasa Indonesia", "id", 1, "Bahasa utama default UCIC"),
                ("dd_5", "dt_lang", "INTERACTION_LANG", "English", "en", 2, "Bahasa Inggris internasional"),
            ],
        )

    # Seed Model Providers table (for Penyedia Model page)
    cur.execute("SELECT COUNT(*) FROM providers")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO providers (id, model_type, provider_code, name, fields, sort) VALUES (?, ?, ?, ?, ?, ?)",
            [
                ("prov_llm_openai", "LLM", "openai", "OpenAI-Compatible (Ptero AI / OpenRouter / NVIDIA NIM / Groq / OpenAI)", json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"}]), 1),
                ("prov_llm_gemini", "LLM", "gemini", "Google Gemini", json.dumps([{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"}]), 2),
                ("prov_llm_ollama", "LLM", "ollama", "Ollama Lokal [Offline]", json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"}]), 3),
                ("prov_asr_openai", "ASR", "openai", "Groq Whisper / OpenAI Whisper", json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_name","label":"Model","type":"string"},{"key":"language","label":"Bahasa","type":"string"}]), 4),
                ("prov_asr_vosk", "ASR", "vosk", "Vosk ASR Lokal [Offline]", json.dumps([{"key":"model_path","label":"Path Model","type":"string"}]), 5),
                ("prov_asr_sherpa", "ASR", "sherpa_onnx_local", "Sherpa-ONNX Lokal [Offline]", json.dumps([{"key":"model_dir","label":"Direktori Model","type":"string"}]), 6),
                ("prov_asr_deepgram", "ASR", "deepgram", "Deepgram Nova-2 [Berbayar]", json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_name","label":"Model","type":"string"}]), 7),
                ("prov_tts_edge", "TTS", "edge", "Microsoft Edge TTS [Gratis]", json.dumps([{"key":"voice","label":"ID Suara","type":"string"}]), 8),
                ("prov_tts_eleven", "TTS", "elevenlabs", "ElevenLabs Flash v2.5 [Free Tier/Berbayar]", json.dumps([{"key":"api_key","label":"API Key","type":"string"},{"key":"model_id","label":"Model ID","type":"string"},{"key":"voice","label":"Voice ID","type":"string"}]), 9),
                ("prov_tts_super", "TTS", "supertonic", "Supertonic TTS [Gratis/Offline]", json.dumps([{"key":"api_url","label":"API URL","type":"string"},{"key":"voice","label":"Suara","type":"string"}]), 10),
                ("prov_tts_fish", "TTS", "fishspeech", "Fish Speech Voice Clone [Offline]", json.dumps([{"key":"api_url","label":"API URL","type":"string"},{"key":"reference_id","label":"Reference ID","type":"string"}]), 11),
            ],
        )

    # Seed Agent Templates
    cur.execute("SELECT COUNT(*) FROM agent_templates")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO agent_templates (id, agent_name, system_prompt, asr_model_id, vad_model_id, llm_model_id, vllm_model_id, tts_model_id, tts_voice_id, mem_model_id, intent_model_id, lang_code, language, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                ("tpl_ucic_01", "MrGreat (Asisten Kampus UCIC)", "Kamu adalah MrGreat, asisten AI suara resmi Universitas Catur Insan Cendekia (UCIC) Cirebon yang dikembangkan oleh Muhammad Arif Triyana (Teknik Informatika UCIC). Jawab singkat, ramah, akurat, dan bebas halusinasi berdasarkan RAG Kampus UCIC.", "ASR_GroqWhisperASR", "VAD_SileroVAD", "LLM_PteroAILLM", "VLLM_GeminiVLLM", "TTS_EdgeTTS", "TTS_EdgeTTS_ID_01", "Memory_mem_local_short", "Intent_function_call", "id", "Bahasa Indonesia", 1),
                ("tpl_sela_02", "Sela AI (Resepsionis FTI UCIC)", "Kamu adalah Sela AI, resepsionis virtual Fakultas Teknologi dan Informasi Universitas Catur Insan Cendekia (UCIC) yang sopan dan informatif.", "ASR_GroqWhisperASR", "VAD_SileroVAD", "LLM_NvidiaNIMLLM", "VLLM_GeminiVLLM", "TTS_ElevenLabsTTS", "TTS_ElevenLabs_02", "Memory_mem_local_short", "Intent_function_call", "id", "Bahasa Indonesia", 2),
                ("tpl_riri_03", "Riri (Boneka Pintar Interaktif)", "Kamu adalah Riri, boneka pintar interaktif karya mahasiswa UCIC yang ceria, edukatif, dan suka bercerita untuk anak-anak.", "ASR_GroqWhisperASR", "VAD_SileroVAD", "LLM_OpenRouterFree", "VLLM_GeminiVLLM", "TTS_EdgeTTS", "TTS_EdgeTTS_ID_01", "Memory_mem_local_short", "Intent_function_call", "id", "Bahasa Indonesia", 3),
            ],
        )

    # Seed OTA Firmware entry
    cur.execute("SELECT COUNT(*) FROM ota_packages")
    if cur.fetchone()[0] == 0:
        now = _now_str()
        cur.execute(
            "INSERT INTO ota_packages (id, firmware_name, type, version, size, remark, firmware_path, create_date, update_date) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            ("ota_mrgreat_110", "mrgreat-esp32s3-v1.1.0.bin", "esp32-s3-box3", "1.1.0", 2457600, "Firmware resmi MrGreat Robot ESP32-S3 UCIC (WebSocket + Opus)", "/ota/mrgreat-esp32s3-v1.1.0.bin", now, now),
        )

    # Seed Replacement Words (Kata Pengganti ASR Indonesia)
    cur.execute("SELECT COUNT(*) FROM replacement_words")
    if cur.fetchone()[0] == 0:
        now = _now_str()
        sample_words = "ucik=UCIC\nyusis=UCIC\nmister grit=MrGreat\ncirebun=Cirebon\narip triana=Muhammad Arif Triyana"
        cur.execute(
            "INSERT INTO replacement_words (id, file_name, content, word_count, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
            ("rw_ucic_01", "koreksi-istilah-ucic.txt", sample_words, 5, now, now),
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
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, Accept-Language")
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
        return dict(row) if row else {
            "id": "1", "username": "admin", "mobile": "admin (Muhammad Arif Triyana)",
            "display_name": "Muhammad Arif Triyana", "super_admin": 1, "status": 1,
        }

    def _strip_prefix(self, path):
        for pfx in ("/mrgreat", "/xiaozhi"):
            if path.startswith(pfx):
                return path[len(pfx):]
        return None

    def _get_web_menu(self):
        conn = _db()
        row = conn.execute("SELECT param_value FROM params WHERE param_code = 'system.web.menu'").fetchone()
        conn.close()
        if row and row["param_value"]:
            try:
                return json.loads(row["param_value"])
            except Exception:
                pass
        return DEFAULT_WEB_MENU

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, Accept-Language")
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
                    "systemWebMenu": self._get_web_menu(),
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

        # 4. Agent list & search
        if api_path in ("/agent/list", "/agent/all"):
            u = self._current_user()
            kw = (qs.get("keyword") or [""])[0].strip().lower()
            conn = _db()
            if u["super_admin"]:
                rows = conn.execute("SELECT * FROM agents ORDER BY created_at DESC").fetchall()
            else:
                rows = conn.execute("SELECT * FROM agents WHERE user_id = ? ORDER BY created_at DESC", (u["id"],)).fetchall()
            models_map = {r["id"]: r["model_name"] for r in conn.execute("SELECT id, model_name FROM models").fetchall()}
            voices_map = {r["id"]: r["name"] for r in conn.execute("SELECT id, name FROM voices").fetchall()}
            dev_counts = {}
            for d in conn.execute("SELECT agent_id, COUNT(*) AS cnt FROM devices GROUP BY agent_id").fetchall():
                dev_counts[d["agent_id"]] = d["cnt"]
            conn.close()
            out = []
            for r in rows:
                if kw and kw not in (r["agent_name"] or "").lower() and kw not in (r["system_prompt"] or "").lower():
                    continue
                out.append({
                    "id": r["id"],
                    "agentId": r["id"],
                    "agentName": r["agent_name"],
                    "llmModelId": r["llm_model_id"],
                    "llmModelName": models_map.get(r["llm_model_id"], r["llm_model_id"]),
                    "ttsModelId": r["tts_model_id"],
                    "ttsModelName": models_map.get(r["tts_model_id"], r["tts_model_id"]),
                    "ttsVoiceId": r["tts_voice_id"],
                    "ttsVoiceName": voices_map.get(r["tts_voice_id"], "Gadis (Indonesia)"),
                    "memModelId": r["mem_model_id"],
                    "systemPrompt": r["system_prompt"],
                    "deviceCount": dev_counts.get(r["id"], r["device_count"]),
                    "lastConnectedAt": r["last_connected_at"],
                    "tags": json.loads(r["tags_json"] or "[]"),
                })
            return self._send_json({"code": 0, "msg": "success", "data": out})

        # 4b. Agent templates (list & page & single)
        if api_path == "/agent/template":
            conn = _db()
            rows = conn.execute("SELECT * FROM agent_templates ORDER BY sort ASC").fetchall()
            conn.close()
            tlist = [
                {
                    "id": r["id"], "agentName": r["agent_name"], "systemPrompt": r["system_prompt"],
                    "asrModelId": r["asr_model_id"], "vadModelId": r["vad_model_id"],
                    "llmModelId": r["llm_model_id"], "vllmModelId": r["vllm_model_id"],
                    "ttsModelId": r["tts_model_id"], "ttsVoiceId": r["tts_voice_id"],
                    "memModelId": r["mem_model_id"], "intentModelId": r["intent_model_id"],
                    "langCode": r["lang_code"], "language": r["language"], "sort": r["sort"],
                }
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": tlist})

        if api_path == "/agent/template/page":
            kw = (qs.get("agentName") or [""])[0].strip().lower()
            conn = _db()
            rows = conn.execute("SELECT * FROM agent_templates ORDER BY sort ASC").fetchall()
            conn.close()
            tlist = []
            for idx, r in enumerate(rows, 1):
                if kw and kw not in r["agent_name"].lower():
                    continue
                tlist.append({
                    "id": r["id"], "serialNumber": idx, "agentName": r["agent_name"],
                    "systemPrompt": r["system_prompt"], "asrModelId": r["asr_model_id"],
                    "vadModelId": r["vad_model_id"], "llmModelId": r["llm_model_id"],
                    "vllmModelId": r["vllm_model_id"], "ttsModelId": r["tts_model_id"],
                    "ttsVoiceId": r["tts_voice_id"], "memModelId": r["mem_model_id"],
                    "intentModelId": r["intent_model_id"], "langCode": r["lang_code"],
                    "language": r["language"], "sort": r["sort"],
                })
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(tlist), "list": tlist}})

        m_tpl = re.match(r"^/agent/template/([^/]+)$", api_path)
        if m_tpl:
            conn = _db()
            r = conn.execute("SELECT * FROM agent_templates WHERE id = ?", (m_tpl.group(1),)).fetchone()
            conn.close()
            if r:
                return self._send_json({"code": 0, "msg": "success", "data": {
                    "id": r["id"], "agentName": r["agent_name"], "systemPrompt": r["system_prompt"],
                    "asrModelId": r["asr_model_id"], "vadModelId": r["vad_model_id"],
                    "llmModelId": r["llm_model_id"], "vllmModelId": r["vllm_model_id"],
                    "ttsModelId": r["tts_model_id"], "ttsVoiceId": r["tts_voice_id"],
                    "memModelId": r["mem_model_id"], "intentModelId": r["intent_model_id"],
                    "langCode": r["lang_code"], "language": r["language"], "sort": r["sort"],
                }})

        # 4c. Agent sub-resources: tags, snapshots, sessions, chat-history, mcp, voice-print
        m_tags = re.match(r"^/agent/([^/]+)/tags$", api_path)
        if m_tags:
            conn = _db()
            r = conn.execute("SELECT tags_json FROM agents WHERE id = ?", (m_tags.group(1),)).fetchone()
            conn.close()
            tags = json.loads(r["tags_json"] or "[]") if r else []
            return self._send_json({"code": 0, "msg": "success", "data": tags})

        if re.match(r"^/agent/([^/]+)/snapshots", api_path):
            return self._send_json({"code": 0, "msg": "success", "data": {"total": 0, "list": []}})

        if re.match(r"^/agent/([^/]+)/sessions$", api_path):
            return self._send_json({
                "code": 0, "msg": "success",
                "data": {
                    "total": 1,
                    "list": [{
                        "sessionId": "sess_ucic_demo_01",
                        "createdAt": _now_str(),
                        "chatCount": 2,
                    }],
                },
            })

        if re.match(r"^/agent/([^/]+)/chat-history/([^/]+)$", api_path):
            return self._send_json({
                "code": 0, "msg": "success",
                "data": [
                    {"chatType": 1, "content": "Siapa Rektor Universitas Catur Insan Cendekia?", "createdAt": _now_str(), "audioId": ""},
                    {"chatType": 2, "content": "Rektor Universitas Catur Insan Cendekia (UCIC) Cirebon adalah Assoc. Prof. Dr. Chandra Lukita, S.E., M.M., M.TI.", "createdAt": _now_str(), "audioId": ""},
                ],
            })

        if re.match(r"^/agent/mcp/address/([^/]+)$", api_path):
            return self._send_json({"code": 0, "msg": "success", "data": "ws://localhost:8004/mcp_endpoint/call/?token=mrgreat-ucic-local"})

        if re.match(r"^/agent/mcp/tools/([^/]+)$", api_path):
            return self._send_json({"code": 0, "msg": "success", "data": ["search_campus_knowledge", "get_time", "get_weather", "play_music"]})

        if re.match(r"^/agent/voice-print/list/([^/]+)$", api_path):
            return self._send_json({"code": 0, "msg": "success", "data": []})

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
                    "llmModelId": r["llm_model_id"], "slmModelId": r["slm_model_id"] or r["llm_model_id"],
                    "vllmModelId": r["vllm_model_id"],
                    "ttsModelId": r["tts_model_id"], "ttsVoiceId": r["tts_voice_id"],
                    "ttsLanguage": r["tts_language"] or "Bahasa Indonesia",
                    "memModelId": r["mem_model_id"], "intentModelId": r["intent_model_id"],
                    "systemPrompt": r["system_prompt"], "summaryMemory": r["summary_memory"] or "",
                    "langCode": r["lang_code"], "language": r["language"],
                    "chatHistoryConf": r["chat_history_conf"] if r["chat_history_conf"] is not None else 2,
                    "ttsVolume": r["tts_volume"] or 0, "ttsRate": r["tts_rate"] or 0, "ttsPitch": r["tts_pitch"] or 0,
                    "functions": json.loads(r["functions_json"] or "[]"),
                    "contextProviders": json.loads(r["context_providers_json"] or "[]"),
                    "correctWordFileIds": ["rw_ucic_01"],
                },
            })

        # 6. Models: LLM names (CRITICAL: array expected by roleConfig.vue!)
        if api_path == "/models/llm/names":
            mname = (qs.get("modelName") or [""])[0].strip().lower()
            conn = _db()
            rows = conn.execute("SELECT id, model_name, provide_code FROM models WHERE UPPER(model_type) = 'LLM' AND is_enabled = 1 ORDER BY sort ASC").fetchall()
            conn.close()
            out = [
                {"id": r["id"], "modelName": r["model_name"], "type": r["provide_code"]}
                for r in rows
                if not mname or mname in r["model_name"].lower()
            ]
            return self._send_json({"code": 0, "msg": "success", "data": out})

        # 6b. Plugin function list (CRITICAL: array expected by roleConfig.vue!)
        if api_path == "/models/provider/plugin/names":
            return self._send_json({"code": 0, "msg": "success", "data": PLUGINS_CATALOG})

        # 6c. Model provider list page (ProviderManagement.vue)
        if api_path == "/models/provider":
            mtype = (qs.get("modelType") or [""])[0].strip().upper()
            kw = (qs.get("name") or [""])[0].strip().lower()
            conn = _db()
            rows = conn.execute("SELECT * FROM providers ORDER BY sort ASC").fetchall()
            conn.close()
            plist = []
            for r in rows:
                if mtype and r["model_type"].upper() != mtype:
                    continue
                if kw and kw not in r["name"].lower() and kw not in r["provider_code"].lower():
                    continue
                plist.append({
                    "id": r["id"], "modelType": r["model_type"], "providerCode": r["provider_code"],
                    "name": r["name"], "fields": r["fields"], "sort": r["sort"],
                })
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(plist), "list": plist}})

        # 6d. Models list (ModelConfig.vue)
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
                    "id": r["id"], "modelType": r["model_type"], "modelCode": r["model_code"],
                    "modelName": r["model_name"], "provideCode": r["provide_code"],
                    "isDefault": r["is_default"], "isEnabled": r["is_enabled"],
                    "configJson": json.loads(r["config_json"] or "{}"),
                    "docLink": r["doc_link"], "remark": r["remark"], "sort": r["sort"],
                })
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(items), "list": items}})

        # 6e. Model provider field definitions
        m_prov = re.match(r"^/models/([^/]+)/provideTypes$", api_path)
        if m_prov:
            mtype = m_prov.group(1).upper()
            schemas = {
                "LLM": [
                    {"id": "p_openai", "modelType": "LLM", "providerCode": "openai", "name": "OpenAI-Compatible (Ptero AI / OpenRouter / NVIDIA NIM / Groq / OpenAI / vLLM)", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"temperature","label":"Temperature","type":"number"},{"key":"max_tokens","label":"Max Tokens","type":"number"}])},
                    {"id": "p_gemini", "modelType": "LLM", "providerCode": "gemini", "name": "Google Gemini [Gratis/Berbayar]", "fields": json.dumps([{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"}])},
                    {"id": "p_ollama", "modelType": "LLM", "providerCode": "ollama", "name": "Ollama [Offline]", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"}])},
                ],
                "TTS": [
                    {"id": "p_edge", "modelType": "TTS", "providerCode": "edge", "name": "Edge TTS [Gratis]", "fields": json.dumps([{"key":"voice","label":"ID Suara","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}])},
                    {"id": "p_elevenlabs", "modelType": "TTS", "providerCode": "elevenlabs", "name": "ElevenLabs Flash v2.5 [Free Tier/Berbayar]", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_id","label":"Model ID","type":"string"},{"key":"voice","label":"Voice ID","type":"string"}])},
                    {"id": "p_supertonic", "modelType": "TTS", "providerCode": "supertonic", "name": "Supertonic TTS [Gratis/Offline]", "fields": json.dumps([{"key":"api_url","label":"API URL","type":"string"},{"key":"voice","label":"ID Suara","type":"string"},{"key":"lang","label":"Bahasa (id/en)","type":"string"},{"key":"speed","label":"Kecepatan","type":"number"}])},
                    {"id": "p_openaitts", "modelType": "TTS", "providerCode": "openai", "name": "OpenAI TTS [Berbayar]", "fields": json.dumps([{"key":"api_url","label":"API URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model","label":"Model","type":"string"},{"key":"voice","label":"Suara","type":"string"}])},
                    {"id": "p_fishspeech", "modelType": "TTS", "providerCode": "fishspeech", "name": "Fish Speech Voice Clone [Gratis/Offline]", "fields": json.dumps([{"key":"api_url","label":"API URL","type":"string"},{"key":"reference_id","label":"Reference ID","type":"string"}])},
                ],
                "ASR": [
                    {"id": "p_groqasr", "modelType": "ASR", "providerCode": "openai", "name": "Groq Whisper / OpenAI Whisper", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_name","label":"Model","type":"string"},{"key":"language","label":"Kode Bahasa (id/en)","type":"string"}])},
                    {"id": "p_vosk", "modelType": "ASR", "providerCode": "vosk", "name": "Vosk ASR Lokal [Offline]", "fields": json.dumps([{"key":"model_path","label":"Path Model","type":"string"}])},
                    {"id": "p_sherpa", "modelType": "ASR", "providerCode": "sherpa_onnx_local", "name": "Sherpa-ONNX Lokal [Offline]", "fields": json.dumps([{"key":"model_dir","label":"Direktori Model","type":"string"}])},
                    {"id": "p_deepgram", "modelType": "ASR", "providerCode": "deepgram", "name": "Deepgram Nova-2 [Berbayar]", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_name","label":"Model","type":"string"},{"key":"language","label":"Kode Bahasa (id/en)","type":"string"}])},
                ],
                "VAD": [{"id": "p_silero", "modelType": "VAD", "providerCode": "silero", "name": "Silero VAD [Offline]", "fields": json.dumps([{"key":"threshold","label":"Threshold","type":"number"},{"key":"min_silence_duration_ms","label":"Min Silence (ms)","type":"number"}])}],
                "VLLM": [{"id": "p_vllm", "modelType": "VLLM", "providerCode": "openai", "name": "Gemini / Groq / OpenAI Vision", "fields": json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"}])}],
                "INTENT": [
                    {"id": "p_fc", "modelType": "Intent", "providerCode": "function_call", "name": "Function Call & UCIC RAG", "fields": json.dumps([])},
                    {"id": "p_ni", "modelType": "Intent", "providerCode": "nointent", "name": "Direct Chat / Tanpa Intent", "fields": json.dumps([])},
                ],
                "MEMORY": [
                    {"id": "p_mem", "modelType": "Memory", "providerCode": "mem_local_short", "name": "Memori Lokal Ringkas", "fields": json.dumps([])},
                    {"id": "p_mem0", "modelType": "Memory", "providerCode": "mem0ai", "name": "Mem0 Cloud Memory", "fields": json.dumps([{"key":"api_key","label":"API Key","type":"string"}])},
                    {"id": "p_nomem", "modelType": "Memory", "providerCode": "nomem", "name": "Tanpa Memori", "fields": json.dumps([])},
                ],
                "RAG": [{"id": "p_rag", "modelType": "RAG", "providerCode": "ucic_rag", "name": "UCIC Campus Hybrid RAG", "fields": json.dumps([{"key":"default_dataset","label":"Dataset Default","type":"string"},{"key":"custom_dir","label":"Direktori Dokumen","type":"string"}])}],
            }
            return self._send_json({"code": 0, "msg": "success", "data": schemas.get(mtype, schemas["LLM"])})

        # 6f. Voices for a specific TTS model: GET /models/{modelId}/voices
        m_mvoices = re.match(r"^/models/([^/]+)/voices$", api_path)
        if m_mvoices:
            tts_mid = m_mvoices.group(1)
            conn = _db()
            rows = conn.execute("SELECT * FROM voices WHERE tts_model_id = ? ORDER BY sort ASC", (tts_mid,)).fetchall()
            if not rows:
                rows = conn.execute("SELECT * FROM voices ORDER BY sort ASC").fetchall()
            conn.close()
            vlist = [
                {
                    "id": r["id"], "ttsModelId": r["tts_model_id"], "name": r["name"],
                    "ttsVoice": r["tts_voice"], "languages": r["languages"],
                    "voiceDemo": r["voice_demo"], "voice_demo": r["voice_demo"],
                    "remark": r["remark"], "isClone": False,
                }
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": vlist})

        # 6g. Model names dropdown: GET /models/names
        if api_path == "/models/names":
            mtype = (qs.get("modelType") or ["LLM"])[0]
            conn = _db()
            rows = conn.execute("SELECT id, model_name FROM models WHERE UPPER(model_type) = UPPER(?) AND is_enabled = 1 ORDER BY sort ASC", (mtype,)).fetchall()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": [{"id": r["id"], "modelName": r["model_name"]} for r in rows]})

        # 6h. Single model detail GET /models/{id}
        m_mod = re.match(r"^/models/([^/]+)$", api_path)
        if m_mod and m_mod.group(1) not in ("list", "names", "llm", "provider"):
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

        # 7. Voices / Voice Resource / Voice Clone
        if api_path == "/voiceResource/ttsPlatforms":
            return self._send_json({
                "code": 0, "msg": "success",
                "data": [
                    {"id": "TTS_ElevenLabsTTS", "modelName": "ElevenLabs Flash v2.5"},
                    {"id": "TTS_FishSpeech", "modelName": "Fish Speech Voice Clone"},
                    {"id": "TTS_GPTSoVITS", "modelName": "GPT-SoVITS V2"},
                ],
            })

        if api_path == "/voiceClone" or api_path.startswith("/voiceResource") or api_path == "/ttsVoice":
            tts_mid = (qs.get("ttsModelId") or [""])[0]
            conn = _db()
            if tts_mid:
                rows = conn.execute("SELECT * FROM voices WHERE tts_model_id = ? ORDER BY sort ASC", (tts_mid,)).fetchall()
            else:
                rows = conn.execute("SELECT * FROM voices ORDER BY sort ASC").fetchall()
            models_map = {r["id"]: r["model_name"] for r in conn.execute("SELECT id, model_name FROM models").fetchall()}
            conn.close()
            vlist = [
                {
                    "id": r["id"], "ttsModelId": r["tts_model_id"],
                    "modelName": models_map.get(r["tts_model_id"], r["tts_model_id"]),
                    "name": r["name"], "ttsVoice": r["tts_voice"], "voiceId": r["tts_voice"],
                    "languages": r["languages"], "voiceDemo": r["voice_demo"],
                    "remark": r["remark"], "trainStatus": 2, "userName": "Muhammad Arif Triyana",
                    "createdAt": "2026-12-06 08:00:00",
                }
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(vlist), "list": vlist}})

        # 8. Knowledge Base datasets, RAG models & documents
        if api_path == "/datasets/rag-models":
            conn = _db()
            rows = conn.execute("SELECT id, model_name FROM models WHERE UPPER(model_type) = 'RAG' AND is_enabled = 1").fetchall()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": [{"id": r["id"], "modelName": r["model_name"]} for r in rows]})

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
                    "description": r["description"], "ragModelId": r["rag_model_id"],
                    "documentCount": dcount, "status": r["status"], "createdAt": r["created_at"],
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

        # 9. Devices & Address Book
        m_dev = re.match(r"^/device/bind/([^/]+)$", api_path)
        if m_dev:
            aid = m_dev.group(1)
            conn = _db()
            rows = conn.execute("SELECT * FROM devices WHERE agent_id = ? ORDER BY created_at DESC", (aid,)).fetchall()
            conn.close()
            dlist = [
                {
                    "id": r["id"], "agentId": r["agent_id"], "macAddress": r["mac_address"],
                    "alias": r["alias"], "board": r["board"], "model": r["board"],
                    "appVersion": r["app_version"], "firmwareVersion": r["app_version"],
                    "autoUpdate": r["auto_update"], "otaSwitch": r["auto_update"] == 1,
                    "lastConnectedAt": r["last_connected_at"], "lastConversation": r["last_connected_at"],
                    "bindTime": r["created_at"], "deviceStatus": "offline",
                }
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": dlist})

        if api_path.startswith("/device/address-book/"):
            return self._send_json({"code": 0, "msg": "success", "data": []})

        # 10. Admin Users, Params, Dict, Server List, OTA, Replacement Words
        if api_path.startswith("/admin/users"):
            kw = (qs.get("mobile") or [""])[0].strip().lower()
            conn = _db()
            rows = conn.execute("SELECT id, username, mobile, display_name, super_admin, status, created_at FROM users").fetchall()
            dev_map = {r["user_id"]: r["cnt"] for r in conn.execute("SELECT user_id, COUNT(*) AS cnt FROM devices GROUP BY user_id").fetchall()}
            conn.close()
            ulist = []
            for r in rows:
                mob = r["mobile"] or f"{r['username']} ({r['display_name']})"
                if kw and kw not in mob.lower() and kw not in r["username"].lower():
                    continue
                ulist.append({
                    "userid": r["id"], "username": r["username"], "mobile": mob,
                    "realName": r["display_name"], "deviceCount": dev_map.get(r["id"], 0),
                    "superAdmin": r["super_admin"], "status": r["status"], "createDate": r["created_at"],
                })
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(ulist), "list": ulist}})

        if api_path == "/admin/params/page":
            kw = (qs.get("paramCode") or [""])[0].strip().lower()
            conn = _db()
            rows = conn.execute("SELECT * FROM params ORDER BY id ASC").fetchall()
            conn.close()
            plist = [
                {
                    "id": r["id"], "paramCode": r["param_code"], "paramValue": r["param_value"],
                    "valueType": r["value_type"], "remark": r["remark"],
                }
                for r in rows
                if not kw or kw in r["param_code"].lower() or kw in (r["remark"] or "").lower()
            ]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(plist), "list": plist}})

        if api_path == "/admin/server/server-list":
            return self._send_json({"code": 0, "msg": "success", "data": ["ws://localhost:8000/mrgreat/v1/"]})

        if api_path == "/admin/dict/type/page":
            conn = _db()
            rows = conn.execute("SELECT * FROM dict_types ORDER BY id ASC").fetchall()
            conn.close()
            dtlist = [{"id": r["id"], "dictType": r["dict_type"], "dictName": r["dict_name"], "remark": r["remark"]} for r in rows]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(dtlist), "list": dtlist}})

        if api_path == "/admin/dict/data/page":
            dtid = (qs.get("dictTypeId") or [""])[0]
            conn = _db()
            if dtid:
                rows = conn.execute("SELECT * FROM dict_data WHERE dict_type_id = ? ORDER BY sort ASC", (dtid,)).fetchall()
            else:
                rows = conn.execute("SELECT * FROM dict_data ORDER BY sort ASC").fetchall()
            conn.close()
            ddlist = [
                {"id": r["id"], "dictTypeId": r["dict_type_id"], "dictType": r["dict_type"], "dictLabel": r["dict_label"], "dictValue": r["dict_value"], "sort": r["sort"], "remark": r["remark"]}
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(ddlist), "list": ddlist}})

        m_dtype = re.match(r"^/admin/dict/data/type/([^/]+)$", api_path)
        if m_dtype:
            conn = _db()
            rows = conn.execute("SELECT * FROM dict_data WHERE dict_type = ? ORDER BY sort ASC", (m_dtype.group(1),)).fetchall()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": [{"name": r["dict_label"], "key": r["dict_value"], "dictLabel": r["dict_label"], "dictValue": r["dict_value"]} for r in rows]})

        if api_path == "/otaMag":
            conn = _db()
            rows = conn.execute("SELECT * FROM ota_packages ORDER BY create_date DESC").fetchall()
            conn.close()
            olist = [
                {
                    "id": r["id"], "firmwareName": r["firmware_name"], "type": r["type"],
                    "version": r["version"], "size": r["size"], "remark": r["remark"],
                    "firmwarePath": r["firmware_path"], "createDate": r["create_date"], "updateDate": r["update_date"],
                }
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(olist), "list": olist}})

        if api_path == "/correct-word/file/list":
            conn = _db()
            rows = conn.execute("SELECT * FROM replacement_words ORDER BY updated_at DESC").fetchall()
            conn.close()
            rlist = [
                {
                    "id": r["id"], "fileName": r["file_name"], "content": r["content"],
                    "wordCount": r["word_count"], "createdAt": r["created_at"], "updatedAt": r["updated_at"],
                }
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(rlist), "list": rlist}})

        if api_path == "/correct-word/file/select":
            conn = _db()
            rows = conn.execute("SELECT id, file_name FROM replacement_words ORDER BY updated_at DESC").fetchall()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": [{"id": r["id"], "fileName": r["file_name"]} for r in rows]})

        return self._send_json({"code": 0, "msg": "success", "data": {"total": 0, "list": []}})

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        api_path = self._strip_prefix(parsed.path)
        if api_path is None:
            return self._send_json({"code": 404, "msg": "Not Found"}, 404)

        ctype = self.headers.get("Content-Type", "")
        if "multipart/form-data" in ctype and re.match(r"^/datasets/[^/]+/documents", api_path):
            form = cgi.FieldStorage(fp=self.rfile, headers=self.headers, environ={"REQUEST_METHOD": "POST", "CONTENT_TYPE": ctype})
            uploaded = []
            for key in form.keys():
                item = form[key]
                items = item if isinstance(item, list) else [item]
                for fitem in items:
                    if getattr(fitem, "filename", None):
                        safe_name = os.path.basename(fitem.filename)
                        dest = os.path.join(KNOWLEDGE_DIR, safe_name)
                        with open(dest, "wb") as out_f:
                            out_f.write(fitem.file.read())
                        uploaded.append(safe_name)
            if _RAG:
                try:
                    _RAG.reload()
                except Exception:
                    pass
            return self._send_json({"code": 0, "msg": f"Berhasil mengunggah {len(uploaded)} berkas ke UCIC Campus RAG", "data": uploaded})

        body = self._read_json()

        # Silent token refresh
        if api_path == "/user/refresh":
            u = self._current_user()
            tok = uuid.uuid4().hex
            SESSIONS[tok] = u["id"]
            return self._send_json({"code": 0, "msg": "success", "data": {"token": tok, "expire": 86400, "clientHash": uuid.uuid4().hex}})

        # Login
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
                    "INSERT INTO users (id, username, mobile, password, display_name, super_admin, status, created_at) VALUES (?, ?, ?, ?, ?, 0, 1, ?)",
                    (uuid.uuid4().hex[:12], uname, uname, pwd, uname, _now_str()),
                )
                conn.commit()
            except sqlite3.IntegrityError:
                conn.close()
                return self._send_json({"code": 400, "msg": "Nama pengguna sudah terdaftar"})
            conn.close()
            return self._send_json({"code": 0, "msg": "Pendaftaran berhasil! Silakan masuk dengan akun Anda."})

        # Device status check POST /device/bind/{agentId}
        m_dstat = re.match(r"^/device/bind/([^/]+)$", api_path)
        if m_dstat:
            return self._send_json({"code": 0, "msg": "success", "data": json.dumps({"AA:BB:CC:DD:EE:01": {"isAlive": False}})})

        # Manual add ESP32 device
        if api_path == "/device/manual-add":
            did = f"dev_{uuid.uuid4().hex[:8]}"
            now = _now_str()
            conn = _db()
            conn.execute(
                "INSERT INTO devices (id, agent_id, user_id, mac_address, alias, board, app_version, auto_update, last_connected_at, created_at) VALUES (?, ?, '1', ?, ?, ?, ?, 1, ?, ?)",
                (did, body.get("agentId", "agent_ucic_01"), body.get("macAddress", "AA:BB:CC:DD:EE:99"), body.get("alias", "ESP32 Baru"), body.get("board", "ESP32-S3"), body.get("appVersion", "1.1.0"), now, now),
            )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Perangkat ESP32 berhasil ditambahkan", "data": {"id": did}})

        if api_path == "/device/unbind":
            conn = _db()
            conn.execute("DELETE FROM devices WHERE id = ? OR mac_address = ?", (body.get("deviceId", ""), body.get("deviceId", "")))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Perangkat berhasil dilepaskan"})

        # Add Model Config POST /models/{modelType}/{provideCode}
        m_addmod = re.match(r"^/models/([^/]+)/([^/]+)$", api_path)
        if m_addmod and m_addmod.group(1) != "provider":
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

        # Add System Param / Delete System Param
        if api_path == "/admin/params":
            pid = f"param_{uuid.uuid4().hex[:8]}"
            conn = _db()
            conn.execute("INSERT OR REPLACE INTO params (id, param_code, param_value, value_type, remark) VALUES (?, ?, ?, ?, ?)",
                         (pid, body.get("paramCode", ""), str(body.get("paramValue", "")), body.get("valueType", "string"), body.get("remark", "")))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Parameter berhasil ditambahkan"})

        if api_path == "/admin/params/delete":
            ids = body if isinstance(body, list) else body.get("ids", [])
            conn = _db()
            for pid in ids:
                conn.execute("DELETE FROM params WHERE id = ?", (pid,))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Parameter berhasil dihapus"})

        # Create Knowledge Base Dataset
        if api_path == "/datasets":
            did = f"kb_{uuid.uuid4().hex[:8]}"
            conn = _db()
            conn.execute(
                "INSERT INTO datasets (id, name, description, rag_model_id, status, created_at) VALUES (?, ?, ?, ?, 1, ?)",
                (did, body.get("name", "Basis Pengetahuan Baru"), body.get("description", ""), body.get("ragModelId", "RAG_UCICLocal"), _now_str()),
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
                """INSERT INTO agents (
                    id, user_id, agent_name, asr_model_id, vad_model_id, llm_model_id, slm_model_id,
                    vllm_model_id, tts_model_id, tts_voice_id, tts_language, mem_model_id, intent_model_id,
                    system_prompt, lang_code, language, device_count, last_connected_at, tags_json, functions_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, ?, ?, ?, ?)""",
                (aid, u["id"], name, "ASR_GroqWhisperASR", "VAD_SileroVAD", "LLM_PteroAILLM", "LLM_NvidiaNIMLLM",
                 "VLLM_GeminiVLLM", "TTS_EdgeTTS", "TTS_EdgeTTS_ID_01", "Bahasa Indonesia", "Memory_mem_local_short",
                 "Intent_function_call", "Kamu adalah asisten AI suara MrGreat dari Universitas Catur Insan Cendekia (UCIC).",
                 "id", "Bahasa Indonesia", _now_str(), json.dumps([{"id": "tag_new", "tagName": "UCIC"}]), json.dumps([]), _now_str()),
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

        # Live LLM + UCIC RAG Chat Verification Endpoint
        if api_path == "/test/llm-chat":
            mid = body.get("modelId") or "LLM_PteroAILLM"
            question = body.get("question") or "Siapa Rektor UCIC dan siapa pembuat MrGreat?"
            conn = _db()
            row = conn.execute("SELECT * FROM models WHERE id = ?", (mid,)).fetchone()
            conn.close()
            if not row:
                return self._send_json({"code": 404, "msg": "Model tidak ditemukan"})
            cfg = json.loads(row["config_json"] or "{}")
            rag_hits = _RAG.retrieve(question, top_k=3, min_score=0.1) if _RAG else []
            rag_ctx = "\n".join(f"- [{ch.title}] {ch.content}" for _, ch in rag_hits)
            sys_prompt = "Kamu adalah MrGreat, asisten AI suara resmi UCIC Cirebon. Jawab singkat dan akurat berdasarkan konteks."
            if rag_ctx:
                sys_prompt += "\n\n" + rag_ctx
            url = cfg.get("base_url", "").rstrip("/") + "/chat/completions"
            payload = json.dumps({
                "model": cfg.get("model_name"),
                "messages": [
                    {"role": "system", "content": sys_prompt},
                    {"role": "user", "content": question},
                ],
                "max_tokens": 200,
                "temperature": 0.4,
            }).encode("utf-8")
            req = urllib.request.Request(
                url, data=payload,
                headers={
                    "Authorization": f"Bearer {cfg.get('api_key', '')}",
                    "Content-Type": "application/json",
                    "User-Agent": "MrGreat-UCIC-Server/1.0",
                },
            )
            try:
                with urllib.request.urlopen(req, timeout=25) as r:
                    res = json.loads(r.read().decode("utf-8"))
                    answer = res["choices"][0]["message"].get("content", "")
                    return self._send_json({"code": 0, "msg": "success", "data": {"model": cfg.get("model_name"), "answer": answer, "ragUsed": bool(rag_ctx)}})
            except Exception as exc:
                return self._send_json({"code": 500, "msg": str(exc)})

        return self._send_json({"code": 0, "msg": "success", "data": {}})

    def do_PUT(self):
        parsed = urllib.parse.urlparse(self.path)
        api_path = self._strip_prefix(parsed.path)
        body = self._read_json()

        # Save Agent Tags PUT /agent/{agentId}/tags
        m_tags = re.match(r"^/agent/([^/]+)/tags$", api_path or "")
        if m_tags:
            aid = m_tags.group(1)
            tags = body if isinstance(body, list) else body.get("tags", [])
            conn = _db()
            conn.execute("UPDATE agents SET tags_json=? WHERE id=?", (json.dumps(tags), aid))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success"})

        # Update Agent Config PUT /agent/{agentId}
        m_agent = re.match(r"^/agent/([^/]+)$", api_path or "")
        if m_agent and m_agent.group(1) != "template":
            aid = m_agent.group(1)
            conn = _db()
            conn.execute(
                """UPDATE agents SET
                    agent_name=COALESCE(?,agent_name),
                    system_prompt=COALESCE(?,system_prompt),
                    summary_memory=COALESCE(?,summary_memory),
                    asr_model_id=COALESCE(?,asr_model_id),
                    vad_model_id=COALESCE(?,vad_model_id),
                    llm_model_id=COALESCE(?,llm_model_id),
                    slm_model_id=COALESCE(?,slm_model_id),
                    vllm_model_id=COALESCE(?,vllm_model_id),
                    tts_model_id=COALESCE(?,tts_model_id),
                    tts_voice_id=COALESCE(?,tts_voice_id),
                    tts_language=COALESCE(?,tts_language),
                    mem_model_id=COALESCE(?,mem_model_id),
                    intent_model_id=COALESCE(?,intent_model_id),
                    functions_json=COALESCE(?,functions_json),
                    context_providers_json=COALESCE(?,context_providers_json)
                   WHERE id=?""",
                (
                    body.get("agentName"), body.get("systemPrompt"), body.get("summaryMemory"),
                    body.get("asrModelId"), body.get("vadModelId"), body.get("llmModelId"),
                    body.get("slmModelId"), body.get("vllmModelId"), body.get("ttsModelId"),
                    body.get("ttsVoiceId"), body.get("ttsLanguage"), body.get("memModelId"),
                    body.get("intentModelId"),
                    json.dumps(body["functions"]) if "functions" in body else None,
                    json.dumps(body["contextProviders"]) if "contextProviders" in body else None,
                    aid,
                ),
            )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Konfigurasi agen berhasil disimpan"})

        # Edit Model Config PUT /models/{modelType}/{provideCode}/{id}
        m_edmod = re.match(r"^/models/([^/]+)/([^/]+)/([^/]+)$", api_path or "")
        if m_edmod:
            mid = m_edmod.group(3)
            conn = _db()
            conn.execute(
                "UPDATE models SET model_name=COALESCE(?,model_name), model_code=COALESCE(?,model_code), config_json=COALESCE(?,config_json), remark=COALESCE(?,remark), doc_link=COALESCE(?,doc_link) WHERE id=?",
                (body.get("modelName"), body.get("modelCode"), json.dumps(body["configJson"]) if "configJson" in body else None, body.get("remark"), body.get("docLink"), mid),
            )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Konfigurasi model berhasil disimpan"})

        # Update System Param (also used by FeatureManagement.vue!)
        if api_path == "/admin/params":
            conn = _db()
            pcode = body.get("paramCode")
            if pcode:
                conn.execute("UPDATE params SET param_value=?, remark=COALESCE(?,remark) WHERE param_code=?",
                             (str(body.get("paramValue", "")), body.get("remark"), pcode))
            elif body.get("id"):
                conn.execute("UPDATE params SET param_value=?, remark=COALESCE(?,remark) WHERE id=?",
                             (str(body.get("paramValue", "")), body.get("remark"), body["id"]))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Parameter berhasil diperbarui"})

        # Admin User Status Change PUT /admin/users/changeStatus/{status}
        m_ust = re.match(r"^/admin/users/changeStatus/(\d+)$", api_path or "")
        if m_ust:
            st = int(m_ust.group(1))
            uids = body if isinstance(body, list) else body.get("userIds", [])
            conn = _db()
            for uid in uids:
                conn.execute("UPDATE users SET status=? WHERE id=?", (st, str(uid)))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Status pengguna berhasil diperbarui"})

        # Reset User Password PUT /admin/users/{id}
        m_urpw = re.match(r"^/admin/users/([^/]+)$", api_path or "")
        if m_urpw:
            new_pw = "MrGreat@2026"
            conn = _db()
            conn.execute("UPDATE users SET password=? WHERE id=?", (new_pw, m_urpw.group(1)))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": {"password": new_pw}})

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
        api_path = self._strip_prefix(parsed.path) or ""
        conn = _db()
        m_agent = re.match(r"^/agent/([^/]+)$", api_path)
        if m_agent:
            conn.execute("DELETE FROM agents WHERE id=?", (m_agent.group(1),))
        m_mod = re.match(r"^/models/([^/]+)$", api_path)
        if m_mod:
            conn.execute("DELETE FROM models WHERE id=?", (m_mod.group(1),))
        m_usr = re.match(r"^/admin/users/([^/]+)$", api_path)
        if m_usr and m_usr.group(1) != "1":
            conn.execute("DELETE FROM users WHERE id=?", (m_usr.group(1),))
        m_kb = re.match(r"^/datasets/([^/]+)$", api_path)
        if m_kb and m_kb.group(1) != "kb_ucic_default":
            conn.execute("DELETE FROM datasets WHERE id=?", (m_kb.group(1),))
        conn.commit()
        conn.close()
        return self._send_json({"code": 0, "msg": "success"})


def main():
    _init_db()
    port = int(os.environ.get("MRGREAT_CONSOLE_PORT", "8002"))
    server = http.server.ThreadingHTTPServer(("0.0.0.0", port), MrGreatConsoleHandler)
    print("===========================================================")
    print(f" MrGreat Console Server aktif di: http://localhost:{port}")
    print(" Admin  : admin / Admin@123456")
    print(" User   : user  / User@123456")
    print("===========================================================")
    server.serve_forever()


if __name__ == "__main__":
    main()
