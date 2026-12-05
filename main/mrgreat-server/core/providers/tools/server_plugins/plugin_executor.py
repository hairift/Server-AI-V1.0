""""""

import asyncio
import functools
from concurrent.futures import ThreadPoolExecutor
from typing import Dict, Any, TYPE_CHECKING

if TYPE_CHECKING:
    from core.connection import ConnectionHandler
from ..base import ToolType, ToolDefinition, ToolExecutor
from plugins_func.register import all_function_registry, module_func_map, Action, ActionResponse

# Thread: asyncio Default(DNS Urai, ASR, initialize_modules ), 
# Default DNS UraiKoneksi. 
_PLUGIN_POOL = ThreadPoolExecutor(max_workers=8, thread_name_prefix="plugin")


class ServerPluginExecutor(ToolExecutor):
    """"""

    def __init__(self, conn: "ConnectionHandler"):
        self.conn = conn
        self.config = conn.config

    async def execute(
        self, conn: "ConnectionHandler", tool_name: str, arguments: Dict[str, Any], speaker=None
    ) -> ActionResponse:
        """"""
        func_item = all_function_registry.get(tool_name)
        if not func_item:
            return ActionResponse(
                action=Action.NOTFOUND, response=f" {tool_name} tidak ditemukan"
            )

        try:
            # Tipe
            func_type = getattr(func_item, "type", None)
            if func_type is not None and func_type.code in [3, 4, 5]:
                # CHANGE_SYS_PROMPT, SYSTEM_CTL, IOT_CTL (connParameter)
                call = functools.partial(func_item.func, conn, **arguments)
            else:  # WAIT conn( type )
                call = functools.partial(func_item.func, **arguments)

            if asyncio.iscoroutinefunction(func_item.func):
                result = await call()
            else:
                # loop Thread, Thread. 
                result = await asyncio.get_running_loop().run_in_executor(_PLUGIN_POOL, call)
                # 
                if asyncio.iscoroutine(result):
                    result = await result

            return result

        except Exception as e:
            return ActionResponse(
                action=Action.ERROR,
                response=str(e),
            )

    def _expand_plugin_names(self, config_functions):
        """. 

 function BerkasDaftar @register_function, 
 Konfigurasi(Berkas), Daftar. 
 """
        if not isinstance(config_functions, list):
            try:
                config_functions = list(config_functions)
            except TypeError:
                return []

        expanded = []
        for name in config_functions:
            if name in module_func_map:
                # , Daftar
                expanded.extend(module_func_map[name])
            elif name in all_function_registry:
                # , 
                expanded.append(name)
            else:
                # Tidak diketahuiNama, ( MCP )
                expanded.append(name)
        return expanded

    def _get_plugin_description(self, func_name):
        """AmbilDeskripsi, , . """
        plugins = self.config.get("plugins", {})
        # 
        if func_name in plugins:
            return plugins[func_name].get("description", "")
        # module_func_map 
        for module_name, func_names in module_func_map.items():
            if func_name in func_names and module_name in plugins:
                return plugins[module_name].get("description", "")
        return ""

    def get_tools(self) -> Dict[str, ToolDefinition]:
        """AmbilDaftar"""
        tools = {}

        # Ambil
        necessary_functions = ["handle_exit_intent", "get_lunar"]

        # AmbilKonfigurasi
        config_functions = self.config["Intent"][
            self.config["selected_module"]["Intent"]
        ].get("functions", [])

        # ()
        config_functions = self._expand_plugin_names(config_functions)

        # 
        all_required_functions = list(set(necessary_functions + config_functions))

        for func_name in all_required_functions:
            func_item = all_function_registry.get(func_name)
            if func_item:
                # DaftarAmbilDeskripsi()
                fun_description = self._get_plugin_description(func_name)
                if fun_description is not None and len(fun_description) > 0:
                    if "function" in func_item.description and isinstance(
                        func_item.description["function"], dict
                    ):
                        func_item.description["function"][
                            "description"
                        ] = fun_description

                # : KonfigurasiPerbaruiParameterDeskripsi
                if func_name == "get_news_from_newsnow":
                    self._init_news_source_description(func_item, func_name)

                tools[func_name] = ToolDefinition(
                    name=func_name,
                    description=func_item.description,
                    tool_type=ToolType.SERVER_PLUGIN,
                )

        return tools

    def has_tool(self, tool_name: str) -> bool:
        """"""
        return tool_name in all_function_registry

    def _init_news_source_description(self, func_item, func_name):
        """KoneksiKonfigurasiInisialisasiParameterDeskripsi"""
        news_sources = (
            self.config.get("plugins", {})
            .get(func_name, {})
            .get("news_sources", "")
        )
        if not news_sources:
            news_sources = ";;"
        sources_str = news_sources.replace(";", "、")
        try:
            func_item.description["function"]["parameters"]["properties"]["source"][
                "description"
            ] = f"Nama, {sources_str}. Parameter, Default"
        except (KeyError, TypeError):
            pass
