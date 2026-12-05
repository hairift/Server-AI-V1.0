"""ASR(Pengenalan Suara (ASR)). 

Mock (Default): data/.config.yaml Konfigurasi ASR provider; 
 HTTP/SDK conftest shim, Permintaan. 
Live (``RUN_LIVE_API_TESTS=1``): ASR provider. 

(core/providers/asr/base.py): 
 async speech_to_text_wrapper(pcm_data, session_id) -> Tuple[Optional[str], Optional[str]]
 async speech_to_text(opus_data, session_id, artifacts) -> Tuple[Optional[str], Optional[str]]

: 
- performance_tester_asr.py 3-arg wrapper (base 2 ), 
 2-arg 
- FunASR : Muat model_dir Berkas; 
 Unduh, `__init__` Pengecualian, skip
"""
from __future__ import annotations

import asyncio
import sys
from pathlib import Path

import pytest

from tests.conftest import (
    get_provider_config,
    get_provider_type,
    get_selected_provider_name,
)

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

_ASSETS_DIR = Path(__file__).resolve().parent.parent / "config" / "assets"


def _build_provider():
    name = get_selected_provider_name("ASR")
    if not name:
        pytest.skip("selected_module.ASR ")
    cfg = get_provider_config("ASR", name)
    if not cfg:
        pytest.skip(f"ASR provider '{name}' Konfigurasi")
    ptype = get_provider_type("ASR", name)
    if not ptype:
        pytest.skip(f"ASR '{name}' type ")
    from core.utils.asr import create_instance

    return create_instance(ptype, cfg, True)


def _find_test_audio() -> Path:
    """ config/assets/ >300KB wav Audio. """
    if not _ASSETS_DIR.exists():
        pytest.skip(f"AudioDirektoritidak ditemukan: {_ASSETS_DIR}")
    wavs = sorted(
        (p for p in _ASSETS_DIR.glob("*.wav") if p.stat().st_size > 300 * 1024),
        key=lambda p: p.stat().st_size,
        reverse=True,  # 
    )
    if not wavs:
        pytest.skip(f"config/assets/ >300KB wav Berkas")
    return wavs[0]


def test_asr_provider_constructs_from_config() -> None:
    """ config ASRProviderBase . """
    provider = _build_provider()
    from core.providers.asr.base import ASRProviderBase

    assert isinstance(provider, ASRProviderBase), (
        f"ASR provider Tipe: {type(provider).__name__}"
    )


def test_asr_provider_exposes_speech_to_text() -> None:
    """provider speech_to_text . """
    provider = _build_provider()
    assert hasattr(provider, "speech_to_text"), (
        f"{type(provider).__name__} speech_to_text "
    )
    assert callable(provider.speech_to_text)


def test_asr_provider_has_output_dir() -> None:
    """provider output_dir (Hasil). """
    provider = _build_provider()
    assert hasattr(provider, "output_dir"), (
        f"{type(provider).__name__} output_dir "
    )


def test_asr_speech_to_text_wrapper_returns_text() -> None:
    """ ASR Permintaan(live ), Hasil. 

 Mock , shim dict/text, : 
 text None / str / dict, Pengecualian. 

 performance_tester_asr.py: 
 - wav Berkas bytes speech_to_text_wrapper
 - 10s Habis waktu
 - text None(Gagal)/ str( provider)/ dict(FunASR emotion/language )
 """
    provider = _build_provider()
    # Mock wav (shim Berkas). 
    from tests.conftest import LIVE_API_TESTS
    if LIVE_API_TESTS:
        wav_path = _find_test_audio()
        audio_data = wav_path.read_bytes()
    else:
        # Mock : bytes, shim . 
        audio_data = b"\x00" * 1024

    async def run():
        return await asyncio.wait_for(
            provider.speech_to_text_wrapper([audio_data], "test-session"),
            timeout=10.0,
        )

    text, file_path = asyncio.run(run())
    # ASR Hasil: None / str / dict(FunASR {content, language, emotion})
    assert text is None or isinstance(text, (str, dict)), (
        f"speech_to_text_wrapper (None/str/dict, str|None), "
        f" text Tipe {type(text).__name__}"
    )
    if isinstance(text, dict):
        # FunASR : content (live Validasi). 
        if LIVE_API_TESTS:
            assert text.get("content"), f"ASR dict Hasil content: {text!r}"
