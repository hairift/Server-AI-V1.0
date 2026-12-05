"""RAG(). 

xiaozhi-esp32-server RAG provider —— RAG 
MemoryProvider(mem0ai / powermem) ``query_memory`` LLM 
. save → query → Hasil . 

Mock (Default): mem0/powermem shim, Permintaan. 
Live (``RUN_LIVE_API_TESTS=1``): Permintaan memory provider. 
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


def _build_memory_provider():
    name = get_selected_provider_name("Memory")
    if not name:
        pytest.skip("selected_module.Memory ")
    cfg = get_provider_config("Memory", name)
    if not cfg:
        pytest.skip(f"Memory provider '{name}' Konfigurasi")
    ptype = get_provider_type("Memory", name)
    if not ptype:
        pytest.skip(f"Memory '{name}' type ")
    from core.utils.memory import create_instance

    return create_instance(ptype, cfg, None)


def test_rag_query_after_save_returns_string() -> None:
    """Simpan query_memory (nomem ). """
    provider = _build_memory_provider()
    msgs = [
        {"role": "user", "content": ""},
        {"role": "assistant", "content": ""},
    ]

    async def run():
        await provider.save_memory(msgs, "rag-session")
        return await provider.query_memory("")

    result = asyncio.run(run())
    assert isinstance(result, str), f"query_memory str, {type(result).__name__}"


def test_rag_query_no_match_returns_empty() -> None:
    """query tidak ditemukan, Pengecualian. """
    provider = _build_memory_provider()

    async def run():
        return await provider.query_memory("tidak ditemukanxyz")

    result = asyncio.run(run())
    assert isinstance(result, str)


def test_rag_empty_query_handled() -> None:
    """ query Pengecualian. """
    provider = _build_memory_provider()

    async def run():
        await provider.save_memory([{"role": "user", "content": ""}], "s")
        return await provider.query_memory("")

    result = asyncio.run(run())
    assert isinstance(result, str)
