"""LLM . 

Mock (Default): data/.config.yaml Konfigurasi provider, 
 conftest shim —— Permintaan. 
Live (``RUN_LIVE_API_TESTS=1``): LLM provider, 
``performance_tester_llm.py`` ThreadPoolExecutor + 10s Habis waktu. 

(core/providers/llm/base.py): 
 response(session_id, dialogue) -> Iterator[str], 
 response_no_stream(system_prompt, user_content) -> str

Proses: 
- CozeLLM bot_id / user_id api_key
- Ollama(type=ollama): api_key "ollama" , 
 model_name Konfigurasi; mock skip, 
 live Ollama 
- placeholder ("" / "placeholder" / "xxx" / "sk-xxx")
- LLM generator, asyncio.wait_for → Thread
"""
from __future__ import annotations

import concurrent.futures
import sys
from pathlib import Path

import pytest

from tests.conftest import (
    CONFIG,
    LIVE_API_TESTS,
    get_provider_config,
    get_provider_type,
    get_selected_provider_name,
    has_real_key,
)

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def _build_provider():
    name = get_selected_provider_name("LLM")
    if not name:
        pytest.skip("selected_module.LLM ")
    cfg = get_provider_config("LLM", name)
    if not cfg:
        pytest.skip(f"LLM provider '{name}' Konfigurasi")

    ptype = get_provider_type("LLM", name)
    if not ptype:
        pytest.skip(f"LLM '{name}' type ")

    # : key → skip. Permintaan key; mock 
    # key SDK (openai/edge_tts). 
    # Ollama Penyedia( conftest._check_modules_ready type , 
    # provider OllamaLLM Ollama): api_key "ollama" , 
    # Validasi model_name. 
    if str(cfg.get("type", "")).lower() == "ollama":
        if not cfg.get("model_name"):
            pytest.skip(f"LLM '{name}' model_name belum dikonfigurasi")
        if not LIVE_API_TESTS:
            # mock Ollama / openai Respons(httpx 
            # ConnectError), fail —— live . 
            pytest.skip(
                "ollama live (mock Ollama Respons). "
                "Permintaan: export RUN_LIVE_API_TESTS=1 Ollama . "
            )
    elif name == "CozeLLM":
        if any(x in cfg.get("bot_id", "") for x in [""]) or any(
            x in cfg.get("user_id", "") for x in [""]
        ):
            pytest.skip("LLM 'CozeLLM' bot_id/user_id belum dikonfigurasi")
    elif not has_real_key(cfg, "api_key"):
        if LIVE_API_TESTS:
            pytest.skip(f"LLM '{name}' api_key belum dikonfigurasi")
        else:
            pytest.skip(
                f"LLM '{name}' api_key (mock Permintaan). "
                "Permintaan: export RUN_LIVE_API_TESTS=1 key . "
            )


    ptype = get_provider_type("LLM", name)
    if not ptype:
        pytest.skip(f"LLM '{name}' type ")
    if not LIVE_API_TESTS:
        # mock , , Koneksi gagal. 
        # , RUN_LIVE_API_TESTS=1 key 
        pytest.skip(
            f"mock Permintaan, LLM '{name}' Verifikasi. "
            "Permintaan: export RUN_LIVE_API_TESTS=1 key . "
        )
    from core.utils.llm import create_instance

    return create_instance(ptype, cfg)


def _collect_with_timeout(provider, session_id: str, dialogue, timeout: float = 10.0):
    """ generator response(), Thread 10s Habis waktu. """
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as executor:
        future = executor.submit(lambda: list(provider.response(session_id, dialogue)))
        return future.result(timeout=timeout)


def test_llm_response_streams_non_empty() -> None:
    """response(session_id, dialogue) token . """
    provider = _build_provider()
    dialogue = [
        {"role": "system", "content": ""},
        {"role": "user", "content": " hi"},
    ]
    chunks = _collect_with_timeout(provider, "test-session", dialogue, timeout=10.0)

    full = "".join(chunks).strip()
    assert isinstance(full, str), f"LLM chunks join str, {type(full).__name__}"
    assert full, f"LLM Respons(provider={type(provider).__name__})"


def test_llm_response_no_stream_returns_string() -> None:
    """response_no_stream . """
    provider = _build_provider()
    text = provider.response_no_stream("", "").strip()

    assert isinstance(text, str), f"response_no_stream str, {type(text).__name__}"
    assert text, "response_no_stream "


def test_llm_dialogue_min_length_one_user() -> None:
    """ user Pesan dialogue . """
    provider = _build_provider()
    dialogue = [{"role": "user", "content": "ping"}]
    chunks = _collect_with_timeout(provider, "s1", dialogue, timeout=10.0)

    assert "".join(chunks).strip(), " user Pesan"
