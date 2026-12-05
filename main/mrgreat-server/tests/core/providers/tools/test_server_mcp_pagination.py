""" MCP Inisialisasi tools/list . """
from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager
from unittest.mock import Mock

import anyio
import pytest
from mcp import ClientSession
from mcp.types import ListToolsResult, Tool

from core.providers.tools.server_mcp import mcp_client


def _page(names, next_cursor=None):
    return ListToolsResult(
        tools=[Tool(name=name, description=name,
                    input_schema={"type": "object", "properties": {}})
               for name in names],
        next_cursor=next_cursor,
    )


def _session_fixture(monkeypatch, pages, exit_gate=None):
    """pages {: Hasil}, TerimaHasil. 

 exit_gate , Keluar, "worker ". 
 """
    requests = []
    resolve = pages if callable(pages) else pages.__getitem__

    class Session(ClientSession):
        async def __aenter__(self):
            return self

        async def __aexit__(self, *_args):
            if exit_gate is not None:
                await exit_gate.wait()

        async def initialize(self):
            pass

        async def send_request(self, request, response_type, **_kwargs):
            cursor = request.params.cursor if request.params else None
            requests.append(cursor)
            result = resolve(cursor)
            if isinstance(result, Exception):
                raise result
            return result

    @asynccontextmanager
    async def transport(_params):
        send, receive = anyio.create_memory_object_stream(10)
        async with send, receive:
            yield receive, send

    monkeypatch.setattr(mcp_client, "ClientSession", Session)
    monkeypatch.setattr(mcp_client, "stdio_client", transport)
    monkeypatch.setattr(mcp_client, "setup_logging", Mock())
    return requests


@pytest.mark.parametrize("pages,expected_cursors,expected_names", [
    ({None: _page(["first", "last.tool"])},
     [None], ["first", "last_tool"]),
    ({None: _page(["first"], "page2"),
      "page2": _page(["last.tool"])},
     [None, "page2"], ["first", "last_tool"]),
    ({None: _page(["first"], "page2"),
      "page2": _page([], "page3"),
      "page3": _page(["last.tool"])},
     [None, "page2", "page3"], ["first", "last_tool"]),
    # , None : Permintaan
    ({None: _page(["first"], "")},
     [None], ["first"]),
    ({None: _page([])}, [None], []),
])
def test_initialization_registers_all_pages(
    monkeypatch, pages, expected_cursors, expected_names
):
    requests = _session_fixture(monkeypatch, pages)

    async def run():
        client = mcp_client.ServerMCPClient({"command": "fixture"})
        try:
            await asyncio.wait_for(client.initialize(), timeout=2)
            assert client.is_connected()
            assert requests == expected_cursors
            assert list(client.tools_dict) == expected_names
            assert [tool["function"]["name"]
                    for tool in client.get_available_tools()] == expected_names
            if "last_tool" in expected_names:
                assert client.name_mapping["last_tool"] == "last.tool"
        finally:
            await client.cleanup()

    asyncio.run(run())


def test_page_error_fails_initialization(monkeypatch):
    """Gagal, Daftar. """
    _session_fixture(monkeypatch, {None: _page(["first"], "page2"),
                                   "page2": RuntimeError("page unavailable")})

    async def run():
        client = mcp_client.ServerMCPClient({"command": "fixture"})
        try:
            with pytest.raises(RuntimeError):
                await asyncio.wait_for(client.initialize(), timeout=2)
            assert not client.is_connected()
            assert client.get_available_tools() == []
        finally:
            await client.cleanup()

    asyncio.run(run())


def test_failure_reported_while_worker_still_unwinding(monkeypatch):
    """worker , initialize() Gagal. """
    gate = asyncio.Event()
    _session_fixture(monkeypatch, {None: _page(["first"], "page2"),
                                   "page2": RuntimeError("page unavailable")},
                     exit_gate=gate)

    async def run():
        client = mcp_client.ServerMCPClient({"command": "fixture"})
        try:
            with pytest.raises(RuntimeError):
                await asyncio.wait_for(client.initialize(), timeout=2)
            # worker , Pengecualian done() 
            assert not client._worker_task.done()
        finally:
            gate.set()
            await client.cleanup()

    asyncio.run(run())


def test_repeated_cursor_keeps_collected_pages(monkeypatch):
    """Daftar, Server. """
    requests = _session_fixture(monkeypatch, {None: _page(["first"], "page2"),
                                              "page2": _page([], "page2")})

    async def run():
        client = mcp_client.ServerMCPClient({"command": "fixture"})
        try:
            await asyncio.wait_for(client.initialize(), timeout=2)
            assert requests == [None, "page2"]
            assert list(client.tools_dict) == ["first"]
        finally:
            await client.cleanup()

    asyncio.run(run())


def test_pagination_respects_time_budget(monkeypatch):
    """WaktuDaftar, ServerHabis waktu. """
    monkeypatch.setattr(mcp_client, "TOOL_LIST_TIME_BUDGET", 0)
    requests = _session_fixture(monkeypatch, {None: _page(["first"], "page2"),
                                              "page2": _page(["last.tool"])})

    async def run():
        client = mcp_client.ServerMCPClient({"command": "fixture"})
        try:
            await asyncio.wait_for(client.initialize(), timeout=2)
            assert requests == [None]
            assert list(client.tools_dict) == ["first"]
        finally:
            await client.cleanup()

    asyncio.run(run())


def test_pagination_stops_at_page_cap(monkeypatch):
    """Server, , . """
    counter = {"n": 0}

    def resolve(_cursor):
        counter["n"] += 1
        return _page([f"tool{counter['n']}"], str(counter["n"]))

    requests = _session_fixture(monkeypatch, resolve)

    async def run():
        client = mcp_client.ServerMCPClient({"command": "fixture"})
        try:
            await asyncio.wait_for(client.initialize(), timeout=10)
            assert len(requests) == mcp_client.MAX_TOOL_LIST_PAGES
            assert len(client.tools_dict) == mcp_client.MAX_TOOL_LIST_PAGES
        finally:
            await client.cleanup()

    asyncio.run(run())
