"""PerangkatMCPKlien"""

import json
import asyncio
import re
from core.utils.util import get_vision_url
from core.utils.auth import AuthToken
from config.logger import setup_logging
from .mcp_client import MCPClient
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from core.connection import ConnectionHandler

TAG = __name__
logger = setup_logging()

async def send_mcp_message(conn: "ConnectionHandler", payload: dict):
    """Helper to send MCP messages, encapsulating common logic."""
    if not conn.features.get("mcp"):
        logger.bind(tag=TAG).warning("Klientidak didukungMCP, KirimMCPPesan")
        return

    message = json.dumps({"type": "mcp", "payload": payload})

    try:
        await conn.websocket.send(message)
        logger.bind(tag=TAG).debug(f"BerhasilKirimMCPPesan: {message}")
    except Exception as e:
        logger.bind(tag=TAG).error(f"KirimMCPPesanGagal: {e}")


async def handle_mcp_message(
    conn: "ConnectionHandler", mcp_client: MCPClient, payload: dict
):
    """ProsesMCPPesan,Inisialisasi, DaftarRespons"""
    logger.bind(tag=TAG).debug(f"ProsesMCPPesan: {str(payload)[:100]}")

    if not isinstance(payload, dict):
        logger.bind(tag=TAG).error("MCPPesanpayloadFormatKesalahan")
        return

    # Handle result
    if "result" in payload:
        result = payload["result"]
        msg_id = int(payload.get("id", 0))

        # Check for tool call response first
        if msg_id in mcp_client.call_results:
            logger.bind(tag=TAG).debug(
                f"Respons, ID: {msg_id}, Hasil: {result}"
            )
            await mcp_client.resolve_call_result(msg_id, result)
            return

        if msg_id == 1:  # mcpInitializeID
            logger.bind(tag=TAG).debug("MCPInisialisasiRespons")
            server_info = result.get("serverInfo")
            if isinstance(server_info, dict):
                name = server_info.get("name")
                version = server_info.get("version")
                logger.bind(tag=TAG).debug(
                    f"KlienMCPServer: name={name}, version={version}"
                )
            return

        elif msg_id == 2:  # mcpToolsListID
            logger.bind(tag=TAG).debug("MCPDaftarRespons")
            if isinstance(result, dict) and "tools" in result:
                tools_data = result["tools"]
                if not isinstance(tools_data, list):
                    logger.bind(tag=TAG).error("DaftarFormatKesalahan")
                    return

                logger.bind(tag=TAG).info(
                    f"KlienPerangkat: {len(tools_data)}"
                )

                for i, tool in enumerate(tools_data):
                    if not isinstance(tool, dict):
                        continue

                    name = tool.get("name", "")
                    description = tool.get("description", "")
                    input_schema = {"type": "object", "properties": {}, "required": []}

                    if "inputSchema" in tool and isinstance(tool["inputSchema"], dict):
                        schema = tool["inputSchema"]
                        input_schema["type"] = schema.get("type", "object")
                        input_schema["properties"] = schema.get("properties", {})
                        input_schema["required"] = [
                            s for s in schema.get("required", []) if isinstance(s, str)
                        ]

                    new_tool = {
                        "name": name,
                        "description": description,
                        "inputSchema": input_schema,
                    }
                    await mcp_client.add_tool(new_tool)
                    logger.bind(tag=TAG).debug(f"Klien #{i+1}: {name}")

                # DeskripsiNama
                for tool_data in mcp_client.tools.values():
                    if "description" in tool_data:
                        description = tool_data["description"]
                        # Nama
                        for (
                            sanitized_name,
                            original_name,
                        ) in mcp_client.name_mapping.items():
                            description = description.replace(
                                original_name, sanitized_name
                            )
                        tool_data["description"] = description

                next_cursor = result.get("nextCursor", "")
                if next_cursor:
                    logger.bind(tag=TAG).debug(f", nextCursor: {next_cursor}")
                    await send_mcp_tools_list_continue_request(conn, next_cursor)
                else:
                    await mcp_client.set_ready(True)
                    logger.bind(tag=TAG).debug("Ambil, MCPKlien")

                    # Cache, MCPDaftar
                    if hasattr(conn, "func_handler") and conn.func_handler:
                        conn.func_handler.tool_manager.refresh_tools()
                        conn.func_handler.current_support_functions()
            return

    # Handle method calls (requests from the client)
    elif "method" in payload:
        method = payload["method"]
        logger.bind(tag=TAG).info(f"MCPKlienPermintaan: {method}")

    elif "error" in payload:
        error_data = payload["error"]
        error_msg = error_data.get("message", "Tidak diketahuiKesalahan")
        logger.bind(tag=TAG).error(f"MCPKesalahanRespons: {error_msg}")

        msg_id = int(payload.get("id", 0))
        if msg_id in mcp_client.call_results:
            await mcp_client.reject_call_result(
                msg_id, Exception(f"MCPKesalahan: {error_msg}")
            )


