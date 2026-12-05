import os
import uuid
import requests
from datetime import datetime
from core.providers.tts.base import TTSProviderBase
from core.utils.util import check_model_key
from config.logger import setup_logging

TAG = __name__
logger = setup_logging()


class TTSProvider(TTSProviderBase):
    """Penyedia TTS ElevenLabs (Berbayar) — mendukung Bahasa Indonesia & Inggris dengan latensi rendah."""

    TTS_PARAM_CONFIG = [
        ("ttsRate", "speed", 0.7, 1.2, 1.0, lambda v: round(float(v), 2)),
    ]

    def __init__(self, config, delete_audio_file):
        super().__init__(config, delete_audio_file)
        self.api_key = config.get("api_key", "")
        self.base_url = config.get("base_url", "https://api.elevenlabs.io/v1").rstrip("/")
        self.model_id = config.get("model_id", "eleven_flash_v2_5")
        self.voice = config.get("private_voice") or config.get("voice", "21m00Tcm4TlvDq8ikWAM")
        self.audio_file_type = config.get("format", "mp3")
        self.output_format = config.get("output_format", "mp3_44100_128")
        self.stability = float(config.get("stability", 0.5))
        self.similarity_boost = float(config.get("similarity_boost", 0.75))
        self.style = float(config.get("style", 0.0))
        self.speed = float(config.get("speed", 1.0) or 1.0)

        self._apply_percentage_params(config)
        self.output_file = config.get("output_dir", "tmp/")

        model_key_msg = check_model_key("TTS", self.api_key)
        if model_key_msg:
            logger.bind(tag=TAG).error(model_key_msg)

    def generate_filename(self, extension=".mp3"):
        return os.path.join(
            self.output_file,
            f"tts-{datetime.now().date()}@{uuid.uuid4().hex}{extension}",
        )

    async def text_to_speak(self, text, output_file):
        url = f"{self.base_url}/text-to-speech/{self.voice}/stream"
        headers = {
            "xi-api-key": self.api_key,
            "Content-Type": "application/json",
            "Accept": "audio/mpeg",
        }
        payload = {
            "text": text,
            "model_id": self.model_id,
            "voice_settings": {
                "stability": self.stability,
                "similarity_boost": self.similarity_boost,
                "style": self.style,
                "use_speaker_boost": True,
                "speed": self.speed,
            },
        }
        params = {"output_format": self.output_format, "optimize_streaming_latency": 3}

        response = requests.post(
            url,
            json=payload,
            headers=headers,
            params=params,
            timeout=self.tts_timeout,
            stream=True,
        )
        if response.status_code != 200:
            raise Exception(
                f"ElevenLabs TTS gagal: {response.status_code} - {response.text}"
            )

        if output_file:
            os.makedirs(os.path.dirname(output_file), exist_ok=True)
            with open(output_file, "wb") as f:
                for chunk in response.iter_content(chunk_size=4096):
                    if chunk:
                        f.write(chunk)
        else:
            return response.content
