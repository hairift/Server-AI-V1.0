"""MCPKlien"""

from __future__ import annotations

from datetime import timedelta
import asyncio
import os
import shutil
import concurrent.futures
from contextlib import AsyncExitStack
from typing import Optional, List, Dict, Any

import httpx as httpx2
try:
    from mcp import ClientSession, StdioServerParameters, Implementation
    from mcp.types import PaginatedRequestParams
    from mcp.client.session import SamplingFnT, ElicitationFnT, ListRootsFnT, LoggingFnT, MessageHandlerFnT
    from mcp.client.stdio import stdio_client
    from mcp.client.sse import sse_client
    from mcp.client.streamable_http import streamable_http_client
    try:
        from mcp.shared.dispatcher import ProgressFnT
    except ImportError:
        try:
            from mcp.shared.session import ProgressFnT
        except ImportError:
            ProgressFnT = Any
except Exception:
    ClientSession = StdioServerParameters = Implementation = PaginatedRequestParams = Any
    SamplingFnT = ElicitationFnT = ListRootsFnT = LoggingFnT = MessageHandlerFnT = ProgressFnT = Any
    stdio_client = sse_client = streamable_http_client = None

from config.logger import setup_logging
from core.utils.util import sanitize_tool_name

TAG = __name__

# mcp SDK _RELIST_PAGE_CAP ; Server
MAX_TOOL_LIST_PAGES = 100

# Waktu(), _init_server 10 Habis waktu
TOOL_LIST_TIME_BUDGET = 8.0


