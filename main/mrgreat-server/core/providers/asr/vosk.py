import os
import json
import time
from typing import Optional, Tuple, List
from .base import ASRProviderBase
from config.logger import setup_logging
from core.providers.asr.dto.dto import InterfaceType
import vosk

TAG = __name__
logger = setup_logging()

class ASRProvider(ASRProviderBase):
    def __init__(self, config: dict, delete_audio_file: bool = True):
        super().__init__()
        self.interface_type = InterfaceType.LOCAL
        self.model_path = config.get("model_path")
        self.output_dir = config.get("output_dir", "tmp/")
        self.delete_audio_file = delete_audio_file
        
        # InisialisasiVOSK
        self.model = None
        self.recognizer = None
        self._load_model()
        
        # Direktori
        os.makedirs(self.output_dir, exist_ok=True)

    def _load_model(self):
        """MuatVOSK"""
        try:
            if not os.path.exists(self.model_path):
                raise FileNotFoundError(f"VOSKPathtidak ditemukan: {self.model_path}")
                
            logger.bind(tag=TAG).info(f"sedang MuatVOSK: {self.model_path}")
            self.model = vosk.Model(self.model_path)

            # InisialisasiVOSK(16kHz)
            self.recognizer = vosk.KaldiRecognizer(self.model, 16000)

            logger.bind(tag=TAG).info("VOSKMuatBerhasil")
        except Exception as e:
            logger.bind(tag=TAG).error(f"MuatVOSKGagal: {e}")
            raise

    async def speech_to_text(
        self, opus_data: List[bytes], session_id: str, artifacts=None
    ) -> Tuple[Optional[str], Optional[str]]:
        """DataTeks"""
        try:
            # MuatBerhasil
            if not self.model:
                logger.bind(tag=TAG).error("VOSKMuat, ")
                return "", None
            
            if artifacts is None:
                return "", None
            if not artifacts.pcm_bytes:
                logger.bind(tag=TAG).warning("PCMData")
                return "", None

            start_time = time.time()
            
            
            # (VOSK2000Data)
            chunk_size = 2000
            text_result = ""
            
            for i in range(0, len(artifacts.pcm_bytes), chunk_size):
                chunk = artifacts.pcm_bytes[i:i+chunk_size]
                if self.recognizer.AcceptWaveform(chunk):
                    result = json.loads(self.recognizer.Result())
                    text = result.get('text', '')
                    if text:
                        text_result += text + " "
            
            # AmbilHasil
            final_result = json.loads(self.recognizer.FinalResult())
            final_text = final_result.get('text', '')
            if final_text:
                text_result += final_text
            
            logger.bind(tag=TAG).debug(
                f"VOSKPengenalan Suara (ASR)Durasi: {time.time() - start_time:.3f}s | Hasil: {text_result.strip()}"
            )
            
            return text_result.strip(), artifacts.file_path
            
        except Exception as e:
            logger.bind(tag=TAG).error(f"VOSKPengenalan Suara (ASR)Gagal: {e}")
            return "", None
