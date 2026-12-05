"""TTS(Sintesis Suara (TTS)). 

Mock (Default): data/.config.yaml Konfigurasi TTS provider; 
 HTTP/SDK conftest shim, Permintaan. 
Live (``RUN_LIVE_API_TESTS=1``): TTS provider. 

(core/providers/tts/base.py): 
 text_to_speak(text, output_file) -> , Hasil output_file

: 
- 3 ; 4 test_tts_text_to_speak_writes_nonempty_file
 , HTTP. 
- Mock : 4 —— Berkas(shim BuatBerkas), 
 size > 0. Live Validasi size > 0. 
"""
from __future__ import annotations

import asyncio
import os
import sys
import threading
from pathlib import Path
from types import SimpleNamespace

import pytest

from tests.conftest import (
    LIVE_API_TESTS,
    get_provider_config,
    get_provider_type,
    get_selected_provider_name,
)

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


def _build_provider():
    name = get_selected_provider_name("TTS")
    if not name:
        pytest.skip("selected_module.TTS ")
    cfg = get_provider_config("TTS", name)
    if not cfg:
        pytest.skip(f"TTS provider '{name}' Konfigurasi")
    ptype = get_provider_type("TTS", name)
    if not ptype:
        pytest.skip(f"TTS '{name}' type ")
    from core.utils.tts import create_instance

    return create_instance(ptype, cfg, True)


def test_tts_provider_constructs_from_config() -> None:
    """ config TTSProviderBase . """
    provider = _build_provider()
    from core.providers.tts.base import TTSProviderBase

    assert isinstance(provider, TTSProviderBase), (
        f"TTS provider Tipe: {type(provider).__name__}"
    )


def test_tts_provider_exposes_to_tts() -> None:
    """provider to_tts / to_tts_stream . """
    provider = _build_provider()
    has_sync = hasattr(provider, "to_tts") and callable(provider.to_tts)
    has_stream = hasattr(provider, "to_tts_stream") and callable(
        provider.to_tts_stream
    )
    assert has_sync or has_stream, (
        f"{type(provider).__name__} to_tts / to_tts_stream "
    )


def test_tts_provider_has_output_dir() -> None:
    """provider output_file (Hasil). """
    provider = _build_provider()
    assert hasattr(provider, "output_file"), (
        f"{type(provider).__name__} output_file "
    )
    assert isinstance(provider.output_file, str)
    assert provider.output_file, "output_file "


def test_tts_text_to_speak_writes_file() -> None:
    """Mock : file . Live : size > 0. 

 performance_tester_tts.py : 
 - mock conn(sample_rate/audio_format/stop_event/client_abort/headers)
 opus_encoder(SimpleNamespace )
 - generate_filename() Path
 - text_to_speak() , Berkas
 - 10s Habis waktu
 - Berkas, tmp/ Direktori
 """
    provider = _build_provider()

    # TTS(activate_session)Koneksi, text_to_speak 
    # Permintaan, Tugas, "Berkas", . 
    if getattr(provider, "activate_session", None) is not None:
        pytest.skip(
            f" TTS '{type(provider).__name__}' Koneksi, "
            "Berkas"
        )

    # performance_tester_tts.py: provider self.conn.sample_rate 
    if not hasattr(provider, "conn") or provider.conn is None:
        provider.conn = SimpleNamespace(
            sample_rate=16000,
            audio_format="pcm",
            stop_event=threading.Event(),
            client_abort=False,
            headers={},
            sentence_id="test-sentence",  # huoshan_double_stream TTS 
        )
    if not hasattr(provider, "opus_encoder") or provider.opus_encoder is None:
        provider.opus_encoder = SimpleNamespace()

    out_file = provider.generate_filename()
    try:
        async def run():
            await asyncio.wait_for(
                provider.text_to_speak("", out_file),
                timeout=10.0,
            )

        asyncio.run(run())

        assert os.path.exists(out_file), f"Berkastidak ditemukan: {out_file}"
        if LIVE_API_TESTS:
            assert os.path.getsize(out_file) > 0, f"Berkas: {out_file}"
    finally:
        if os.path.exists(out_file):
            try:
                os.remove(out_file)
            except OSError:
                pass
