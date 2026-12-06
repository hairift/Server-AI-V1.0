"""
MrGreat Local Full-Stack Console & OTA Server (Mode Produksi Lokal Zero-Docker)
Pemegang Hak: Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

Menyajikan antarmuka web (manager-web/dist), endpoint OTA resmi ESP32 (/mrgreat/ota/),
seluruh REST API /mrgreat/* berbasis SQLite, mesin kloning suara lokal, dan UCIC Campus RAG
secara langsung di port 8002, serta menyinkronkan konfigurasi aktif ke data/.config.yaml
untuk server WebSocket suara ESP32 (app.py di port 8000).
"""

import cgi
import http.server
import json
import os
import random
import re
import shutil
import socket
import sqlite3
import sys
import time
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
PUBLIC_VOICES_DIR = os.path.join(MAIN_DIR, "manager-web", "public", "audio", "voices")
DIST_VOICES_DIR = os.path.join(DIST_DIR, "audio", "voices")
DATA_DIR = os.path.join(SERVER_DIR, "data")
KNOWLEDGE_DIR = os.path.join(DATA_DIR, "knowledge")
CLONE_DIR = os.path.join(DATA_DIR, "voice_clones")
OTA_DIR = os.path.join(DATA_DIR, "bin")
DB_PATH = os.path.join(DATA_DIR, "mrgreat_console.db")
LOCAL_CFG_PATH = os.path.join(DATA_DIR, ".config.yaml")

for _d in (DATA_DIR, KNOWLEDGE_DIR, CLONE_DIR, OTA_DIR, DIST_VOICES_DIR):
    os.makedirs(_d, exist_ok=True)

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
AUDIO_TOKENS = {}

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


def _detect_lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


def _load_local_secrets():
    """Muat API key lokal dari data/.config.yaml (diabaikan git) tanpa pernah menulis rahasia ke kode sumber."""
    if not yaml or not os.path.exists(LOCAL_CFG_PATH):
        return {}
    try:
        with open(LOCAL_CFG_PATH, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}
    except Exception:
        return {}


def _sync_agent_to_local_yaml():
    """Sinkronkan konfigurasi agen & model aktif dari SQLite ke data/.config.yaml agar server WebSocket ESP32 (app.py) sinkron."""
    if not yaml:
        return
    try:
        existing = _load_local_secrets()
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        agent = conn.execute("SELECT * FROM agents ORDER BY created_at ASC LIMIT 1").fetchone()
        models = {r["id"]: dict(r) for r in conn.execute("SELECT * FROM models").fetchall()}
        voices = {r["id"]: dict(r) for r in conn.execute("SELECT * FROM voices").fetchall()}
        ws_param = conn.execute("SELECT param_value FROM params WHERE param_code='server.websocket'").fetchone()
        conn.close()

        lan_ip = _detect_lan_ip()
        existing.setdefault("server", {})
        existing["server"]["ip"] = "0.0.0.0"
        existing["server"]["port"] = 8000
        existing["server"]["http_port"] = 8003
        existing["server"]["websocket"] = ws_param["param_value"] if ws_param else f"ws://{lan_ip}:8000/mrgreat/v1/"
        existing["server"]["vision_explain"] = f"http://{lan_ip}:8003/mcp/vision/explain"

        if agent:
            if agent["system_prompt"]:
                existing["prompt"] = agent["system_prompt"]
            sel = existing.setdefault("selected_module", {})
            for col, mod_key in [
                ("vad_model_id", "VAD"),
                ("asr_model_id", "ASR"),
                ("llm_model_id", "LLM"),
                ("vllm_model_id", "VLLM"),
                ("tts_model_id", "TTS"),
                ("mem_model_id", "Memory"),
                ("intent_model_id", "Intent"),
            ]:
                mid = agent[col]
                if mid and mid in models:
                    sel[mod_key] = models[mid]["model_code"]

            # Sinkronkan semua konfigurasi model aktif
            for mid, m in models.items():
                mtype = m["model_type"]
                mcode = m["model_code"]
                cfg = json.loads(m["config_json"] or "{}")
                if mtype in ("LLM", "ASR", "TTS", "VLLM", "VAD", "Memory", "Intent"):
                    section = existing.setdefault(mtype, {})
                    old = section.get(mcode) or {}
                    merged = {**old, **cfg}
                    # Jangan timpa API key lokal yang valid dengan string kosong
                    if old.get("api_key") and not cfg.get("api_key"):
                        merged["api_key"] = old["api_key"]
                    section[mcode] = merged

            # Terapkan suara TTS terpilih dari agen
            vid = agent["tts_voice_id"]
            tts_mid = agent["tts_model_id"]
            if vid and vid in voices and tts_mid in models:
                tcode = models[tts_mid]["model_code"]
                tts_cfg = existing.setdefault("TTS", {}).setdefault(tcode, {})
                vrow = voices[vid]
                if tcode == "FishSpeech":
                    tts_cfg["reference_id"] = vrow["tts_voice"]
                elif tcode == "GPT_SOVITS_V2":
                    tts_cfg["ref_audio_path"] = os.path.join("data", "voice_clones", f"{vrow['tts_voice']}_source.mp3")
                else:
                    tts_cfg["voice"] = vrow["tts_voice"]

        with open(LOCAL_CFG_PATH, "w", encoding="utf-8") as f:
            yaml.safe_dump(existing, f, allow_unicode=True, sort_keys=False)
    except Exception:
        pass