async def send_mcp_initialize_message(conn: "ConnectionHandler"):
    """KirimMCPInisialisasiPesan"""

    vision_url = get_vision_url(conn.config)

    # Kunci APItoken
    auth = AuthToken(conn.config["server"]["auth_key"])
    token = auth.generate_token(conn.headers.get("device-id"))

    vision = {
        "url": vision_url,
        "token": token,
    }

    payload = {
        "jsonrpc": "2.0",
        "id": 1,  # mcpInitializeID
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {
                "roots": {"listChanged": True},
                "sampling": {},
                "vision": vision,
            },
            "clientInfo": {
                "name": "MrGreatClient",
                "version": "1.0.0",
            },
        },
    }
    logger.bind(tag=TAG).debug("KirimMCPInisialisasiPesan")
    await send_mcp_message(conn, payload)


async def send_mcp_tools_list_request(conn: "ConnectionHandler"):
    """KirimMCPDaftarPermintaan"""
    payload = {
        "jsonrpc": "2.0",
        "id": 2,  # mcpToolsListID
        "method": "tools/list",
    }
    logger.bind(tag=TAG).debug("KirimMCPDaftarPermintaan")
    await send_mcp_message(conn, payload)


async def send_mcp_tools_list_continue_request(conn: "ConnectionHandler", cursor: str):
    """KirimcursorMCPDaftarPermintaan"""
    payload = {
        "jsonrpc": "2.0",
        "id": 2,  # mcpToolsListID (same ID for continuation)
        "method": "tools/list",
        "params": {"cursor": cursor},
    }
    logger.bind(tag=TAG).info(f"KirimcursorMCPDaftarPermintaan: {cursor}")
    await send_mcp_message(conn, payload)


async def call_mcp_tool(
    conn: "ConnectionHandler",
    mcp_client: MCPClient,
    tool_name: str,
    args: str = "{}",
    timeout: int = 30,
):
    """
 , Respons
 """
    if not await mcp_client.is_ready():
        raise RuntimeError("MCPKlien")

    if not mcp_client.has_tool(tool_name):
        raise ValueError(f" {tool_name} tidak ditemukan")

    tool_call_id = await mcp_client.get_next_id()
    result_future = asyncio.Future()
    await mcp_client.register_call_result_future(tool_call_id, result_future)

    # ProsesParameter
    try:
        if isinstance(args, str):
            # JSON
            if not args.strip():
                arguments = {}
            else:
                try:
                    # Urai
                    arguments = json.loads(args)
                except json.JSONDecodeError:
                    # UraiGagal, JSON
                    try:
                        # JSON
                        json_objects = re.findall(r"\{[^{}]*\}", args)
                        if len(json_objects) > 1:
                            # JSON
                            merged_dict = {}
                            for json_str in json_objects:
                                try:
                                    obj = json.loads(json_str)
                                    if isinstance(obj, dict):
                                        merged_dict.update(obj)
                                except json.JSONDecodeError:
                                    continue
                            if merged_dict:
                                arguments = merged_dict
                            else:
                                raise ValueError(f"UraiJSON: {args}")
                        else:
                            raise ValueError(f"ParameterJSONUraiGagal: {args}")
                    except Exception as e:
                        logger.bind(tag=TAG).error(
                            f"ParameterJSONUraiGagal: {str(e)}, Parameter: {args}"
                        )
                        raise ValueError(f"ParameterJSONUraiGagal: {str(e)}")
        elif isinstance(args, dict):
            arguments = args
        else:
            raise ValueError(f"ParameterTipeKesalahan, Kamus, Tipe: {type(args)}")

        # ParameterKamusTipe
        if not isinstance(arguments, dict):
            raise ValueError(f"ParameterKamusTipe, Tipe: {type(arguments)}")

    except Exception as e:
        if not isinstance(e, ValueError):
            raise ValueError(f"ParameterProsesGagal: {str(e)}")
        raise e

    actual_name = mcp_client.name_mapping.get(tool_name, tool_name)
    payload = {
        "jsonrpc": "2.0",
        "id": tool_call_id,
        "method": "tools/call",
        "params": {"name": actual_name, "arguments": arguments},
    }

    logger.bind(tag=TAG).info(f"KirimKlienmcpPermintaan: {actual_name}, Parameter: {args}")
    await send_mcp_message(conn, payload)

    try:
        # Wait for response or timeout
        raw_result = await asyncio.wait_for(result_future, timeout=timeout)
        logger.bind(tag=TAG).info(
            f"Klienmcp {actual_name} Berhasil, Hasil: {raw_result}"
        )

        if isinstance(raw_result, dict):
            if raw_result.get("isError") is True:
                error_msg = raw_result.get(
                    "error", "Kesalahan, Kesalahan"
                )
                raise RuntimeError(f"Kesalahan: {error_msg}")

            content = raw_result.get("content")
            if isinstance(content, list) and len(content) > 0:
                if isinstance(content[0], dict) and "text" in content[0]:
                    # Teks, JSONUrai
                    return content[0]["text"]
        # HasilFormat, 
        return str(raw_result)
    except asyncio.TimeoutError:
        await mcp_client.cleanup_call_result(tool_call_id)
        raise TimeoutError("Permintaan habis waktu")
    except Exception as e:
        await mcp_client.cleanup_call_result(tool_call_id)
        raise e
