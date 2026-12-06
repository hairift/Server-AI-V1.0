"""Proses"""

import json
from typing import Dict, List, Any, Optional
from config.logger import setup_logging
from plugins_func.loadplugins import auto_import_modules

from .base import ToolType
from plugins_func.register import Action, ActionResponse
from .unified_tool_manager import ToolManager
from .server_plugins import ServerPluginExecutor
from .server_mcp import ServerMCPExecutor
from .device_iot import DeviceIoTExecutor
from .device_mcp import DeviceMCPExecutor
from .mcp_endpoint import MCPEndpointExecutor
from core.handle.sendAudioHandle import send_display_message


class UnifiedToolHandler:
    """Proses"""

    def __init__(self, conn):
        self.conn = conn
        self.config = conn.config
        self.logger = setup_logging()

        # Buat
        self.tool_manager = ToolManager(conn)

        # Buat
        self.server_plugin_executor = ServerPluginExecutor(conn)
        self.server_mcp_executor = ServerMCPExecutor(conn)
        self.device_iot_executor = DeviceIoTExecutor(conn)
        self.device_mcp_executor = DeviceMCPExecutor(conn)
        self.mcp_endpoint_executor = MCPEndpointExecutor(conn)

        # Daftar
        self.tool_manager.register_executor(
            ToolType.SERVER_PLUGIN, self.server_plugin_executor
        )
        self.tool_manager.register_executor(
            ToolType.SERVER_MCP, self.server_mcp_executor
        )
        self.tool_manager.register_executor(
            ToolType.DEVICE_IOT, self.device_iot_executor
        )
        self.tool_manager.register_executor(
            ToolType.DEVICE_MCP, self.device_mcp_executor
        )
        self.tool_manager.register_executor(
            ToolType.MCP_ENDPOINT, self.mcp_endpoint_executor
        )

        # Inisialisasi
        self.finish_init = False

    async def _initialize(self):
        """Inisialisasi"""
        try:
            # 
            auto_import_modules("plugins_func.functions")

            # InisialisasiMCP
            await self.server_mcp_executor.initialize()

            # InisialisasiMCP
            await self._initialize_mcp_endpoint()

            # InisialisasiHome Assistant()
            self._initialize_home_assistant()

            self.finish_init = True
            self.logger.debug("ProsesInisialisasi")

            # Daftar
            self.current_support_functions()

        except Exception as e:
            self.logger.error(f"ProsesGagal diinisialisasi: {e}")

    async def _initialize_mcp_endpoint(self):
        """InisialisasiMCP"""
        try:
            from .mcp_endpoint import connect_mcp_endpoint

            # KonfigurasiAmbilMCPURL
            mcp_endpoint_url = self.config.get("mcp_endpoint", "")

            if (
                mcp_endpoint_url
                and "your" not in mcp_endpoint_url.lower()
                and mcp_endpoint_url != "null"
            ):
                self.logger.info(f"sedang InisialisasiMCP: {mcp_endpoint_url}")
                mcp_endpoint_client = await connect_mcp_endpoint(
                    mcp_endpoint_url, self.conn
                )

                if mcp_endpoint_client:
                    # MCPKlienSimpanKoneksi
                    self.conn.mcp_endpoint_client = mcp_endpoint_client
                    self.logger.info("MCPBerhasil diinisialisasi")
                else:
                    self.logger.warning("MCPGagal diinisialisasi")

        except Exception as e:
            self.logger.error(f"InisialisasiMCPGagal: {e}")

    def _initialize_home_assistant(self):
        """InisialisasiHome Assistant"""
        try:
            from plugins_func.functions.hass_init import append_devices_to_prompt

            append_devices_to_prompt(self.conn)
        except ImportError:
            pass  # Kesalahan
        except Exception as e:
            self.logger.error(f"InisialisasiHome AssistantGagal: {e}")

    def get_functions(self) -> List[Dict[str, Any]]:
        """AmbilDeskripsi"""
        return self.tool_manager.get_function_descriptions()

    def current_support_functions(self) -> List[str]:
        """AmbilNamaDaftar"""
        func_names = self.tool_manager.get_supported_tool_names()
        self.logger.info(f"Daftar: {func_names}")
        return func_names

    def upload_functions_desc(self):
        """DeskripsiDaftar"""
        self.tool_manager.refresh_tools()
        self.logger.info("DeskripsiDaftar")

    def has_tool(self, tool_name: str) -> bool:
        """"""
        return self.tool_manager.has_tool(tool_name)

    async def handle_llm_function_call(
        self, conn, function_call_data: Dict[str, Any], speaker=None
    ) -> Optional[ActionResponse]:
        """ProsesLLM. speaker: . """
        try:
            # Proses
            if "function_calls" in function_call_data:
                responses = []
                for call in function_call_data["function_calls"]:
                    result = await self.tool_manager.execute_tool(
                        call["name"], call.get("arguments", {}), speaker=speaker
                    )
                    responses.append(result)
                return self._combine_responses(responses)

            # Proses
            function_name = function_call_data["name"]
            arguments = function_call_data.get("arguments", {})

            # arguments, UraiJSON
            if isinstance(arguments, str):
                try:
                    arguments = json.loads(arguments) if arguments else {}
                except json.JSONDecodeError:
                    self.logger.error(f"UraiParameter: {arguments}")
                    return ActionResponse(
                        action=Action.ERROR,
                        response="UraiParameter",
                    )

            self.logger.debug(f": {function_name}, Parameter: {arguments}")

            # KirimPesanPerangkat
            try:
                await send_display_message(self.conn, f"% {function_name}")
            except Exception as e:
                self.logger.warning(f"KirimPesanGagal: {e}")

            # 
            result = await self.tool_manager.execute_tool(
                function_name, arguments, speaker=speaker
            )
            return result

        except Exception as e:
            self.logger.error(f"Prosesfunction callKesalahan: {e}")
            return ActionResponse(action=Action.ERROR, response=str(e))

    def _combine_responses(self, responses: List[ActionResponse]) -> ActionResponse:
        """Respons"""
        if not responses:
            return ActionResponse(action=Action.NONE, response="Respons")

        # Kesalahan, Kesalahan
        for response in responses:
            if response.action == Action.ERROR:
                return response

        # BerhasilRespons
        contents = []
        responses_text = []

        for response in responses:
            if response.content:
                contents.append(response.content)
            if response.response:
                responses_text.append(response.response)

        # Tipe
        final_action = Action.RESPONSE
        for response in responses:
            if response.action == Action.REQLLM:
                final_action = Action.REQLLM
                break

        return ActionResponse(
            action=final_action,
            result="; ".join(contents) if contents else None,
            response="; ".join(responses_text) if responses_text else None,
        )

    async def register_iot_tools(self, descriptors: List[Dict[str, Any]]):
        """DaftarIoTPerangkat"""
        self.device_iot_executor.register_iot_tools(descriptors)
        self.tool_manager.refresh_tools()
        self.logger.info(f"Daftar{len(descriptors)}IoTPerangkat")

    def get_tool_statistics(self) -> Dict[str, int]:
        """Ambil"""
        return self.tool_manager.get_tool_statistics()

    async def cleanup(self):
        """"""
        try:
            await self.server_mcp_executor.cleanup()

            # MCPKoneksi
            if (
                hasattr(self.conn, "mcp_endpoint_client")
                and self.conn.mcp_endpoint_client
            ):
                await self.conn.mcp_endpoint_client.close()

            self.logger.info("Proses")
        except Exception as e:
            self.logger.error(f"ProsesGagal: {e}")
