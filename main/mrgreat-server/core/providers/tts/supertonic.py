import os
import uuid
import requests
from datetime import datetime
from core.providers.tts.base import TTSProviderBase
from config.logger import setup_logging

TAG = __name__
logger = setup_logging()

_SHARED_SUPERTONIC = None


class TTSProvider(TTSProviderBase):
    """Penyedia Supertonic TTS (Gratis/Offline) — menggunakan paket ONNX lokal supertonic atau HTTP endpoint."""

    def __init__(self, config, delete_audio_file):
        super().__init__(config, delete_audio_file)
        self.api_url = (config.get("api_url") or "local").strip()
        self.voice = config.get("private_voice") or config.get("voice", "F1")
        self.lang = config.get("lang", "id")
        self.speed = float(config.get("speed", 1.05) or 1.05)
        self.steps = int(config.get("steps", 5) or 5)
        self.audio_file_type = config.get("format", "wav")
        self.output_file = config.get("output_dir", "tmp/")

    def generate_filename(self, extension=".wav"):
        return os.path.join(
            self.output_file,
            f"tts-{datetime.now().date()}@{uuid.uuid4().hex}{extension}",
        )

    def _get_local_supertonic(self):
        global _SHARED_SUPERTONIC
        if _SHARED_SUPERTONIC is not None:
            return _SHARED_SUPERTONIC
        try:
            import supertonic
            _SHARED_SUPERTONIC = supertonic.TTS(auto_download=True)
            return _SHARED_SUPERTONIC
        except Exception as e:
            logger.bind(tag=TAG).warning(f"Supertonic lokal tidak tersedia: {e}")
            return None

    async def text_to_speak(self, text, output_file):
        # 1. Prioritaskan paket Python Supertonic ONNX lokal (100% offline & gratis)
        local_engine = self._get_local_supertonic()
        if local_engine is not None and (not self.api_url or self.api_url == "local" or "127.0.0.1" in self.api_url):
            try:
                style = local_engine.get_voice_style(self.voice)
                wav, _ = local_engine.synthesize(
                    text,
                    voice_style=style,
                    lang=self.lang or "id",
                    speed=self.speed,
                    total_steps=self.steps,
                )
                target = output_file or self.generate_filename(".wav")
                os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
                local_engine.save_audio(wav, target)
                if not output_file:
                    with open(target, "rb") as f:
                        data = f.read()
                    try:
                        os.remove(target)
                    except OSError:
                        pass
                    return data
                return
            except Exception as e:
                logger.bind(tag=TAG).warning(f"Supertonic ONNX lokal gagal ({e}), fallback ke HTTP endpoint...")

        # 2. Fallback HTTP endpoint bila pengguna menjalankan server Supertonic eksternal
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
                    os.makedirs(os.path.dirname(output_file) or ".", exist_ok=True)
                    with open(output_file, "wb") as f:
                        f.write(response.content)
                else:
                    return response.content
            else:
                raise Exception(f"Supertonic TTS gagal: {response.status_code} - {response.text}")
        except Exception as e:
            raise Exception(f"Supertonic TTS gagal diakses ({self.api_url}): {e}")
