import json
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from core.connection import ConnectionHandler
from core.handle.textMessageHandlerRegistry import TextMessageHandlerRegistry

TAG = __name__


class TextMessageProcessor:
    """PesanProses"""

    def __init__(self, registry: TextMessageHandlerRegistry):
        self.registry = registry

    async def process_message(self, conn: "ConnectionHandler", message: str) -> None:
        """ProsesPesan"""
        try:
            # UraiJSONPesan
            msg_json = json.loads(message)

            # ProsesJSONPesan
            if isinstance(msg_json, dict):
                message_type = msg_json.get("type")

                # 
                conn.logger.bind(tag=TAG).info(f"{message_type}Pesan: {message}")

                # AmbilProses
                handler = self.registry.get_handler(message_type)
                if handler:
                    await handler.handle(conn, msg_json)
                else:
                    conn.logger.bind(tag=TAG).error(f"Tidak diketahuiTipePesan: {message}")
            # ProsesPesan
            elif isinstance(msg_json, int):
                conn.logger.bind(tag=TAG).info(f"Pesan: {message}")
                await conn.websocket.send(message)

        except json.JSONDecodeError:
            # JSONPesan
            conn.logger.bind(tag=TAG).error(f"UraiKesalahanPesan: {message}")
            await conn.websocket.send(message)
