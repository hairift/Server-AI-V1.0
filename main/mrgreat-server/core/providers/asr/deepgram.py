import os
import time
import requests
from typing import Optional, Tuple, List
from config.logger import setup_logging
from core.providers.asr.dto.dto import InterfaceType
from core.providers.asr.base import ASRProviderBase

TAG = __name__
logger = setup_logging()


class ASRProvider(ASRProviderBase):
    """Penyedia ASR Deepgram Nova-2 — mendukung Bahasa Indonesia (id) dan Inggris (en) dengan latensi rendah."""

    def __init__(self, config: dict, delete_audio_file: bool):
        self.interface_type = InterfaceType.NON_STREAM
        self.api_key = config.get("api_key", "")
        self.model = config.get("model_name", "nova-2")
        self.language = config.get("language", "id")
        self.base_url = config.get("base_url", "https://api.deepgram.com/v1/listen")
        self.output_dir = config.get("output_dir", "tmp/")
        self.delete_audio_file = delete_audio_file
        os.makedirs(self.output_dir, exist_ok=True)

    def requires_file(self) -> bool:
        return True

    async def speech_to_text(
        self, opus_data: List[bytes], session_id: str, artifacts=None
    ) -> Tuple[Optional[str], Optional[str]]:
        if artifacts is None:
            return "", None
        file_path = artifacts.file_path

        try:
            headers = {
                "Authorization": f"Token {self.api_key}",
                "Content-Type": "audio/wav",
            }
            params = {
                "model": self.model,
                "language": self.language,
                "smart_format": "true",
            }
            start_time = time.time()
            with open(file_path, "rb") as audio_file:
                response = requests.post(
                    self.base_url,
                    params=params,
                    headers=headers,
                    data=audio_file,
                    timeout=30,
                )
            logger.bind(tag=TAG).debug(
                f"Deepgram ASR selesai dalam {time.time() - start_time:.3f}s"
            )
            if response.status_code == 200:
                data = response.json()
                transcript = (
                    data.get("results", {})
                    .get("channels", [{}])[0]
                    .get("alternatives", [{}])[0]
                    .get("transcript", "")
                )
                return transcript, file_path
            raise Exception(f"Deepgram API error: {response.status_code} - {response.text}")
        except Exception as e:
            logger.bind(tag=TAG).error(f"Deepgram ASR gagal: {e}")
            return "", None
