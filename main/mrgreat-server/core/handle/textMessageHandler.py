from abc import abstractmethod, ABC
from typing import Dict, Any

from core.handle.textMessageType import TextMessageType

TAG = __name__


class TextMessageHandler(ABC):
    """PesanProses"""

    @abstractmethod
    async def handle(self, conn, msg_json: Dict[str, Any]) -> None:
        """ProsesPesan"""
        pass

    @property
    @abstractmethod
    def message_type(self) -> TextMessageType:
        """ProsesPesanTipe"""
        pass
