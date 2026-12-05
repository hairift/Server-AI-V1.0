import json
import time
from typing import Dict, Any

from core.handle.textMessageHandler import TextMessageHandler
from core.handle.textMessageType import TextMessageType

TAG = __name__


class PingMessageHandler(TextMessageHandler):
    """PingPesanProses, WebSocketKoneksi"""

    @property
    def message_type(self) -> TextMessageType:
        return TextMessageType.PING

    async def handle(self, conn, msg_json: Dict[str, Any]) -> None:
        """
 ProsesPINGPesan, KirimPONGRespons
 PesanFormat: {"type": "ping"}
 Args:
 conn: WebSocketKoneksi
 msg_json: PINGPesanJSONData
 """
        # AktifWebSocket
        enable_websocket_ping = conn.config.get("enable_websocket_ping", False)
        if not enable_websocket_ping:
            conn.logger.debug(f"WebSocketAktif, PINGPesan")
            return

        try:
            conn.logger.debug(f"PINGPesan, KirimPONGRespons")
            conn.last_activity_time = time.time() * 1000
            # PONGResponsPesan
            pong_message = {
                "type": "pong",
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()),
            }

            # KirimPONGRespons
            await conn.websocket.send(json.dumps(pong_message))

        except Exception as e:
            conn.logger.error(f"ProsesPINGPesanKesalahan: {e}")
