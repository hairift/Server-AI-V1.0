import requests
from requests.exceptions import RequestException
from config.logger import setup_logging
from core.providers.llm.base import LLMProviderBase

TAG = __name__
logger = setup_logging()


class LLMProvider(LLMProviderBase):
    def __init__(self, config):
        self.agent_id = config.get("agent_id")  # agent_id
        self.api_key = config.get("api_key")
        self.base_url = config.get("base_url", config.get("url"))  # Default base_url
        self.api_url = f"{self.base_url}/api/conversation/process"  # API URL

    def response(self, session_id, dialogue, **kwargs):
        # home assistant, mrgreat ai, Penggunahome assistant

        # role 'user' content
        input_text = None
        if isinstance(dialogue, list):  # dialogue Daftar
            # , role 'user' Pesan
            for message in reversed(dialogue):
                if message.get("role") == "user":  # role 'user' Pesan
                    input_text = message.get("content", "")
                    break  # Keluar

        # PermintaanData
        payload = {
            "text": input_text,
            "agent_id": self.agent_id,
            "conversation_id": session_id,  # session_id conversation_id
        }
        # Permintaan
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        # POST Permintaan
        with requests.post(self.api_url, json=payload, headers=headers) as response:
            # PermintaanBerhasil
            response.raise_for_status()

            # UraiData
            data = response.json()
        speech = (
            data.get("response", {})
            .get("speech", {})
            .get("plain", {})
            .get("speech", "")
        )

        # 
        if speech:
            yield speech
        else:
            logger.bind(tag=TAG).warning("API Data speech ")

    def response_with_functions(self, session_id, dialogue, functions=None):
        logger.bind(tag=TAG).error(
            f"homeassistanttidak didukung(function call), "
        )
