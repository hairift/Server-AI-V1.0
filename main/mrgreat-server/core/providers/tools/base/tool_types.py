"""Tipe"""

from enum import Enum

from dataclasses import dataclass
from typing import Any, Dict, Optional
from plugins_func.register import Action


class ToolType(Enum):
    """Tipe"""

    SERVER_PLUGIN = "server_plugin"  # 
    SERVER_MCP = "server_mcp"  # MCP
    DEVICE_IOT = "device_iot"  # PerangkatIoT
    DEVICE_MCP = "device_mcp"  # PerangkatMCP
    MCP_ENDPOINT = "mcp_endpoint"  # MCP


@dataclass
class ToolDefinition:
    """"""

    name: str  # Nama
    description: Dict[str, Any]  # Deskripsi(OpenAIFormat)
    tool_type: ToolType  # Tipe
    parameters: Optional[Dict[str, Any]] = None  # Parameter
