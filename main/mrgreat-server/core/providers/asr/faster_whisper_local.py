import os
import time
import wave
import tempfile
import threading
from typing import Optional, Tuple, List
from .base import ASRProviderBase
from core.providers.asr.dto.dto import InterfaceType
from config.logger import setup_logging

TAG = __name__
logger = setup_logging()

_SHARED_WHISPER_MODELS = {}
_LOAD_LOCK = threading.Lock()


class ASRProvider(ASRProviderBase):
    """Penyedia ASR Offline Bahasa Indonesia & Inggris berbasis faster-whisper (Gratis/Lokal)."""

    def __init__(self, config: dict, delete_audio_file: bool = True):
        super().__init__()
        self.interface_type = InterfaceType.LOCAL
        self.model_size = config.get("model_size", "base")
        self.language = config.get("language", "id") or None
        self.device = config.get("device", "cpu")
        self.compute_type = config.get("compute_type", "int8")
        self.output_dir = config.get("output_dir", "tmp/")
        self.delete_audio_file = delete_audio_file
        os.makedirs(self.output_dir, exist_ok=True)
        self.model = None
        # Muat model Faster-Whisper di background thread agar WebSocket port 8000 langsung aktif tanpa menunggu!
        threading.Thread(target=self._ensure_model, daemon=True).start()

    def _ensure_model(self):
        if self.model is not None:
            return self.model
        cache_key = (self.model_size, self.device, self.compute_type)
        with _LOAD_LOCK:
            if cache_key in _SHARED_WHISPER_MODELS:
                self.model = _SHARED_WHISPER_MODELS[cache_key]
                return self.model
            from faster_whisper import WhisperModel
            logger.bind(tag=TAG).info(
                f"Memuat Faster-Whisper lokal ({self.model_size}, {self.device}/{self.compute_type}, lang={self.language})..."
            )
            try:
                m = WhisperModel(
                    self.model_size,
                    device=self.device,
                    compute_type=self.compute_type,
                    local_files_only=True,
                )
            except Exception:
                m = WhisperModel(
                    self.model_size,
                    device=self.device,
                    compute_type=self.compute_type,
                )
            _SHARED_WHISPER_MODELS[cache_key] = m
            self.model = m
            logger.bind(tag=TAG).info("Faster-Whisper lokal siap untuk Bahasa Indonesia & Inggris!")
            return m

    async def speech_to_text(
        self, opus_data: List[bytes], session_id: str, artifacts=None
    ) -> Tuple[Optional[str], Optional[str]]:
        if artifacts is None or not getattr(artifacts, "pcm_bytes", None):
            return "", None
        t0 = time.time()
        tmp_wav = None
        try:
            model = self._ensure_model()
            audio_path = getattr(artifacts, "file_path", None)
            if not audio_path or not os.path.exists(audio_path):
                fd, tmp_wav = tempfile.mkstemp(suffix=".wav", dir=self.output_dir)
                os.close(fd)
                with wave.open(tmp_wav, "wb") as wf:
                    wf.setnchannels(1)
                    wf.setsampwidth(2)
                    wf.setframerate(16000)
                    wf.writeframes(artifacts.pcm_bytes)
                audio_path = tmp_wav

            segments, info = model.transcribe(
                audio_path,
                language=self.language if self.language and self.language != "auto" else None,
                beam_size=1,
                vad_filter=True,
                initial_prompt="Universitas Catur Insan Cendekia UCIC Cirebon MrGreat",
            )
            text = " ".join(seg.text.strip() for seg in segments).strip()
            logger.bind(tag=TAG).info(
                f"Faster-Whisper ASR ({time.time() - t0:.2f}s, {info.language}): {text}"
            )
            return text, getattr(artifacts, "file_path", None)
        except Exception as e:
            logger.bind(tag=TAG).error(f"Faster-Whisper ASR gagal: {e}")
            return "", None
        finally:
            if tmp_wav and os.path.exists(tmp_wav):
                try:
                    os.remove(tmp_wav)
                except OSError:
                    pass