def _init_db():
    local_cfg = _load_local_secrets()
    llm_secrets = local_cfg.get("LLM", {}) or {}
    tts_secrets = local_cfg.get("TTS", {}) or {}
    asr_secrets = local_cfg.get("ASR", {}) or {}

    ptero_key = (llm_secrets.get("PteroAILLM") or {}).get("api_key", "")
    or_key = (llm_secrets.get("OpenRouterLLM") or llm_secrets.get("OpenRouterFree") or {}).get("api_key", "")
    nim_key = (llm_secrets.get("NvidiaNIMLLM") or {}).get("api_key", "")
    groq_key = (llm_secrets.get("GroqLLM") or {}).get("api_key", "")
    gemini_key = (llm_secrets.get("GeminiLLM") or {}).get("api_key", "")
    el_key = (tts_secrets.get("ElevenLabsTTS") or {}).get("api_key", "")
    groq_asr_key = (asr_secrets.get("GroqWhisperASR") or {}).get("api_key", groq_key)
    lan_ip = _detect_lan_ip()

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
        correct_word_ids_json TEXT DEFAULT '[]',
        created_at TEXT
    );
    CREATE TABLE IF NOT EXISTS chat_sessions (
        session_id TEXT PRIMARY KEY,
        agent_id TEXT NOT NULL,
        mac_address TEXT DEFAULT '',
        title TEXT DEFAULT '',
        created_at TEXT,
        updated_at TEXT
    );
    CREATE TABLE IF NOT EXISTS chat_messages (
        id TEXT PRIMARY KEY,
        agent_id TEXT NOT NULL,
        session_id TEXT NOT NULL,
        chat_type INTEGER NOT NULL,
        content TEXT NOT NULL,
        audio_id TEXT DEFAULT '',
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
        is_clone INTEGER DEFAULT 0,
        sort INTEGER DEFAULT 1
    );
    CREATE TABLE IF NOT EXISTS voice_clones (
        id TEXT PRIMARY KEY,
        user_id TEXT DEFAULT '1',
        model_id TEXT DEFAULT 'TTS_FishSpeech',
        voice_id TEXT NOT NULL,
        name TEXT NOT NULL,
        languages TEXT DEFAULT 'Bahasa Indonesia',
        has_voice INTEGER DEFAULT 0,
        train_status INTEGER DEFAULT 0,
        train_error TEXT DEFAULT '',
        ref_audio_path TEXT DEFAULT '',
        cloned_audio_path TEXT DEFAULT '',
        profile_json TEXT DEFAULT '{}',
        created_at TEXT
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
        mac_address TEXT UNIQUE NOT NULL,
        alias TEXT DEFAULT '',
        board TEXT DEFAULT 'ESP32',
        app_version TEXT DEFAULT '1.0.0',
        auto_update INTEGER DEFAULT 1,
        last_connected_at TEXT,
        created_at TEXT
    );
    CREATE TABLE IF NOT EXISTS address_book (
        id TEXT PRIMARY KEY,
        mac_address TEXT NOT NULL,
        target_mac TEXT NOT NULL,
        alias TEXT DEFAULT '',
        allow_call INTEGER DEFAULT 1,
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
        asr_model_id TEXT DEFAULT 'ASR_FasterWhisperLocal',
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

    # 1. Seed Admin & Regular User accounts
    cur.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO users (id, username, mobile, password, display_name, super_admin, status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            [
                ("1", "admin", "admin (Muhammad Arif Triyana)", "Admin@123456", "Muhammad Arif Triyana", 1, 1, _now_str()),
                ("2", "user", "user (Pengguna UCIC)", "User@123456", "Pengguna UCIC", 0, 1, _now_str()),
            ],
        )

    # 2. Seed Models — Gratis & Offline AKTIF (1), Berbayar NONAKTIF (0) kecuali ElevenLabs yang diminta untuk diuji!
    cur.execute("SELECT COUNT(*) FROM models")
    if cur.fetchone()[0] == 0:
        seed_models = [
            # LLM — Gratis & Offline (is_enabled = 1)
            ("LLM_PteroAILLM", "LLM", "PteroAILLM", "Ptero AI - Agnes 2.5 Flash [Gratis]", "openai", 1, 1,
             json.dumps({"type": "openai", "base_url": "https://ptero.pro/wp-json/mlp/v1", "model_name": "agnes-2.5-flash:agnes", "api_key": ptero_key, "temperature": 0.7, "max_tokens": 500}),
             "https://ptero.pro/", "Terverifikasi aktif: respons sangat cepat & gratis untuk ESP32", 1),
            ("LLM_PteroAgnes3", "LLM", "PteroAgnes3", "Ptero AI - Agnes 3.0 Flash [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://ptero.pro/wp-json/mlp/v1", "model_name": "agnes-3.0-flash:agnes", "api_key": ptero_key, "temperature": 0.7, "max_tokens": 500}),
             "https://ptero.pro/", "Model generasi terbaru Ptero AI (Gratis)", 2),
            ("LLM_PteroDeepSeek", "LLM", "PteroDeepSeek", "Ptero AI - DeepSeek v4.1 Flash [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://ptero.pro/wp-json/mlp/v1", "model_name": "deepseek-v4.1-flash-1017-free:kiraai", "api_key": ptero_key, "temperature": 0.7, "max_tokens": 500}),
             "https://ptero.pro/", "DeepSeek v4.1 Flash gratis via Ptero AI", 3),
            ("LLM_NvidiaNIMLLM", "LLM", "NvidiaNIMLLM", "NVIDIA NIM - Nemotron 3.5 Bolt [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://integrate.api.nvidia.com/v1", "model_name": "nvidia/nemotron-3.5-bolt-e4b", "api_key": nim_key, "temperature": 0.7, "max_tokens": 500}),
             "https://build.nvidia.com/", "Terverifikasi aktif: respons Bahasa Indonesia ringkas & latensi sangat rendah", 4),
            ("LLM_NvidiaNIMUltra", "LLM", "NvidiaNIMUltra", "NVIDIA NIM - Nemotron 3 Ultra [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://integrate.api.nvidia.com/v1", "model_name": "nvidia/nemotron-3-ultra-550b-a55b", "api_key": nim_key, "temperature": 0.7, "max_tokens": 500}),
             "https://build.nvidia.com/", "Model flagship NVIDIA NIM (Bahasa Indonesia sangat natural)", 5),
            ("LLM_OpenRouterFree", "LLM", "OpenRouterLLM", "OpenRouter - Free Models Router [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "openrouter/free", "api_key": or_key, "temperature": 0.7, "max_tokens": 500}),
             "https://openrouter.ai/models?max_price=0", "Router otomatis memilih model gratis aktif terbaik di OpenRouter", 6),
            ("LLM_OpenRouterNemotron", "LLM", "OpenRouterNemotron", "OpenRouter - NVIDIA Nemotron 3.5 Lightning [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "nvidia/nemotron-3.5-lightning:free", "api_key": or_key, "temperature": 0.7, "max_tokens": 500}),
             "https://openrouter.ai/", "Model Nemotron 3.5 Lightning gratis di OpenRouter", 7),
            ("LLM_OpenRouterGemma4", "LLM", "OpenRouterGemma4", "OpenRouter - Google Gemma 4 31B [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "google/gemma-4-31b-it:free", "api_key": or_key, "temperature": 0.7, "max_tokens": 500}),
             "https://openrouter.ai/", "Google Gemma 4 31B gratis di OpenRouter", 8),
            ("LLM_GroqLLM", "LLM", "GroqLLM", "Groq - Llama 3.3 70B Versatile [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://api.groq.com/openai/v1", "model_name": "llama-3.3-70b-versatile", "api_key": groq_key, "temperature": 0.7, "max_tokens": 500}),
             "https://console.groq.com/", "Inferensi LPU super cepat untuk latensi rendah", 9),
            ("LLM_GeminiLLM", "LLM", "GeminiLLM", "Google Gemini 2.0 Flash [Gratis/Berbayar]", "gemini", 0, 1,
             json.dumps({"type": "gemini", "model_name": "gemini-2.0-flash", "api_key": gemini_key}),
             "https://aistudio.google.com/", "Pemahaman Bahasa Indonesia sangat akurat", 10),
            ("LLM_OllamaLLM", "LLM", "OllamaLLM", "Ollama Lokal [Offline]", "ollama", 0, 1,
             json.dumps({"type": "ollama", "base_url": "http://127.0.0.1:11434", "model_name": "qwen2.5:7b"}),
             "https://ollama.com/", "Berjalan 100% offline di laptop/server lokal", 11),
            ("LLM_vLLM", "LLM", "vLLM", "vLLM Lokal [Offline]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "http://127.0.0.1:8000/v1", "model_name": "Qwen/Qwen2.5-7B-Instruct", "api_key": "vllm-local"}),
             "https://docs.vllm.ai/", "Server inferensi GPU lokal kecepatan tinggi", 12),
            ("LLM_LMStudioLLM", "LLM", "LMStudioLLM", "LM Studio Lokal [Offline]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "http://127.0.0.1:1234/v1", "model_name": "local-model", "api_key": "lm-studio"}),
             "https://lmstudio.ai/", "Server API lokal LM Studio", 13),
            # LLM — Berbayar (DINONAKTIFKAN sementara untuk fokus uji gratis, tetap ada di Model Config!)
            ("LLM_OpenRouterGPT4oMini", "LLM", "OpenRouterGPT4oMini", "OpenRouter - OpenAI GPT-4o-mini [Berbayar]", "openai", 0, 0,
             json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "openai/gpt-4o-mini", "api_key": or_key, "temperature": 0.7, "max_tokens": 500}),
             "https://openrouter.ai/", "Dinonaktifkan sementara (aktifkan di Pengaturan Model jika ingin uji berbayar)", 14),
            ("LLM_OpenRouterClaude", "LLM", "OpenRouterClaude", "OpenRouter - Claude 3.5 Sonnet [Berbayar]", "openai", 0, 0,
             json.dumps({"type": "openai", "base_url": "https://openrouter.ai/api/v1", "model_name": "anthropic/claude-3.5-sonnet", "api_key": or_key, "temperature": 0.7, "max_tokens": 500}),
             "https://openrouter.ai/", "Dinonaktifkan sementara (aktifkan di Pengaturan Model jika ingin uji berbayar)", 15),
            ("LLM_OpenAILLM", "LLM", "OpenAILLM", "OpenAI GPT-4o-mini [Berbayar]", "openai", 0, 0,
             json.dumps({"type": "openai", "base_url": "https://api.openai.com/v1", "model_name": "gpt-4o-mini", "api_key": "", "temperature": 0.7, "max_tokens": 500}),
             "https://platform.openai.com/", "Dinonaktifkan sementara (aktifkan di Pengaturan Model jika ingin uji berbayar)", 16),

            # ASR — Bahasa Indonesia & Inggris (Gratis/Offline aktif, Berbayar nonaktif)
            ("ASR_FasterWhisperLocal", "ASR", "FasterWhisperLocalASR", "Faster-Whisper Lokal (Indonesia/EN) [Gratis/Offline]", "faster_whisper_local", 1, 1,
             json.dumps({"type": "faster_whisper_local", "model_size": "base", "language": "id", "device": "cpu", "compute_type": "int8", "output_dir": "tmp/"}),
             "https://github.com/SYSTRAN/faster-whisper", "Terverifikasi aktif: transkripsi Bahasa Indonesia akurat 100% lokal tanpa API key", 1),
            ("ASR_GroqWhisperASR", "ASR", "GroqWhisperASR", "Groq Whisper Turbo (Indonesia/EN) [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://api.groq.com/openai/v1/audio/transcriptions", "api_key": groq_asr_key, "model_name": "whisper-large-v3-turbo", "language": "id", "output_dir": "tmp/"}),
             "https://console.groq.com/", "Speech-to-Text cloud super cepat untuk Bahasa Indonesia & Inggris", 2),
            ("ASR_VoskASR", "ASR", "VoskASR", "Vosk ASR Lokal [Offline]", "vosk", 0, 1,
             json.dumps({"type": "vosk", "model_path": "models/vosk-model-small-en-us-0.15", "output_dir": "tmp/"}),
             "https://alphacephei.com/vosk/models", "Pengenalan suara offline ringan", 3),
            ("ASR_SherpaLocalASR", "ASR", "SherpaLocalASR", "Sherpa-ONNX Lokal [Offline]", "sherpa_onnx_local", 0, 1,
             json.dumps({"type": "sherpa_onnx_local", "model_dir": "models/sherpa-onnx", "output_dir": "tmp/"}),
             "https://github.com/k2-fsa/sherpa-onnx", "Pengenalan suara offline multi-bahasa", 4),
            ("ASR_DeepgramASR", "ASR", "DeepgramASR", "Deepgram Nova-2 [Berbayar]", "deepgram", 0, 0,
             json.dumps({"type": "deepgram", "base_url": "https://api.deepgram.com/v1/listen", "api_key": "", "model_name": "nova-2", "language": "id", "output_dir": "tmp/"}),
             "https://deepgram.com/", "Dinonaktifkan sementara (berbayar)", 5),
            ("ASR_OpenAIASR", "ASR", "OpenAIASR", "OpenAI Whisper [Berbayar]", "openai", 0, 0,
             json.dumps({"type": "openai", "base_url": "https://api.openai.com/v1/audio/transcriptions", "api_key": "", "model_name": "whisper-1", "language": "id", "output_dir": "tmp/"}),
             "https://platform.openai.com/", "Dinonaktifkan sementara (berbayar)", 6),

            # TTS — HANYA 5 pilihan uji aktif (Edge, ElevenLabs, Supertonic, Fish Speech, GPT-SoVITS); OpenAI TTS dinonaktifkan!
            ("TTS_EdgeTTS", "TTS", "EdgeTTS", "Edge TTS [Gratis]", "edge", 1, 1,
             json.dumps({"type": "edge", "voice": "id-ID-GadisNeural", "output_dir": "tmp/"}),
             "https://github.com/rany2/edge-tts", "Terverifikasi aktif: suara Bahasa Indonesia & Inggris natural tanpa API key", 1),
            ("TTS_ElevenLabsTTS", "TTS", "ElevenLabsTTS", "ElevenLabs Flash v2.5 [Free Tier/Berbayar]", "elevenlabs", 0, 1,
             json.dumps({"type": "elevenlabs", "base_url": "https://api.elevenlabs.io/v1", "api_key": el_key, "model_id": "eleven_flash_v2_5", "voice": "pNInz6obpgDQGcFmaJgB", "output_dir": "tmp/"}),
             "https://elevenlabs.io/", "Terverifikasi aktif: 6 suara Free Tier + Putra & Rachel (Berbayar)", 2),
            ("TTS_SupertonicTTS", "TTS", "SupertonicTTS", "Supertonic TTS [Gratis/Offline]", "supertonic", 0, 1,
             json.dumps({"type": "supertonic", "api_url": "local", "voice": "F1", "lang": "id", "speed": 1.05, "steps": 5, "output_dir": "tmp/"}),
             "https://huggingface.co/Supertone/supertonic-3", "Terverifikasi aktif: ONNX lokal 100% offline dengan dukungan Bahasa Indonesia (F1/F2/M1/M2)", 3),
            ("TTS_FishSpeech", "TTS", "FishSpeech", "Fish Speech Voice Clone [Gratis/Offline]", "fishspeech", 0, 1,
             json.dumps({"type": "fishspeech", "api_url": "http://127.0.0.1:8080/v1/tts", "api_key": "fishspeech-local", "reference_id": "clone_prabowo", "output_dir": "tmp/"}),
             "https://github.com/fishaudio/fish-speech", "Aktif: mendukung Clone Suara Prabowo & unggahan kloning suara baru", 4),
            ("TTS_GPTSoVITS", "TTS", "GPT_SOVITS_V2", "GPT-SoVITS V2 Voice Clone [Gratis/Offline]", "gpt_sovits_v2", 0, 1,
             json.dumps({"type": "gpt_sovits_v2", "url": "http://127.0.0.1:9880/tts", "text_lang": "id", "prompt_lang": "id", "ref_audio_path": "data/voice_clones/clone_prabowo_source.mp3", "output_dir": "tmp/"}),
             "https://github.com/RVC-Boss/GPT-SoVITS", "Aktif: kloning suara ekspresif lokal gratis", 5),
            ("TTS_OpenAITTS", "TTS", "OpenAITTS", "OpenAI TTS-1 [Berbayar]", "openai", 0, 0,
             json.dumps({"type": "openai", "api_url": "https://api.openai.com/v1/audio/speech", "api_key": "", "model": "tts-1", "voice": "nova"}),
             "https://platform.openai.com/", "Dinonaktifkan sementara (berbayar)", 6),

            # VAD
            ("VAD_SileroVAD", "VAD", "SileroVAD", "Silero VAD [Offline]", "silero", 1, 1,
             json.dumps({"type": "silero", "threshold": 0.5, "min_silence_duration_ms": 600}), "", "Deteksi aktivitas suara lokal ultra-cepat", 1),

            # VLLM — Gratis aktif, OpenAI Vision berbayar dinonaktifkan
            ("VLLM_GeminiVLLM", "VLLM", "GeminiVLLM", "Google Gemini Vision [Gratis/Berbayar]", "openai", 1, 1,
             json.dumps({"type": "openai", "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/", "model_name": "gemini-2.0-flash", "api_key": gemini_key}),
             "https://aistudio.google.com/", "Analisis gambar ESP32-CAM dengan Gemini Vision (opsional)", 1),
            ("VLLM_GroqVLLM", "VLLM", "GroqVLLM", "Groq Llama 3.2 Vision [Gratis]", "openai", 0, 1,
             json.dumps({"type": "openai", "base_url": "https://api.groq.com/openai/v1", "model_name": "llama-3.2-11b-vision-preview", "api_key": groq_key}),
             "https://console.groq.com/", "Analisis gambar gratis via Groq (opsional)", 2),
            ("VLLM_OpenAIVLLM", "VLLM", "OpenAIVLLM", "OpenAI GPT-4o Vision [Berbayar]", "openai", 0, 0,
             json.dumps({"type": "openai", "base_url": "https://api.openai.com/v1", "model_name": "gpt-4o-mini", "api_key": ""}),
             "https://platform.openai.com/", "Dinonaktifkan sementara (berbayar)", 3),

            # Intent
            ("Intent_function_call", "Intent", "function_call", "Function Call & UCIC RAG [Aktif]", "function_call", 1, 1,
             json.dumps({"type": "function_call"}), "", "Mendukung RAG Kampus UCIC, Cuaca, Waktu, Musik, & MCP", 1),
            ("Intent_nointent", "Intent", "nointent", "Direct Chat / Tanpa Intent [Latensi Tercepat]", "nointent", 0, 1,
             json.dumps({"type": "nointent"}), "", "Langsung ke LLM tanpa pengecekan plugin", 2),

            # Memory — Gratis aktif, Mem0 Cloud berbayar dinonaktifkan!
            ("Memory_mem_local_short", "Memory", "mem_local_short", "Memori Lokal Ringkas [Gratis]", "mem_local_short", 1, 1,
             json.dumps({"type": "mem_local_short"}), "", "Ringkasan percakapan privat berlatensi rendah", 1),
            ("Memory_nomem", "Memory", "nomem", "Tanpa Memori [Latensi Tercepat]", "nomem", 0, 1,
             json.dumps({"type": "nomem"}), "", "Hemat token & waktu respons paling singkat", 2),
            ("Memory_mem0ai", "Memory", "mem0ai", "Mem0 AI Cloud Memory [Berbayar]", "mem0ai", 0, 0,
             json.dumps({"type": "mem0ai", "api_key": ""}), "https://mem0.ai/", "Dinonaktifkan sementara (berbayar)", 3),

            # RAG
            ("RAG_UCICLocal", "RAG", "UCICCampusRAG", "UCIC Campus Hybrid RAG [Offline/Default]", "ucic_rag", 1, 1,
             json.dumps({"default_dataset": "config/assets/ucic_dataset.json", "custom_dir": "data/knowledge"}), "", "Basis pengetahuan resmi UCIC + PDF/JSON/TXT/MD/DOCX (<10ms)", 1),
        ]
        cur.executemany(
            "INSERT INTO models (id, model_type, model_code, model_name, provide_code, is_default, is_enabled, config_json, doc_link, remark, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            seed_models,
        )

    # 3. Seed Voices — SEMUA preview audio ASLI (Edge, ElevenLabs + Putra, Supertonic ID, Clone Suara Prabowo!)
    cur.execute("SELECT COUNT(*) FROM voices")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO voices (id, tts_model_id, name, tts_voice, languages, voice_demo, remark, is_clone, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                # Edge TTS (5 real Edge MP3s)
                ("TTS_EdgeTTS_ID_01", "TTS_EdgeTTS", "Gadis (Indonesia) [Gratis]", "id-ID-GadisNeural", "Bahasa Indonesia", "/audio/voices/id-ID-GadisNeural.mp3", "Suara wanita natural Bahasa Indonesia", 0, 1),
                ("TTS_EdgeTTS_ID_02", "TTS_EdgeTTS", "Ardi (Indonesia) [Gratis]", "id-ID-ArdiNeural", "Bahasa Indonesia", "/audio/voices/id-ID-ArdiNeural.mp3", "Suara pria natural Bahasa Indonesia", 0, 2),
                ("TTS_EdgeTTS_EN_01", "TTS_EdgeTTS", "Jenny (English US) [Gratis]", "en-US-JennyNeural", "English", "/audio/voices/en-US-JennyNeural.mp3", "Natural US English female voice", 0, 3),
                ("TTS_EdgeTTS_EN_02", "TTS_EdgeTTS", "Guy (English US) [Gratis]", "en-US-GuyNeural", "English", "/audio/voices/en-US-GuyNeural.mp3", "Natural US English male voice", 0, 4),
                ("TTS_EdgeTTS_EN_03", "TTS_EdgeTTS", "Aria (English US) [Gratis]", "en-US-AriaNeural", "English", "/audio/voices/en-US-AriaNeural.mp3", "Expressive US English female voice", 0, 5),

                # ElevenLabs Flash v2.5 (6 Free Tier + Putra Indonesia [Berbayar] + Rachel [Berbayar])
                ("TTS_ElevenLabs_01", "TTS_ElevenLabsTTS", "Adam (ElevenLabs) [Free Tier]", "pNInz6obpgDQGcFmaJgB", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-adam.mp3", "ElevenLabs Flash v2.5 narator pria jernih (terverifikasi aktif)", 0, 1),
                ("TTS_ElevenLabs_02", "TTS_ElevenLabsTTS", "Sarah (ElevenLabs) [Free Tier]", "EXAVITQu4vr4xnSDxMaL", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-sarah.mp3", "ElevenLabs Flash v2.5 wanita hangat (terverifikasi aktif)", 0, 2),
                ("TTS_ElevenLabs_03", "TTS_ElevenLabsTTS", "Antoni (ElevenLabs) [Free Tier]", "ErXwobaYiN019PkySvjV", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-antoni.mp3", "ElevenLabs Flash v2.5 pria ramah (terverifikasi aktif)", 0, 3),
                ("TTS_ElevenLabs_04", "TTS_ElevenLabsTTS", "Charlie (ElevenLabs) [Free Tier]", "IKne3meq5aSn9XLyUdCD", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-charlie.mp3", "ElevenLabs Flash v2.5 pria kasual (terverifikasi aktif)", 0, 4),
                ("TTS_ElevenLabs_05", "TTS_ElevenLabsTTS", "George (ElevenLabs) [Free Tier]", "JBFqnCBsd6RMkjVDRZzb", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-george.mp3", "ElevenLabs Flash v2.5 profesional (terverifikasi aktif)", 0, 5),
                ("TTS_ElevenLabs_06", "TTS_ElevenLabsTTS", "Lily (ElevenLabs) [Free Tier]", "pFZP5JQG7iQjIQuC4Bku", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-lily.mp3", "ElevenLabs Flash v2.5 wanita ekspresif (terverifikasi aktif)", 0, 6),
                ("TTS_ElevenLabs_Putra", "TTS_ElevenLabsTTS", "Putra (ElevenLabs Indonesia) [Berbayar]", "RWiGLY9uXI70QL540WNd", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-putra.mp3", "Suara pria Indonesia populer ElevenLabs (membutuhkan paket ElevenLabs berbayar untuk API)", 0, 7),
                ("TTS_ElevenLabs_07", "TTS_ElevenLabsTTS", "Rachel (ElevenLabs Library) [Berbayar]", "21m00Tcm4TlvDq8ikWAM", "Bahasa Indonesia, English", "/audio/voices/elevenlabs-sarah.mp3", "Memerlukan paket ElevenLabs berbayar (Starter/Creator)", 0, 8),

                # Supertonic TTS — 4 REAL Indonesian Supertonic ONNX previews!
                ("TTS_Supertonic_F1", "TTS_SupertonicTTS", "Supertonic F1 (Wanita ID/EN) [Gratis/Offline]", "F1", "Bahasa Indonesia, English", "/audio/voices/supertonic-f1.mp3", "Suara wanita asli Supertonic ONNX lokal Bahasa Indonesia", 0, 1),
                ("TTS_Supertonic_F2", "TTS_SupertonicTTS", "Supertonic F2 (Wanita ID/EN) [Gratis/Offline]", "F2", "Bahasa Indonesia, English", "/audio/voices/supertonic-f2.mp3", "Suara wanita 2 asli Supertonic ONNX lokal Bahasa Indonesia", 0, 2),
                ("TTS_Supertonic_M1", "TTS_SupertonicTTS", "Supertonic M1 (Pria ID/EN) [Gratis/Offline]", "M1", "Bahasa Indonesia, English", "/audio/voices/supertonic-m1.mp3", "Suara pria asli Supertonic ONNX lokal Bahasa Indonesia", 0, 3),
                ("TTS_Supertonic_M2", "TTS_SupertonicTTS", "Supertonic M2 (Pria ID/EN) [Gratis/Offline]", "M2", "Bahasa Indonesia, English", "/audio/voices/supertonic-m2.mp3", "Suara pria 2 asli Supertonic ONNX lokal Bahasa Indonesia", 0, 4),

                # Fish Speech & GPT-SoVITS Voice Clones — Clone Suara Prabowo (REAL preview!)
                ("TTS_Fish_Prabowo", "TTS_FishSpeech", "Clone Suara Prabowo (Ardi Base) [Offline]", "clone_prabowo", "Bahasa Indonesia", "/audio/voices/clone-prabowo.mp3", "Hasil kloning suara Prabowo berbasis suara Ardi Indonesia", 1, 1),
                ("TTS_SoVITS_Prabowo", "TTS_GPTSoVITS", "Clone Suara Prabowo (Ardi Base) [Offline]", "clone_prabowo", "Bahasa Indonesia", "/audio/voices/clone-prabowo.mp3", "Hasil kloning suara Prabowo untuk GPT-SoVITS V2", 1, 1),

                # OpenAI TTS (disimpan, TTS modelnya dinonaktifkan sementara)
                ("TTS_OpenAI_01", "TTS_OpenAITTS", "Nova (OpenAI TTS-1) [Berbayar]", "nova", "Bahasa Indonesia, English", "/audio/voices/en-US-JennyNeural.mp3", "OpenAI TTS-1 natural", 0, 1),
            ],
        )

    # 4. Seed Voice Clones — Clone Suara Prabowo (terlatih & siap putar) + 1 slot kosong siap unggah baru!
    cur.execute("SELECT COUNT(*) FROM voice_clones")
    if cur.fetchone()[0] == 0:
        now = _now_str()
        prabowo_src = os.path.join(CLONE_DIR, "clone_prabowo_source.mp3")
        prabowo_out = os.path.join(CLONE_DIR, "clone_prabowo_cloned.mp3")
        prabowo_prof = os.path.join(CLONE_DIR, "clone_prabowo.json")
        prof_str = open(prabowo_prof, "r", encoding="utf-8").read() if os.path.exists(prabowo_prof) else "{}"
        has_prabowo = 1 if os.path.exists(prabowo_out) else 0
        cur.executemany(
            "INSERT INTO voice_clones (id, user_id, model_id, voice_id, name, languages, has_voice, train_status, ref_audio_path, cloned_audio_path, profile_json, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                ("vc_prabowo_01", "1", "TTS_FishSpeech", "clone_prabowo", "Clone Suara Prabowo", "Bahasa Indonesia", has_prabowo, 2 if has_prabowo else 0, prabowo_src, prabowo_out, prof_str, now),
                ("vc_slot_02", "1", "TTS_FishSpeech", "clone_custom_01", "Slot Kloning Suara Baru (Unggah Audio)", "Bahasa Indonesia", 0, 0, "", "", "{}", now),
            ],
        )

    # 5. Seed 1 Clean Default Agent (ZERO fake chat history, ZERO fake devices!)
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
                device_count, last_connected_at, tags_json, functions_json, context_providers_json, correct_word_ids_json, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                "agent_ucic_01", "1", "MrGreat - Asisten Kampus UCIC",
                "ASR_FasterWhisperLocal", "VAD_SileroVAD", "LLM_PteroAILLM", "LLM_NvidiaNIMLLM",
                "VLLM_GeminiVLLM", "TTS_EdgeTTS", "TTS_EdgeTTS_ID_01", "Bahasa Indonesia",
                "Memory_mem_local_short", "Intent_function_call",
                "Kamu adalah MrGreat, asisten AI suara resmi Universitas Catur Insan Cendekia (UCIC) Cirebon yang dikembangkan oleh Muhammad Arif Triyana (Teknik Informatika UCIC). Jawab singkat, ramah, akurat, dan bebas halusinasi berdasarkan RAG Kampus UCIC.",
                "", "id", "Bahasa Indonesia", 2, 0, "",
                json.dumps([{"id": "tag_1", "tagName": "RAG UCIC"}, {"id": "tag_2", "tagName": "ESP32"}]),
                json.dumps(default_funcs),
                json.dumps([]),
                json.dumps([]),
                now,
            ),
        )

    # 6. Seed ONLY Real UCIC Default Knowledge Base (zero fake sample card)
    cur.execute("SELECT COUNT(*) FROM datasets")
    if cur.fetchone()[0] == 0:
        cur.execute(
            "INSERT INTO datasets (id, name, description, rag_model_id, status, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            ("kb_ucic_default", "Basis Pengetahuan Resmi Kampus UCIC (Default)", "Dataset ucic_dataset.json bawaan + berkas unggahan Anda di data/knowledge/ (.pdf, .json, .txt, .md, .docx).", "RAG_UCICLocal", 1, _now_str()),
        )

    # 7. Seed Real System Parameters (dengan IP LAN asli!)
    cur.execute("SELECT COUNT(*) FROM params")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO params (id, param_code, param_value, value_type, remark) VALUES (?, ?, ?, ?, ?)",
            [
                ("param_1", "server.websocket", f"ws://{lan_ip}:8000/mrgreat/v1/", "string", "Alamat WebSocket MrGreat Server untuk perangkat ESP32"),
                ("param_2", "server.ota", f"http://{lan_ip}:8002/mrgreat/ota/", "string", "Alamat OTA firmware ESP32"),
                ("param_3", "server.name", "MrGreat Server - UCIC AI Platform", "string", "Nama sistem konsol manajemen"),
                ("param_4", "server.allow_user_register", "true", "boolean", "Izinkan pendaftaran akun pengguna baru"),
                ("param_5", "system.web.menu", json.dumps(DEFAULT_WEB_MENU), "json", "Konfigurasi fitur antarmuka web MrGreat"),
                ("param_6", "rag.default_dataset", "config/assets/ucic_dataset.json", "string", "Berkas dataset kampus UCIC bawaan"),
            ],
        )

    # 8. Seed Real Dictionary Types & Data (termasuk bread-compact-esp32)
    cur.execute("SELECT COUNT(*) FROM dict_types")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO dict_types (id, dict_type, dict_name, remark) VALUES (?, ?, ?, ?)",
            [
                ("dt_firmware", "FIRMWARE_TYPE", "Tipe Board Hardware ESP32", "Daftar papan mikrokontroler ESP32 yang didukung"),
                ("dt_lang", "INTERACTION_LANG", "Bahasa Interaksi", "Bahasa percakapan suara MrGreat"),
            ],
        )
        cur.executemany(
            "INSERT INTO dict_data (id, dict_type_id, dict_type, dict_label, dict_value, sort, remark) VALUES (?, ?, ?, ?, ?, ?, ?)",
            [
                ("dd_1", "dt_firmware", "FIRMWARE_TYPE", "ESP32 DevKit Breadboard (MAX98357A + INMP441)", "bread-compact-esp32", 1, "ESP32 biasa (Pin Speaker 33/14/27, Mic 25/26/32)"),
                ("dd_2", "dt_firmware", "FIRMWARE_TYPE", "ESP32-S3 DevKit", "bread-compact-wifi", 2, "ESP32-S3 Wi-Fi"),
                ("dd_3", "dt_lang", "INTERACTION_LANG", "Bahasa Indonesia", "id", 1, "Bahasa utama UCIC"),
                ("dd_4", "dt_lang", "INTERACTION_LANG", "English", "en", 2, "Bahasa Inggris"),
            ],
        )

    # 9. Seed Real Model Providers
    cur.execute("SELECT COUNT(*) FROM providers")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO providers (id, model_type, provider_code, name, fields, sort) VALUES (?, ?, ?, ?, ?, ?)",
            [
                ("prov_llm_openai", "LLM", "openai", "OpenAI-Compatible (Ptero AI / NVIDIA NIM / OpenRouter / Groq / OpenAI)", json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"}]), 1),
                ("prov_llm_gemini", "LLM", "gemini", "Google Gemini", json.dumps([{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"}]), 2),
                ("prov_llm_ollama", "LLM", "ollama", "Ollama Lokal [Offline]", json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"}]), 3),
                ("prov_asr_fw", "ASR", "faster_whisper_local", "Faster-Whisper Lokal (Indonesia/EN) [Offline]", json.dumps([{"key":"model_size","label":"Ukuran Model (tiny/base/small)","type":"string"},{"key":"language","label":"Kode Bahasa (id/en)","type":"string"}]), 4),
                ("prov_asr_openai", "ASR", "openai", "Groq Whisper / OpenAI Whisper", json.dumps([{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_name","label":"Model","type":"string"},{"key":"language","label":"Bahasa","type":"string"}]), 5),
                ("prov_asr_vosk", "ASR", "vosk", "Vosk ASR Lokal [Offline]", json.dumps([{"key":"model_path","label":"Path Model","type":"string"}]), 6),
                ("prov_tts_edge", "TTS", "edge", "Microsoft Edge TTS [Gratis]", json.dumps([{"key":"voice","label":"ID Suara","type":"string"}]), 7),
                ("prov_tts_eleven", "TTS", "elevenlabs", "ElevenLabs Flash v2.5 [Free Tier/Berbayar]", json.dumps([{"key":"api_key","label":"API Key","type":"string"},{"key":"model_id","label":"Model ID","type":"string"},{"key":"voice","label":"Voice ID","type":"string"}]), 8),
                ("prov_tts_super", "TTS", "supertonic", "Supertonic TTS ONNX Lokal [Gratis/Offline]", json.dumps([{"key":"api_url","label":"Mode (local / HTTP URL)","type":"string"},{"key":"voice","label":"Gaya Suara (F1-F5 / M1-M5)","type":"string"},{"key":"lang","label":"Bahasa (id/en)","type":"string"}]), 9),
                ("prov_tts_fish", "TTS", "fishspeech", "Fish Speech Voice Clone [Gratis/Offline]", json.dumps([{"key":"api_url","label":"API URL","type":"string"},{"key":"reference_id","label":"ID Kloning","type":"string"}]), 10),
                ("prov_tts_sovits", "TTS", "gpt_sovits_v2", "GPT-SoVITS V2 Voice Clone [Gratis/Offline]", json.dumps([{"key":"url","label":"API URL","type":"string"},{"key":"ref_audio_path","label":"Audio Referensi","type":"string"}]), 11),
            ],
        )

    # 10. Seed ONLY 1 Real Template (tidak ada sample Sela/Riri/OTA/Replacement Word palsu agar siap uji nyata!)
    cur.execute("SELECT COUNT(*) FROM agent_templates")
    if cur.fetchone()[0] == 0:
        cur.execute(
            "INSERT INTO agent_templates (id, agent_name, system_prompt, asr_model_id, vad_model_id, llm_model_id, vllm_model_id, tts_model_id, tts_voice_id, mem_model_id, intent_model_id, lang_code, language, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            ("tpl_ucic_01", "MrGreat - Asisten Kampus UCIC", "Kamu adalah MrGreat, asisten AI suara resmi Universitas Catur Insan Cendekia (UCIC) Cirebon yang dikembangkan oleh Muhammad Arif Triyana (Teknik Informatika UCIC). Jawab singkat, ramah, akurat, dan bebas halusinasi berdasarkan RAG Kampus UCIC.", "ASR_FasterWhisperLocal", "VAD_SileroVAD", "LLM_PteroAILLM", "VLLM_GeminiVLLM", "TTS_EdgeTTS", "TTS_EdgeTTS_ID_01", "Memory_mem_local_short", "Intent_function_call", "id", "Bahasa Indonesia", 1),
        )

    conn.commit()
    conn.close()
    _sync_agent_to_local_yaml()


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
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, Accept-Language, Device-Id, Client-Id")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_audio_file(self, fpath):
        if not fpath or not os.path.exists(fpath):
            return self._send_json({"code": 404, "msg": "Berkas audio tidak ditemukan"}, 404)
        with open(fpath, "rb") as f:
            data = f.read()
        ext = os.path.splitext(fpath)[1].lower()
        ctype = "audio/wav" if ext == ".wav" else "audio/mpeg"
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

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

    def _handle_esp32_ota(self, body_dict=None):
        """Endpoint OTA Resmi ESP32 — otomatis mendaftarkan ESP32 nyata & mengarahkan ke WebSocket lokal."""
        mac = (self.headers.get("Device-Id") or self.headers.get("device-id") or "").strip().upper()
        info = body_dict or {}
        board_info = info.get("board") or {}
        board_name = board_info.get("type") or board_info.get("name") or "bread-compact-esp32"
        app_info = info.get("application") or {}
        app_ver = app_info.get("version") or "1.0.0"

        conn = _db()
        ws_row = conn.execute("SELECT param_value FROM params WHERE param_code='server.websocket'").fetchone()
        ws_url = ws_row["param_value"] if ws_row else f"ws://{_detect_lan_ip()}:8000/mrgreat/v1/"
        if mac:
            agent = conn.execute("SELECT id FROM agents ORDER BY created_at ASC LIMIT 1").fetchone()
            aid = agent["id"] if agent else "agent_ucic_01"
            now = _now_str()
            existing = conn.execute("SELECT id FROM devices WHERE mac_address = ?", (mac,)).fetchone()
            if existing:
                conn.execute(
                    "UPDATE devices SET board=?, app_version=?, last_connected_at=? WHERE mac_address=?",
                    (str(board_name), str(app_ver), now, mac),
                )
            else:
                conn.execute(
                    "INSERT INTO devices (id, agent_id, user_id, mac_address, alias, board, app_version, auto_update, last_connected_at, created_at) VALUES (?, ?, '1', ?, ?, ?, ?, 1, ?, ?)",
                    (f"dev_{uuid.uuid4().hex[:8]}", aid, mac, f"ESP32 ({mac[-5:]})", str(board_name), str(app_ver), now, now),
                )
            conn.execute("UPDATE agents SET last_connected_at=? WHERE id=?", (now, aid))
            conn.commit()
        conn.close()

        return self._send_json({
            "server_time": {
                "timestamp": int(time.time() * 1000),
                "timezone_offset": 420,
            },
            "firmware": {
                "version": str(app_ver),
                "url": "",
            },
            "websocket": {
                "url": ws_url,
                "token": "",
            },
        })

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization, Accept-Language, Device-Id, Client-Id")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS")
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        api_path = self._strip_prefix(parsed.path)
        qs = urllib.parse.parse_qs(parsed.query)

        if api_path is None:
            return super().do_GET()

        # 0. ESP32 OTA Check (GET)
        if api_path in ("/ota", "/ota/"):
            return self._handle_esp32_ota()

        # 0b. Stream Voice Clone Audio: GET /voiceClone/play/{audioId}
        m_vplay = re.match(r"^/voiceClone/play/([^/]+)$", api_path)
        if m_vplay:
            fpath = AUDIO_TOKENS.get(m_vplay.group(1))
            if not fpath:
                # Fallback jika audioId adalah clone id langsung
                conn = _db()
                row = conn.execute("SELECT cloned_audio_path, ref_audio_path FROM voice_clones WHERE id=?", (m_vplay.group(1),)).fetchone()
                conn.close()
                if row:
                    fpath = row["cloned_audio_path"] or row["ref_audio_path"]
            return self._send_audio_file(fpath)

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
            dev_counts = {d["agent_id"]: d["cnt"] for d in conn.execute("SELECT agent_id, COUNT(*) AS cnt FROM devices GROUP BY agent_id").fetchall()}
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
                    "deviceCount": dev_counts.get(r["id"], 0),
                    "lastConnectedAt": r["last_connected_at"] or "",
                    "tags": json.loads(r["tags_json"] or "[]"),
                })
            return self._send_json({"code": 0, "msg": "success", "data": out})

        # 4b. Agent templates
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

        # 4c. REAL Chat History per Agent (ZERO fake demo data — cascade deleted when agent is removed!)
        m_tags = re.match(r"^/agent/([^/]+)/tags$", api_path)
        if m_tags:
            conn = _db()
            r = conn.execute("SELECT tags_json FROM agents WHERE id = ?", (m_tags.group(1),)).fetchone()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": json.loads(r["tags_json"] or "[]") if r else []})

        if re.match(r"^/agent/([^/]+)/snapshots", api_path):
            return self._send_json({"code": 0, "msg": "success", "data": {"total": 0, "list": []}})

        m_sess = re.match(r"^/agent/([^/]+)/sessions$", api_path)
        if m_sess:
            aid = m_sess.group(1)
            conn = _db()
            agent_exists = conn.execute("SELECT 1 FROM agents WHERE id = ?", (aid,)).fetchone()
            if not agent_exists:
                conn.close()
                return self._send_json({"code": 0, "msg": "success", "data": {"total": 0, "list": []}})
            rows = conn.execute(
                """SELECT s.session_id, s.mac_address, s.title, s.created_at,
                          (SELECT COUNT(*) FROM chat_messages m WHERE m.session_id = s.session_id AND m.agent_id = s.agent_id) AS cnt
                   FROM chat_sessions s WHERE s.agent_id = ? ORDER BY s.updated_at DESC""",
                (aid,),
            ).fetchall()
            conn.close()
            slist = [
                {
                    "sessionId": r["session_id"],
                    "macAddress": r["mac_address"],
                    "title": r["title"] or r["created_at"],
                    "createdAt": r["created_at"],
                    "chatCount": r["cnt"],
                }
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(slist), "list": slist}})

        m_hist = re.match(r"^/agent/([^/]+)/chat-history/([^/]+)$", api_path)
        if m_hist:
            aid, sid = m_hist.group(1), m_hist.group(2)
            conn = _db()
            rows = conn.execute(
                "SELECT id, chat_type, content, audio_id, created_at FROM chat_messages WHERE agent_id = ? AND session_id = ? ORDER BY created_at ASC",
                (aid, sid),
            ).fetchall()
            conn.close()
            mlist = [
                {"id": r["id"], "chatType": r["chat_type"], "content": r["content"], "audioId": r["audio_id"], "createdAt": r["created_at"]}
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": mlist})

        if re.match(r"^/agent/mcp/address/([^/]+)$", api_path):
            return self._send_json({"code": 0, "msg": "success", "data": f"ws://{_detect_lan_ip()}:8004/mcp_endpoint/call/?token=mrgreat-ucic-local"})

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
                    "correctWordFileIds": json.loads(r["correct_word_ids_json"] or "[]"),
                },
            })

        # 6. Models: LLM names (hanya yang is_enabled = 1!)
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

        if api_path == "/models/provider/plugin/names":
            return self._send_json({"code": 0, "msg": "success", "data": PLUGINS_CATALOG})

        if api_path == "/models/provider":
            mtype = (qs.get("modelType") or [""])[0].strip().upper()
            kw = (qs.get("name") or [""])[0].strip().lower()
            conn = _db()
            rows = conn.execute("SELECT * FROM providers ORDER BY sort ASC").fetchall()
            conn.close()
            plist = [
                {"id": r["id"], "modelType": r["model_type"], "providerCode": r["provider_code"], "name": r["name"], "fields": r["fields"], "sort": r["sort"]}
                for r in rows
                if (not mtype or r["model_type"].upper() == mtype) and (not kw or kw in r["name"].lower() or kw in r["provider_code"].lower())
            ]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(plist), "list": plist}})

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

        m_prov = re.match(r"^/models/([^/]+)/provideTypes$", api_path)
        if m_prov:
            mtype = m_prov.group(1).upper()
            conn = _db()
            rows = conn.execute("SELECT * FROM providers WHERE UPPER(model_type) = ? ORDER BY sort ASC", (mtype,)).fetchall()
            conn.close()
            if rows:
                return self._send_json({"code": 0, "msg": "success", "data": [
                    {"id": r["id"], "modelType": r["model_type"], "providerCode": r["provider_code"], "name": r["name"], "fields": r["fields"]}
                    for r in rows
                ]})
            return self._send_json({"code": 0, "msg": "success", "data": [{"id": f"p_{mtype}", "modelType": mtype, "providerCode": "openai", "name": f"Default {mtype}", "fields": "[]"}]})

        m_mvoices = re.match(r"^/models/([^/]+)/voices$", api_path)
        if m_mvoices:
            tts_mid = m_mvoices.group(1)
            conn = _db()
            rows = conn.execute("SELECT * FROM voices WHERE tts_model_id = ? ORDER BY sort ASC", (tts_mid,)).fetchall()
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

        if api_path == "/models/names":
            mtype = (qs.get("modelType") or ["LLM"])[0]
            conn = _db()
            rows = conn.execute("SELECT id, model_name FROM models WHERE UPPER(model_type) = UPPER(?) AND is_enabled = 1 ORDER BY sort ASC", (mtype,)).fetchall()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": [{"id": r["id"], "modelName": r["model_name"]} for r in rows]})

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

        # 7. Voice Cloning & Voice Resources (with REAL hasVoice + playable audio!)
        if api_path == "/voiceResource/ttsPlatforms":
            return self._send_json({
                "code": 0, "msg": "success",
                "data": [
                    {"id": "TTS_FishSpeech", "modelName": "Fish Speech Voice Clone [Gratis/Offline]"},
                    {"id": "TTS_GPTSoVITS", "modelName": "GPT-SoVITS V2 Voice Clone [Gratis/Offline]"},
                    {"id": "TTS_ElevenLabsTTS", "modelName": "ElevenLabs Flash v2.5"},
                ],
            })

        if api_path in ("/voiceClone", "/voiceResource"):
            kw = (qs.get("name") or [""])[0].strip().lower()
            conn = _db()
            rows = conn.execute("SELECT * FROM voice_clones ORDER BY created_at DESC").fetchall()
            models_map = {r["id"]: r["model_name"] for r in conn.execute("SELECT id, model_name FROM models").fetchall()}
            conn.close()
            vlist = []
            for r in rows:
                if kw and kw not in r["name"].lower() and kw not in r["voice_id"].lower():
                    continue
                vlist.append({
                    "id": r["id"], "modelId": r["model_id"],
                    "modelName": models_map.get(r["model_id"], r["model_id"]),
                    "voiceId": r["voice_id"], "name": r["name"],
                    "languages": r["languages"], "hasVoice": bool(r["has_voice"]),
                    "trainStatus": r["train_status"], "trainError": r["train_error"],
                    "userName": "Muhammad Arif Triyana", "createdAt": r["created_at"],
                })
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(vlist), "list": vlist}})

        if api_path == "/ttsVoice":
            tts_mid = (qs.get("ttsModelId") or [""])[0]
            conn = _db()
            rows = conn.execute("SELECT * FROM voices WHERE tts_model_id = ? ORDER BY sort ASC", (tts_mid,)).fetchall() if tts_mid else conn.execute("SELECT * FROM voices ORDER BY sort ASC").fetchall()
            conn.close()
            vlist = [
                {"id": r["id"], "ttsModelId": r["tts_model_id"], "name": r["name"], "ttsVoice": r["tts_voice"], "languages": r["languages"], "voiceDemo": r["voice_demo"], "remark": r["remark"]}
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
            kw = (qs.get("name") or [""])[0].strip().lower()
            conn = _db()
            rows = conn.execute("SELECT * FROM datasets ORDER BY created_at DESC").fetchall()
            conn.close()
            ucic_count = len(_RAG.chunks) if _RAG else 0
            custom_files = [f for f in os.listdir(KNOWLEDGE_DIR) if os.path.isfile(os.path.join(KNOWLEDGE_DIR, f))]
            dlist = []
            for r in rows:
                if kw and kw not in r["name"].lower():
                    continue
                dcount = (1 + len(custom_files)) if r["id"] == "kb_ucic_default" else len(custom_files)
                dlist.append({
                    "id": r["id"], "datasetId": r["id"], "name": r["name"],
                    "description": r["description"], "ragModelId": r["rag_model_id"],
                    "documentCount": dcount, "chunkCount": ucic_count,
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

        # 9. Devices & Address Book (REAL SQLite tables!)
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
                    "bindTime": r["created_at"], "deviceStatus": "online" if r["last_connected_at"] else "offline",
                }
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": dlist})

        m_ab = re.match(r"^/device/address-book/([^/]+)$", api_path)
        if m_ab:
            mac = urllib.parse.unquote(m_ab.group(1))
            conn = _db()
            rows = conn.execute("SELECT * FROM address_book WHERE mac_address = ? ORDER BY created_at DESC", (mac,)).fetchall()
            conn.close()
            alist = [{"id": r["id"], "macAddress": r["target_mac"], "alias": r["alias"], "allowCall": bool(r["allow_call"])} for r in rows]
            return self._send_json({"code": 0, "msg": "success", "data": alist})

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
                {"id": r["id"], "paramCode": r["param_code"], "paramValue": r["param_value"], "valueType": r["value_type"], "remark": r["remark"]}
                for r in rows
                if not kw or kw in r["param_code"].lower() or kw in (r["remark"] or "").lower()
            ]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(plist), "list": plist}})

        if api_path == "/admin/server/server-list":
            conn = _db()
            row = conn.execute("SELECT param_value FROM params WHERE param_code='server.websocket'").fetchone()
            conn.close()
            ws_url = row["param_value"] if row else f"ws://{_detect_lan_ip()}:8000/mrgreat/v1/"
            return self._send_json({"code": 0, "msg": "success", "data": [ws_url]})

        if api_path == "/admin/dict/type/page":
            conn = _db()
            rows = conn.execute("SELECT * FROM dict_types ORDER BY id ASC").fetchall()
            conn.close()
            dtlist = [{"id": r["id"], "dictType": r["dict_type"], "dictName": r["dict_name"], "remark": r["remark"]} for r in rows]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(dtlist), "list": dtlist}})

        if api_path == "/admin/dict/data/page":
            dtid = (qs.get("dictTypeId") or [""])[0]
            conn = _db()
            rows = conn.execute("SELECT * FROM dict_data WHERE dict_type_id = ? ORDER BY sort ASC", (dtid,)).fetchall() if dtid else conn.execute("SELECT * FROM dict_data ORDER BY sort ASC").fetchall()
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
                {"id": r["id"], "firmwareName": r["firmware_name"], "type": r["type"], "version": r["version"], "size": r["size"], "remark": r["remark"], "firmwarePath": r["firmware_path"], "createDate": r["create_date"], "updateDate": r["update_date"]}
                for r in rows
            ]
            return self._send_json({"code": 0, "msg": "success", "data": {"total": len(olist), "list": olist}})

        if api_path == "/correct-word/file/list":
            conn = _db()
            rows = conn.execute("SELECT * FROM replacement_words ORDER BY updated_at DESC").fetchall()
            conn.close()
            rlist = [
                {"id": r["id"], "fileName": r["file_name"], "content": r["content"], "wordCount": r["word_count"], "createdAt": r["created_at"], "updatedAt": r["updated_at"]}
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

        # Multipart Upload 1: Knowledge Base Documents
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

        # Multipart Upload 2: REAL Voice Clone Audio Upload (/voiceClone/upload)
        if "multipart/form-data" in ctype and api_path == "/voiceClone/upload":
            form = cgi.FieldStorage(fp=self.rfile, headers=self.headers, environ={"REQUEST_METHOD": "POST", "CONTENT_TYPE": ctype})
            clone_id = form.getvalue("id") or f"vc_{uuid.uuid4().hex[:8]}"
            fitem = form["voiceFile"] if "voiceFile" in form else None
            if fitem is None or not getattr(fitem, "file", None):
                return self._send_json({"code": 400, "msg": "Berkas audio voiceFile tidak ditemukan"})
            orig_name = os.path.basename(getattr(fitem, "filename", "audio.wav") or "audio.wav")
            ext = os.path.splitext(orig_name)[1].lower() or ".wav"
            save_path = os.path.join(CLONE_DIR, f"{clone_id}_source{ext}")
            with open(save_path, "wb") as out_f:
                out_f.write(fitem.file.read())
            conn = _db()
            existing = conn.execute("SELECT id FROM voice_clones WHERE id=?", (clone_id,)).fetchone()
            if existing:
                conn.execute("UPDATE voice_clones SET has_voice=1, train_status=0, ref_audio_path=?, train_error='' WHERE id=?", (save_path, clone_id))
            else:
                conn.execute(
                    "INSERT INTO voice_clones (id, user_id, model_id, voice_id, name, languages, has_voice, train_status, ref_audio_path, created_at) VALUES (?, '1', 'TTS_FishSpeech', ?, ?, 'Bahasa Indonesia', 1, 0, ?, ?)",
                    (clone_id, clone_id, os.path.splitext(orig_name)[0], save_path, _now_str()),
                )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Audio referensi berhasil diunggah! Klik 'Kloning' untuk melatih suara.", "data": {"id": clone_id}})

        # Multipart Upload 3: REAL OTA Firmware .bin Upload (/otaMag/upload)
        if "multipart/form-data" in ctype and api_path == "/otaMag/upload":
            form = cgi.FieldStorage(fp=self.rfile, headers=self.headers, environ={"REQUEST_METHOD": "POST", "CONTENT_TYPE": ctype})
            fitem = form["file"] if "file" in form else None
            if fitem is not None and getattr(fitem, "filename", None):
                safe_name = os.path.basename(fitem.filename)
                dest = os.path.join(OTA_DIR, safe_name)
                raw = fitem.file.read()
                with open(dest, "wb") as out_f:
                    out_f.write(raw)
                return self._send_json({"code": 0, "msg": "success", "data": f"/ota/{safe_name}"})
            return self._send_json({"code": 400, "msg": "Berkas firmware tidak ditemukan"})

        body = self._read_json()

        # 0. ESP32 OTA Handshake (POST /mrgreat/ota/ or /xiaozhi/ota/)
        if api_path in ("/ota", "/ota/"):
            return self._handle_esp32_ota(body)

        # 0b. REAL Voice Clone Execution (POST /voiceClone/cloneAudio)
        if api_path == "/voiceClone/cloneAudio":
            cid = body.get("cloneId") or body.get("id")
            conn = _db()
            row = conn.execute("SELECT * FROM voice_clones WHERE id=?", (cid,)).fetchone()
            if not row or not row["ref_audio_path"] or not os.path.exists(row["ref_audio_path"]):
                conn.close()
                return self._send_json({"code": 400, "msg": "Silakan unggah berkas audio referensi terlebih dahulu"})
            try:
                from core.utils.voice_clone_engine import analyze_reference_audio, synthesize_cloned_voice_sync, save_profile
                profile = analyze_reference_audio(row["ref_audio_path"])
                profile["base_voice"] = "id-ID-ArdiNeural"
                prof_path = os.path.join(CLONE_DIR, f"{row['voice_id']}.json")
                save_profile(prof_path, profile)

                preview_text = f"Halo, ini adalah hasil kloning suara {row['name']} menggunakan suara dasar Ardi Bahasa Indonesia pada MrGreat Server UCIC Cirebon."
                out_mp3 = os.path.join(CLONE_DIR, f"{cid}_cloned.mp3")
                synthesize_cloned_voice_sync(preview_text, profile, out_mp3)

                pub_rel = f"/audio/voices/clone-{row['voice_id']}.mp3"
                for target_dir in (PUBLIC_VOICES_DIR, DIST_VOICES_DIR):
                    os.makedirs(target_dir, exist_ok=True)
                    shutil.copy2(out_mp3, os.path.join(target_dir, f"clone-{row['voice_id']}.mp3"))

                conn.execute(
                    "UPDATE voice_clones SET train_status=2, has_voice=1, cloned_audio_path=?, profile_json=?, train_error='' WHERE id=?",
                    (out_mp3, json.dumps(profile), cid),
                )
                # Daftarkan otomatis ke tabel voices untuk Fish Speech & GPT-SoVITS!
                for tmod in ("TTS_FishSpeech", "TTS_GPTSoVITS"):
                    vid_pk = f"{tmod}_{row['voice_id']}"
                    conn.execute(
                        "INSERT OR REPLACE INTO voices (id, tts_model_id, name, tts_voice, languages, voice_demo, remark, is_clone, sort) VALUES (?, ?, ?, ?, ?, ?, ?, 1, 1)",
                        (vid_pk, tmod, f"{row['name']} [Kloning]", row["voice_id"], row["languages"] or "Bahasa Indonesia", pub_rel, "Hasil kloning suara lokal berbasis Ardi Indonesia"),
                    )
                conn.commit()
                conn.close()
                return self._send_json({"code": 0, "msg": f"Kloning suara '{row['name']}' berhasil! Pratinjau suara siap diputar."})
            except Exception as e:
                conn.execute("UPDATE voice_clones SET train_status=3, train_error=? WHERE id=?", (str(e), cid))
                conn.commit()
                conn.close()
                return self._send_json({"code": 500, "msg": f"Gagal melatih kloning suara: {e}"})

        # 0c. Voice Clone Get Playable Audio Token (POST /voiceClone/audio/{id})
        m_vaud = re.match(r"^/voiceClone/audio/([^/]+)$", api_path)
        if m_vaud:
            cid = m_vaud.group(1)
            conn = _db()
            row = conn.execute("SELECT cloned_audio_path, ref_audio_path FROM voice_clones WHERE id=?", (cid,)).fetchone()
            conn.close()
            fpath = None
            if row:
                fpath = row["cloned_audio_path"] if (row["cloned_audio_path"] and os.path.exists(row["cloned_audio_path"])) else row["ref_audio_path"]
            if not fpath or not os.path.exists(fpath):
                return self._send_json({"code": 404, "msg": "Audio kloning belum tersedia, silakan unggah dan kloning terlebih dahulu"})
            tok = uuid.uuid4().hex
            AUDIO_TOKENS[tok] = fpath
            return self._send_json({"code": 0, "msg": "success", "data": tok})

        # 0d. Voice Clone Rename (POST /voiceClone/updateName)
        if api_path == "/voiceClone/updateName":
            cid, new_name = body.get("id"), (body.get("name") or "").strip()
            if cid and new_name:
                conn = _db()
                row = conn.execute("SELECT voice_id FROM voice_clones WHERE id=?", (cid,)).fetchone()
                conn.execute("UPDATE voice_clones SET name=? WHERE id=?", (new_name, cid))
                if row:
                    conn.execute("UPDATE voices SET name=? WHERE tts_voice=?", (f"{new_name} [Kloning]", row["voice_id"]))
                conn.commit()
                conn.close()
            return self._send_json({"code": 0, "msg": "Nama suara kloning berhasil diperbarui"})

        # 0e. Add Voice Clone Resource Slot (POST /voiceResource)
        if api_path == "/voiceResource":
            cid = f"vc_{uuid.uuid4().hex[:8]}"
            vids = body.get("voiceIds") or [f"clone_{uuid.uuid4().hex[:6]}"]
            mid = body.get("modelId") or "TTS_FishSpeech"
            conn = _db()
            for vid in vids:
                conn.execute(
                    "INSERT INTO voice_clones (id, user_id, model_id, voice_id, name, languages, has_voice, train_status, created_at) VALUES (?, '1', ?, ?, ?, 'Bahasa Indonesia', 0, 0, ?)",
                    (f"vc_{uuid.uuid4().hex[:8]}", mid, str(vid), f"Suara Kloning ({vid})", _now_str()),
                )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Slot sumber suara berhasil ditambahkan"})

        # 0f. Internal Chat Log Recorder (dipanggil dari app.py saat ESP32 bercakap)
        if api_path == "/internal/chat-log":
            aid = body.get("agentId") or "agent_ucic_01"
            sid = body.get("sessionId") or f"sess_{uuid.uuid4().hex[:8]}"
            mac = body.get("macAddress") or ""
            chat_type = int(body.get("chatType", 1))
            content = body.get("content") or ""
            now = _now_str()
            conn = _db()
            if conn.execute("SELECT 1 FROM agents WHERE id=?", (aid,)).fetchone():
                if not conn.execute("SELECT 1 FROM chat_sessions WHERE session_id=?", (sid,)).fetchone():
                    conn.execute("INSERT INTO chat_sessions (session_id, agent_id, mac_address, title, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
                                 (sid, aid, mac, content[:40] or now, now, now))
                else:
                    conn.execute("UPDATE chat_sessions SET updated_at=? WHERE session_id=?", (now, sid))
                conn.execute("INSERT INTO chat_messages (id, agent_id, session_id, chat_type, content, audio_id, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                             (f"msg_{uuid.uuid4().hex[:10]}", aid, sid, chat_type, content, body.get("audioId", ""), now))
                conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success"})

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
            return self._send_json({"code": 0, "msg": "success", "data": {"token": tok, "expire": 86400, "clientHash": uuid.uuid4().hex}})

        # Register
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

        # Device status check & manual add/unbind
        m_dstat = re.match(r"^/device/bind/([^/]+)$", api_path)
        if m_dstat:
            conn = _db()
            rows = conn.execute("SELECT mac_address, last_connected_at FROM devices WHERE agent_id=?", (m_dstat.group(1),)).fetchall()
            conn.close()
            status_map = {r["mac_address"]: {"isAlive": bool(r["last_connected_at"])} for r in rows}
            return self._send_json({"code": 0, "msg": "success", "data": json.dumps(status_map)})

        if api_path == "/device/manual-add":
            did = f"dev_{uuid.uuid4().hex[:8]}"
            now = _now_str()
            conn = _db()
            conn.execute(
                "INSERT OR REPLACE INTO devices (id, agent_id, user_id, mac_address, alias, board, app_version, auto_update, last_connected_at, created_at) VALUES (?, ?, '1', ?, ?, ?, ?, 1, '', ?)",
                (did, body.get("agentId", "agent_ucic_01"), (body.get("macAddress") or "").upper(), body.get("alias", "ESP32 Baru"), body.get("board", "bread-compact-esp32"), body.get("appVersion", "1.0.0"), now),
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

        # Models CRUD & Provider CRUD
        if api_path == "/models/provider":
            pid = f"prov_{uuid.uuid4().hex[:8]}"
            conn = _db()
            conn.execute("INSERT INTO providers (id, model_type, provider_code, name, fields, sort) VALUES (?, ?, ?, ?, ?, ?)",
                         (pid, body.get("modelType", "LLM"), body.get("providerCode", "openai"), body.get("name", "Provider Baru"), json.dumps(body.get("fields", [])) if not isinstance(body.get("fields"), str) else body.get("fields"), int(body.get("sort", 10))))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Penyedia model berhasil ditambahkan"})

        if api_path == "/models/provider/delete":
            ids = body if isinstance(body, list) else body.get("ids", [])
            conn = _db()
            for pid in ids:
                conn.execute("DELETE FROM providers WHERE id = ?", (pid,))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Penyedia model berhasil dihapus"})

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
            _sync_agent_to_local_yaml()
            return self._send_json({"code": 0, "msg": "Model berhasil ditambahkan", "data": {"id": mid}})

        # Admin Params / Dict / OTA / Templates / Replacement Words / Server Action CRUD
        if api_path == "/admin/params":
            pid = f"param_{uuid.uuid4().hex[:8]}"
            conn = _db()
            conn.execute("INSERT OR REPLACE INTO params (id, param_code, param_value, value_type, remark) VALUES (?, ?, ?, ?, ?)",
                         (pid, body.get("paramCode", ""), str(body.get("paramValue", "")), body.get("valueType", "string"), body.get("remark", "")))
            conn.commit()
            conn.close()
            _sync_agent_to_local_yaml()
            return self._send_json({"code": 0, "msg": "Parameter berhasil ditambahkan"})

        if api_path == "/admin/params/delete":
            ids = body if isinstance(body, list) else body.get("ids", [])
            conn = _db()
            for pid in ids:
                conn.execute("DELETE FROM params WHERE id = ?", (pid,))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Parameter berhasil dihapus"})

        if api_path == "/admin/server/emit-action":
            _sync_agent_to_local_yaml()
            return self._send_json({"code": 0, "msg": "Konfigurasi berhasil disinkronkan ke data/.config.yaml"})

        if api_path == "/admin/dict/type/save":
            did = f"dt_{uuid.uuid4().hex[:8]}"
            conn = _db()
            conn.execute("INSERT INTO dict_types (id, dict_type, dict_name, remark) VALUES (?, ?, ?, ?)",
                         (did, body.get("dictType", ""), body.get("dictName", ""), body.get("remark", "")))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Tipe kamus berhasil ditambahkan"})

        if api_path == "/admin/dict/type/delete":
            ids = body if isinstance(body, list) else body.get("ids", [])
            conn = _db()
            for did in ids:
                conn.execute("DELETE FROM dict_types WHERE id = ?", (did,))
                conn.execute("DELETE FROM dict_data WHERE dict_type_id = ?", (did,))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Tipe kamus berhasil dihapus"})

        if api_path == "/admin/dict/data/save":
            did = f"dd_{uuid.uuid4().hex[:8]}"
            conn = _db()
            dt = conn.execute("SELECT dict_type FROM dict_types WHERE id=?", (body.get("dictTypeId", ""),)).fetchone()
            conn.execute("INSERT INTO dict_data (id, dict_type_id, dict_type, dict_label, dict_value, sort, remark) VALUES (?, ?, ?, ?, ?, ?, ?)",
                         (did, body.get("dictTypeId", ""), dt["dict_type"] if dt else body.get("dictType", ""), body.get("dictLabel", ""), body.get("dictValue", ""), int(body.get("sort", 1)), body.get("remark", "")))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Item kamus berhasil ditambahkan"})

        if api_path == "/admin/dict/data/delete":
            ids = body if isinstance(body, list) else body.get("ids", [])
            conn = _db()
            for did in ids:
                conn.execute("DELETE FROM dict_data WHERE id = ?", (did,))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Item kamus berhasil dihapus"})

        if api_path == "/otaMag":
            oid = f"ota_{uuid.uuid4().hex[:8]}"
            now = _now_str()
            conn = _db()
            conn.execute("INSERT INTO ota_packages (id, firmware_name, type, version, size, remark, firmware_path, create_date, update_date) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                         (oid, body.get("firmwareName", "firmware.bin"), body.get("type", "bread-compact-esp32"), body.get("version", "1.0.0"), int(body.get("size", 0)), body.get("remark", ""), body.get("firmwarePath", ""), now, now))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Paket OTA berhasil ditambahkan"})

        if api_path == "/agent/template":
            tid = f"tpl_{uuid.uuid4().hex[:8]}"
            conn = _db()
            conn.execute(
                "INSERT INTO agent_templates (id, agent_name, system_prompt, asr_model_id, vad_model_id, llm_model_id, vllm_model_id, tts_model_id, tts_voice_id, mem_model_id, intent_model_id, lang_code, language, sort) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (tid, body.get("agentName", "Template Baru"), body.get("systemPrompt", ""), body.get("asrModelId", "ASR_FasterWhisperLocal"), body.get("vadModelId", "VAD_SileroVAD"), body.get("llmModelId", "LLM_PteroAILLM"), body.get("vllmModelId", "VLLM_GeminiVLLM"), body.get("ttsModelId", "TTS_EdgeTTS"), body.get("ttsVoiceId", "TTS_EdgeTTS_ID_01"), body.get("memModelId", "Memory_mem_local_short"), body.get("intentModelId", "Intent_function_call"), body.get("langCode", "id"), body.get("language", "Bahasa Indonesia"), int(body.get("sort", 10))),
            )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Templat peran berhasil dibuat"})

        if api_path == "/agent/template/batch-remove":
            ids = body if isinstance(body, list) else body.get("ids", [])
            conn = _db()
            for tid in ids:
                conn.execute("DELETE FROM agent_templates WHERE id=?", (tid,))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Templat peran berhasil dihapus"})

        if api_path == "/correct-word/file":
            rid = f"rw_{uuid.uuid4().hex[:8]}"
            content = body.get("content", "")
            wcnt = len([l for l in content.splitlines() if l.strip()])
            now = _now_str()
            conn = _db()
            conn.execute("INSERT INTO replacement_words (id, file_name, content, word_count, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
                         (rid, body.get("fileName", "kata-pengganti.txt"), content, wcnt, now, now))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Berkas kata pengganti berhasil dibuat"})

        if api_path == "/correct-word/file/batch-delete":
            ids = body if isinstance(body, list) else body.get("ids", [])
            conn = _db()
            for rid in ids:
                conn.execute("DELETE FROM replacement_words WHERE id=?", (rid,))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Berkas kata pengganti berhasil dihapus"})

        # Create Knowledge Base Dataset
        if api_path == "/datasets":
            did = f"kb_{uuid.uuid4().hex[:8]}"
            conn = _db()
            conn.execute("INSERT INTO datasets (id, name, description, rag_model_id, status, created_at) VALUES (?, ?, ?, ?, 1, ?)",
                         (did, body.get("name", "Basis Pengetahuan Baru"), body.get("description", ""), body.get("ragModelId", "RAG_UCICLocal"), _now_str()))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": {"id": did, "datasetId": did}})

        # Create Agent (ZERO chat history!)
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
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, '', ?, ?, ?)""",
                (aid, u["id"], name, "ASR_FasterWhisperLocal", "VAD_SileroVAD", "LLM_PteroAILLM", "LLM_NvidiaNIMLLM",
                 "VLLM_GeminiVLLM", "TTS_EdgeTTS", "TTS_EdgeTTS_ID_01", "Bahasa Indonesia", "Memory_mem_local_short",
                 "Intent_function_call", "Kamu adalah asisten AI suara MrGreat dari Universitas Catur Insan Cendekia (UCIC).",
                 "id", "Bahasa Indonesia", json.dumps([{"id": "tag_new", "tagName": "UCIC"}]), json.dumps([]), _now_str()),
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
                    chunks.append({"content": f"[{ch.title}] {ch.content}", "documentName": ch.source, "similarity": round(score, 3)})
            return self._send_json({"code": 0, "msg": "success", "data": {"chunks": chunks, "total": len(chunks)}})

        # Live LLM + UCIC RAG Test
        if api_path == "/test/llm-chat":
            mid = body.get("modelId") or "LLM_PteroAILLM"
            question = body.get("question") or "Siapa Rektor UCIC?"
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
            payload = json.dumps({"model": cfg.get("model_name"), "messages": [{"role": "system", "content": sys_prompt}, {"role": "user", "content": question}], "max_tokens": 200, "temperature": 0.4}).encode("utf-8")
            req = urllib.request.Request(url, data=payload, headers={"Authorization": f"Bearer {cfg.get('api_key', '')}", "Content-Type": "application/json", "User-Agent": "MrGreat-UCIC-Server/1.0"})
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
        api_path = self._strip_prefix(parsed.path) or ""
        body = self._read_json()

        # Address Book Alias / Permission
        if api_path == "/device/address-book/alias":
            conn = _db()
            conn.execute("UPDATE address_book SET alias=? WHERE id=?", (body.get("alias", ""), body.get("id", "")))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success"})

        if api_path == "/device/address-book/permission":
            conn = _db()
            conn.execute("UPDATE address_book SET allow_call=? WHERE id=?", (1 if body.get("allowCall") else 0, body.get("id", "")))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success"})

        # Device Update
        m_devupd = re.match(r"^/device/update/([^/]+)$", api_path)
        if m_devupd:
            conn = _db()
            conn.execute("UPDATE devices SET alias=COALESCE(?,alias), auto_update=COALESCE(?,auto_update) WHERE id=?",
                         (body.get("alias"), body.get("autoUpdate"), m_devupd.group(1)))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success"})

        # Agent Tags
        m_tags = re.match(r"^/agent/([^/]+)/tags$", api_path)
        if m_tags:
            tags = body if isinstance(body, list) else body.get("tags", [])
            conn = _db()
            conn.execute("UPDATE agents SET tags_json=? WHERE id=?", (json.dumps(tags), m_tags.group(1)))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success"})

        # Agent Template Update
        if api_path == "/agent/template":
            conn = _db()
            conn.execute(
                "UPDATE agent_templates SET agent_name=COALESCE(?,agent_name), system_prompt=COALESCE(?,system_prompt), llm_model_id=COALESCE(?,llm_model_id), tts_model_id=COALESCE(?,tts_model_id), tts_voice_id=COALESCE(?,tts_voice_id) WHERE id=?",
                (body.get("agentName"), body.get("systemPrompt"), body.get("llmModelId"), body.get("ttsModelId"), body.get("ttsVoiceId"), body.get("id")),
            )
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Templat berhasil diperbarui"})

        # Update Agent Config PUT /agent/{agentId} -> otomatis sinkron ke data/.config.yaml!
        m_agent = re.match(r"^/agent/([^/]+)$", api_path)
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
                    context_providers_json=COALESCE(?,context_providers_json),
                    correct_word_ids_json=COALESCE(?,correct_word_ids_json)
                   WHERE id=?""",
                (
                    body.get("agentName"), body.get("systemPrompt"), body.get("summaryMemory"),
                    body.get("asrModelId"), body.get("vadModelId"), body.get("llmModelId"),
                    body.get("slmModelId"), body.get("vllmModelId"), body.get("ttsModelId"),
                    body.get("ttsVoiceId"), body.get("ttsLanguage"), body.get("memModelId"),
                    body.get("intentModelId"),
                    json.dumps(body["functions"]) if "functions" in body else None,
                    json.dumps(body["contextProviders"]) if "contextProviders" in body else None,
                    json.dumps(body["correctWordFileIds"]) if "correctWordFileIds" in body else None,
                    aid,
                ),
            )
            conn.commit()
            conn.close()
            _sync_agent_to_local_yaml()
            return self._send_json({"code": 0, "msg": "Konfigurasi agen berhasil disimpan & disinkronkan"})

        # Provider Update
        if api_path == "/models/provider":
            conn = _db()
            conn.execute("UPDATE providers SET name=COALESCE(?,name), provider_code=COALESCE(?,provider_code), fields=COALESCE(?,fields), sort=COALESCE(?,sort) WHERE id=?",
                         (body.get("name"), body.get("providerCode"), json.dumps(body["fields"]) if "fields" in body and not isinstance(body["fields"], str) else body.get("fields"), body.get("sort"), body.get("id")))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Penyedia model berhasil diperbarui"})

        # Edit Model Config
        m_edmod = re.match(r"^/models/([^/]+)/([^/]+)/([^/]+)$", api_path)
        if m_edmod:
            mid = m_edmod.group(3)
            conn = _db()
            conn.execute(
                "UPDATE models SET model_name=COALESCE(?,model_name), model_code=COALESCE(?,model_code), config_json=COALESCE(?,config_json), remark=COALESCE(?,remark), doc_link=COALESCE(?,doc_link) WHERE id=?",
                (body.get("modelName"), body.get("modelCode"), json.dumps(body["configJson"]) if "configJson" in body else None, body.get("remark"), body.get("docLink"), mid),
            )
            conn.commit()
            conn.close()
            _sync_agent_to_local_yaml()
            return self._send_json({"code": 0, "msg": "Konfigurasi model berhasil disimpan"})

        # Update System Param / Dict / OTA / Replacement Words
        if api_path == "/admin/params":
            conn = _db()
            if body.get("paramCode"):
                conn.execute("UPDATE params SET param_value=?, remark=COALESCE(?,remark) WHERE param_code=?", (str(body.get("paramValue", "")), body.get("remark"), body["paramCode"]))
            elif body.get("id"):
                conn.execute("UPDATE params SET param_value=?, remark=COALESCE(?,remark) WHERE id=?", (str(body.get("paramValue", "")), body.get("remark"), body["id"]))
            conn.commit()
            conn.close()
            _sync_agent_to_local_yaml()
            return self._send_json({"code": 0, "msg": "Parameter berhasil diperbarui"})

        if api_path == "/admin/dict/type/update":
            conn = _db()
            conn.execute("UPDATE dict_types SET dict_type=COALESCE(?,dict_type), dict_name=COALESCE(?,dict_name), remark=COALESCE(?,remark) WHERE id=?",
                         (body.get("dictType"), body.get("dictName"), body.get("remark"), body.get("id")))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Tipe kamus berhasil diperbarui"})

        if api_path == "/admin/dict/data/update":
            conn = _db()
            conn.execute("UPDATE dict_data SET dict_label=COALESCE(?,dict_label), dict_value=COALESCE(?,dict_value), sort=COALESCE(?,sort), remark=COALESCE(?,remark) WHERE id=?",
                         (body.get("dictLabel"), body.get("dictValue"), body.get("sort"), body.get("remark"), body.get("id")))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Item kamus berhasil diperbarui"})

        m_rw = re.match(r"^/correct-word/file/([^/]+)$", api_path)
        if m_rw:
            content = body.get("content", "")
            wcnt = len([l for l in content.splitlines() if l.strip()])
            conn = _db()
            conn.execute("UPDATE replacement_words SET file_name=COALESCE(?,file_name), content=?, word_count=?, updated_at=? WHERE id=?",
                         (body.get("fileName"), content, wcnt, _now_str(), m_rw.group(1)))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Berkas kata pengganti berhasil diperbarui"})

        m_ust = re.match(r"^/admin/users/changeStatus/(\d+)$", api_path)
        if m_ust:
            st = int(m_ust.group(1))
            uids = body if isinstance(body, list) else body.get("userIds", [])
            conn = _db()
            for uid in uids:
                conn.execute("UPDATE users SET status=? WHERE id=?", (st, str(uid)))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Status pengguna berhasil diperbarui"})

        m_urpw = re.match(r"^/admin/users/([^/]+)$", api_path)
        if m_urpw:
            new_pw = "MrGreat@2026"
            conn = _db()
            conn.execute("UPDATE users SET password=? WHERE id=?", (new_pw, m_urpw.group(1)))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "success", "data": {"password": new_pw}})

        if api_path == "/user/change-password":
            u = self._current_user()
            if u.get("password") != body.get("password", ""):
                return self._send_json({"code": 400, "msg": "Kata sandi lama tidak sesuai"})
            conn = _db()
            conn.execute("UPDATE users SET password=? WHERE id=?", (body.get("newPassword", ""), u["id"]))
            conn.commit()
            conn.close()
            return self._send_json({"code": 0, "msg": "Kata sandi berhasil diperbarui"})

        m_def = re.match(r"^/models/default/([^/]+)$", api_path)
        if m_def:
            mid = m_def.group(1)
            conn = _db()
            row = conn.execute("SELECT model_type FROM models WHERE id=?", (mid,)).fetchone()
            if row:
                conn.execute("UPDATE models SET is_default=0 WHERE model_type=?", (row["model_type"],))
                conn.execute("UPDATE models SET is_default=1 WHERE id=?", (mid,))
                conn.commit()
            conn.close()
            _sync_agent_to_local_yaml()
            return self._send_json({"code": 0, "msg": "success"})

        m_en = re.match(r"^/models/enable/([^/]+)/(\d+)$", api_path)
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

        # DELETE Agent -> CASCADE DELETE chat_sessions, chat_messages, & unbind devices!
        m_agent = re.match(r"^/agent/([^/]+)$", api_path)
        if m_agent and m_agent.group(1) != "template":
            aid = m_agent.group(1)
            conn.execute("DELETE FROM chat_messages WHERE agent_id=?", (aid,))
            conn.execute("DELETE FROM chat_sessions WHERE agent_id=?", (aid,))
            conn.execute("DELETE FROM devices WHERE agent_id=?", (aid,))
            conn.execute("DELETE FROM agents WHERE id=?", (aid,))

        m_tpl = re.match(r"^/agent/template/([^/]+)$", api_path)
        if m_tpl:
            conn.execute("DELETE FROM agent_templates WHERE id=?", (m_tpl.group(1),))

        m_mod = re.match(r"^/models/([^/]+)$", api_path)
        if m_mod:
            conn.execute("DELETE FROM models WHERE id=?", (m_mod.group(1),))

        m_usr = re.match(r"^/admin/users/([^/]+)$", api_path)
        if m_usr and m_usr.group(1) != "1":
            conn.execute("DELETE FROM users WHERE id=?", (m_usr.group(1),))

        m_kb = re.match(r"^/datasets/([^/]+)$", api_path)
        if m_kb and m_kb.group(1) != "kb_ucic_default":
            conn.execute("DELETE FROM datasets WHERE id=?", (m_kb.group(1),))

        m_ota = re.match(r"^/otaMag/([^/]+)$", api_path)
        if m_ota:
            conn.execute("DELETE FROM ota_packages WHERE id=?", (m_ota.group(1),))

        m_rw = re.match(r"^/correct-word/file/([^/]+)$", api_path)
        if m_rw:
            conn.execute("DELETE FROM replacement_words WHERE id=?", (m_rw.group(1),))

        m_vr = re.match(r"^/voiceResource/([^/]+)$", api_path)
        if m_vr:
            for vid in m_vr.group(1).split(","):
                conn.execute("DELETE FROM voice_clones WHERE id=?", (vid.strip(),))

        conn.commit()
        conn.close()
        return self._send_json({"code": 0, "msg": "success"})


def main():
    _init_db()
    port = int(os.environ.get("MRGREAT_CONSOLE_PORT", "8002"))
    lan_ip = _detect_lan_ip()
    server = http.server.ThreadingHTTPServer(("0.0.0.0", port), MrGreatConsoleHandler)
    print("===========================================================")
    print(f" MrGreat Console & OTA Server aktif di:")
    print(f"   Lokal : http://localhost:{port}")
    print(f"   LAN   : http://{lan_ip}:{port}")
    print(f"   OTA   : http://{lan_ip}:{port}/mrgreat/ota/")
    print("   Admin : admin / Admin@123456")
    print("   User  : user  / User@123456")
    print("===========================================================")
    server.serve_forever()


if __name__ == "__main__":
    main()
