"""Memory . 

Mock (Default): data/.config.yaml Konfigurasi provider; 
SDK (mem0ai / powermem Klien) shim, Permintaan. 
Live (``RUN_LIVE_API_TESTS=1``): Memory provider. 

(core/providers/memory/base.py): 
 async save_memory(msgs, session_id=None) -> str
 async query_memory(query: str) -> str

Default selected_module.Memory = nomem(Aktifkan, ). 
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


def _build_provider():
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


def test_memory_provider_constructs_from_config() -> None:
    """ config MemoryProviderBase . """
    provider = _build_provider()
    from core.providers.memory.base import MemoryProviderBase

    assert isinstance(provider, MemoryProviderBase), (
        f"Memory provider Tipe: {type(provider).__name__}"
    )


def test_memory_provider_exposes_save_and_query() -> None:
    """provider save_memory / query_memory. """
    provider = _build_provider()
    assert hasattr(provider, "save_memory"), (
        f"{type(provider).__name__} save_memory "
    )
    assert hasattr(provider, "query_memory"), (
        f"{type(provider).__name__} query_memory "
    )


def test_memory_save_and_query_roundtrip() -> None:
    """save query Pengecualian; nomem None/. """
    provider = _build_provider()
    msgs = [{"role": "user", "content": "test message"}]

    async def run():
        mid = await provider.save_memory(msgs, "test-session")
        result = await provider.query_memory("test")
        return mid, result

    mid, result = asyncio.run(run())
    # nomem "" None; str ID
    assert mid is None or isinstance(mid, str), (
        f"save_memory str None, {type(mid).__name__}"
    )
    assert isinstance(result, str), "query_memory str"