class ServerMCPClient:
    """MCPKlien, KoneksiMCP"""

    def __init__(self, config: Dict[str, Any]):
        """InisialisasiMCPKlien

 Args:
 config: MCPKonfigurasiKamus
 """
        self.logger = setup_logging()
        self.config = config

        self._worker_task: Optional[asyncio.Task] = None
        self._init_error: Optional[Exception] = None
        self._ready_evt = asyncio.Event()
        self._shutdown_evt = asyncio.Event()

        self.session: Optional[ClientSession] = None
        self.tools: List = []  # 
        self.tools_dict: Dict[str, Any] = {}
        self.name_mapping: Dict[str, str] = {}

    async def initialize(self, read_timeout_seconds: timedelta | None = None,
             sampling_callback: SamplingFnT | None = None,
             elicitation_callback: ElicitationFnT | None = None,
             list_roots_callback: ListRootsFnT | None = None,
             logging_callback: LoggingFnT | None = None,
             message_handler: MessageHandlerFnT | None = None,
             client_info: Implementation | None = None):
        """InisialisasiMCPKlienKoneksi"""
        if self._worker_task:
            return

        self._init_error = None
        self._worker_task = asyncio.create_task(
            self._worker(read_timeout_seconds=read_timeout_seconds,
                        sampling_callback=sampling_callback,
                        elicitation_callback=elicitation_callback,
                        list_roots_callback=list_roots_callback,
                        logging_callback=logging_callback,
                        message_handler=message_handler,
                        client_info=client_info), name="ServerMCPClientWorker"
        )
        await self._ready_evt.wait()

        # _worker_task.done() : await, Tugas
        if self._init_error is not None:
            raise self._init_error

        self.logger.bind(tag=TAG).info(
            f"MCPKlienKoneksi, : {[name for name in self.name_mapping.values()]}"
        )

    async def cleanup(self):
        """MCPKlien"""
        if not self._worker_task:
            return

        self._shutdown_evt.set()
        try:
            await asyncio.wait_for(self._worker_task, timeout=20)
        except (asyncio.TimeoutError, Exception) as e:
            self.logger.bind(tag=TAG).error(f"MCPKlienTutupKesalahan: {e}")
        finally:
            self._worker_task = None

    def has_tool(self, name: str) -> bool:
        """

 Args:
 name: Nama

 Returns:
 bool: 
 """
        return name in self.tools_dict

    def get_available_tools(self) -> List[Dict[str, Any]]:
        """Ambil

 Returns:
 List[Dict[str, Any]]: Daftar
 """
        return [
            {
                "type": "function",
                "function": {
                    "name": name,
                    "description": tool.description,
                    "parameters": tool.input_schema,
                },
            }
            for name, tool in self.tools_dict.items()
        ]

    async def call_tool(self, name: str, arguments: dict, read_timeout_seconds: timedelta | None = None, progress_callback: ProgressFnT | None = None, *, meta: dict[str, Any] | None = None) -> Any:
        """

 Args:
 name: Nama
 arguments: Parameter
 read_timeout_seconds:
 progress_callback: 
 meta:

 Returns:
 Any: Hasil

 Raises:
 RuntimeError: KlienInisialisasi
 """
        if not self.session:
            raise RuntimeError("MCPKlienInisialisasi")

        real_name = self.name_mapping.get(name, name)
        loop = self._worker_task.get_loop()
        coro = self.session.call_tool(real_name, arguments=arguments, read_timeout_seconds=read_timeout_seconds, progress_callback=progress_callback, meta=meta)

        if loop is asyncio.get_running_loop():
            return await coro

        fut: concurrent.futures.Future = asyncio.run_coroutine_threadsafe(coro, loop)
        return await asyncio.wrap_future(fut)

    def is_connected(self) -> bool:
        """MCPKlienKoneksi

 Returns:
 bool: KlienKoneksi, True, False
 """
        # Tugas
        if self._worker_task is None:
            return False

        # Tugas
        if self._worker_task.done():
            return False

        # 
        if self.session is None:
            return False

        # , Koneksi
        return True

    async def _worker(self, read_timeout_seconds: timedelta | None = None,
             sampling_callback: SamplingFnT | None = None,
             elicitation_callback: ElicitationFnT | None = None,
             list_roots_callback: ListRootsFnT | None = None,
             logging_callback: LoggingFnT | None = None,
             message_handler: MessageHandlerFnT | None = None,
             client_info: Implementation | None = None):
        """MCPKlien"""
        async with AsyncExitStack() as stack:
            try:
                # StdioClient
                if "command" in self.config:
                    cmd = (
                        shutil.which("npx")
                        if self.config["command"] == "npx"
                        else self.config["command"]
                    )
                    env = {**os.environ, **self.config.get("env", {})}
                    params = StdioServerParameters(
                        command=cmd,
                        args=self.config.get("args", []),
                        env=env,
                    )
                    stdio_r, stdio_w = await stack.enter_async_context(
                        stdio_client(params)
                    )
                    read_stream, write_stream = stdio_r, stdio_w

                # SSEClient
                elif "url" in self.config:
                    headers = dict(self.config.get("headers", {}))
                    # TODO 
                    if "API_ACCESS_TOKEN" in self.config:
                        headers["Authorization"] = f"Bearer {self.config['API_ACCESS_TOKEN']}"
                        self.logger.bind(tag=TAG).warning(f"sedang Konfigurasi API_ACCESS_TOKEN , Silakan .mcp_server_settings.jsonAPI_ACCESS_TOKENheaders, 'Authorization': 'Bearer API_ACCESS_TOKEN'")
                   
                    # transportTipeKlien, DefaultSSE
                    transport_type = self.config.get("transport", "sse")

                    if transport_type == "streamable-http" or transport_type == "http":
                        # Streamable HTTP 
                        # mcp 2.x: headers/timeout http_client , 3 2 
                        http_client = httpx2.AsyncClient(
                            headers=headers,
                            timeout=httpx2.Timeout(
                                self.config.get("timeout", 30),
                                read=self.config.get("sse_read_timeout", 60 * 5),
                            ),
                        )
                        stack.push_async_callback(http_client.aclose)

                        http_r, http_w = await stack.enter_async_context(
                            streamable_http_client(
                                url=self.config["url"],
                                http_client=http_client,
                                terminate_on_close=self.config.get("terminate_on_close", True),
                            )
                        )
                        read_stream, write_stream = http_r, http_w
                    else:
                        # SSE 
                        sse_r, sse_w = await stack.enter_async_context(
                            sse_client(
                                url=self.config["url"],
                                headers=headers,
                                timeout=self.config.get("timeout", 5),
                                sse_read_timeout=self.config.get("sse_read_timeout", 60 * 5)
                            )
                        )
                        read_stream, write_stream = sse_r, sse_w

                else:
                    raise ValueError("MCPKlienKonfigurasi'command''url'")

                self.session = await stack.enter_async_context(
                    ClientSession(
                        read_stream=read_stream,
                        write_stream=write_stream,
                        read_timeout_seconds=read_timeout_seconds,
                        sampling_callback=sampling_callback,
                        elicitation_callback=elicitation_callback,
                        list_roots_callback=list_roots_callback,
                        logging_callback=logging_callback,
                        message_handler=message_handler,
                        client_info=client_info
                    )
                )
                await self.session.initialize()

                # nextCursor Daftar
                self.tools = []
                cursor = None
                seen_cursors = set()
                loop = asyncio.get_running_loop()
                deadline = loop.time() + TOOL_LIST_TIME_BUDGET
                for _ in range(MAX_TOOL_LIST_PAGES):
                    params = (PaginatedRequestParams(cursor=cursor)
                              if cursor else None)
                    page = await self.session.list_tools(params=params)
                    self.tools.extend(page.tools)
                    cursor = page.next_cursor
                    # (None "")
                    if not cursor:
                        break
                    if cursor in seen_cursors:
                        # Server, 
                        self.logger.bind(tag=TAG).warning(
                            f"MCPDaftar, Ambil {len(self.tools)} Daftar"
                        )
                        break
                    seen_cursors.add(cursor)
                    if loop.time() >= deadline:
                        self.logger.bind(tag=TAG).warning(
                            f"MCPDaftar {TOOL_LIST_TIME_BUDGET:g} , "
                            f"Ambil {len(self.tools)} Daftar"
                        )
                        break
                else:
                    self.logger.bind(tag=TAG).warning(
                        f"MCPDaftar {MAX_TOOL_LIST_PAGES} , , "
                        f"Ambil {len(self.tools)} "
                    )
                for t in self.tools:
                    sanitized = sanitize_tool_name(t.name)
                    self.tools_dict[sanitized] = t
                    self.name_mapping[sanitized] = t.name

                self._ready_evt.set()

                # Tutup
                await self._shutdown_evt.wait()

            except Exception as e:
                self.logger.bind(tag=TAG).error(f"MCPKlienKesalahan: {e}")
                # Gagal, initialize() 
                self._init_error = e
                self._ready_evt.set()
                raise
