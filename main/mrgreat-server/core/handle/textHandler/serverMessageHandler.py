import asyncio
import json
from typing import Dict, Any

from core.handle.textMessageHandler import TextMessageHandler
from core.handle.textMessageType import TextMessageType
from core.providers.tools.device_mcp import handle_mcp_message

TAG = __name__

class ServerTextMessageHandler(TextMessageHandler):
    """MCPPesanProses"""

    @property
    def message_type(self) -> TextMessageType:
        return TextMessageType.SERVER

    async def handle(self, conn, msg_json: Dict[str, Any]) -> None:
        # KonfigurasiAPI, Verifikasisecret
        if not conn.read_config_from_api:
            return
        # AmbilpostPermintaansecret
        post_secret = msg_json.get("content", {}).get("secret", "")
        secret = conn.config["manager-api"].get("secret", "")
        # secret, 
        if post_secret != secret:
            await conn.websocket.send(
                json.dumps(
                    {
                        "type": "server",
                        "status": "error",
                        "message": "ServerKunci APIVerifikasiGagal",
                    }
                )
            )
            return
        # PerbaruiKonfigurasi
        if msg_json["action"] == "update_config":
            try:
                # PerbaruiWebSocketServerKonfigurasi
                if not conn.server:
                    await conn.websocket.send(
                        json.dumps(
                            {
                                "type": "server",
                                "status": "error",
                                "message": "AmbilServer",
                                "content": {"action": "update_config"},
                            }
                        )
                    )
                    return

                if not await conn.server.update_config():
                    await conn.websocket.send(
                        json.dumps(
                            {
                                "type": "server",
                                "status": "error",
                                "message": "PerbaruiServerKonfigurasiGagal",
                                "content": {"action": "update_config"},
                            }
                        )
                    )
                    return

                # KirimBerhasilRespons
                await conn.websocket.send(
                    json.dumps(
                        {
                            "type": "server",
                            "status": "success",
                            "message": "KonfigurasiPerbaruiBerhasil",
                            "content": {"action": "update_config"},
                        }
                    )
                )
            except Exception as e:
                conn.logger.bind(tag=TAG).error(f"PerbaruiKonfigurasiGagal: {str(e)}")
                await conn.websocket.send(
                    json.dumps(
                        {
                            "type": "server",
                            "status": "error",
                            "message": f"PerbaruiKonfigurasiGagal: {str(e)}",
                            "content": {"action": "update_config"},
                        }
                    )
                )
        # Muat ulangServer
        elif msg_json["action"] == "restart":
            await conn.handle_restart(msg_json)