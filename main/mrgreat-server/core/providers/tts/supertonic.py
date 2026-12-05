import os
import uuid
import requests
from datetime import datetime
from core.providers.tts.base import TTSProviderBase
from config.logger import setup_logging

TAG = __name__
logger = setup_logging()


class TTSProvider(TTSProviderBase):
    """Penyedia Supertonic TTS (Gratis/Lokal) — mendukung sintesis suara cepat via HTTP API lokal atau paket ONNX."""

    def __init__(self, config, delete_audio_file):
        super().__init__(config, delete_audio_file)
        self.api_url = config.get("api_url", "http://127.0.0.1:8080/tts").strip()
        self.voice = config.get("private_voice") or config.get("voice", "M1")
        self.lang = config.get("lang", "id")
        self.speed = float(config.get("speed", 1.05) or 1.05)
        self.steps = int(config.get("steps", 5) or 5)
        self.audio_file_type = config.get("format", "wav")
        self.output_file = config.get("output_dir", "tmp/")
        self._local_tts = None

    def generate_filename(self, extension=".wav"):
        return os.path.join(
            self.output_file,
            f"tts-{datetime.now().date()}@{uuid.uuid4().hex}{extension}",
        )

    def _try_local_supertonic(self):
        if self._local_tts is not None:
            return self._local_tts
        try:
            from supertonic import TTS as SupertonicLocal
            self._local_tts = SupertonicLocal()
            return self._local_tts
        except Exception:
            return None

    async def text_to_speak(self, text, output_file):
        # Prioritaskan API lokal Supertonic jika URL aktif, atau paket Python supertonic
        local_engine = self._try_local_supertonic()
        if local_engine is not None and not self.api_url.startswith("http"):
            try:
                wav, _ = local_engine.synthesize(text, voice=self.voice, speed=self.speed)
                if output_file:
                    os.makedirs(os.path.dirname(output_file), exist_ok=True)
                    local_engine.save_audio(wav, output_file)
                    return
                return wav.tobytes()
            except Exception as e:
                logger.bind(tag=TAG).warning(f"Supertonic lokal gagal, mencoba HTTP endpoint: {e}")

        payload = {
            "text": text,
            "voice": self.voice,
            "lang": self.lang,
            "speed": self.speed,
            "steps": self.steps,
            "format": self.audio_file_type,
        }
        try:
            response = requests.post(self.api_url, json=payload, timeout=self.tts_timeout)
            if response.status_code == 200:
                if output_file:
                    os.makedirs(os.path.dirname(output_file), exist_ok=True)
                    with open(output_file, "wb") as f:
                        f.write(response.content)
                else:
                    return response.content
            else:
                raise Exception(
                    f"Supertonic TTS gagal: {response.status_code} - {response.text}"
                )
        except Exception as e:
            raise Exception(
                f"Supertonic TTS tidak dapat diakses ({self.api_url}): {e}. "
                "Pastikan layanan Supertonic lokal berjalan atau gunakan EdgeTTS."
            )
