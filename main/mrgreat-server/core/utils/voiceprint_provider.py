import asyncio
import time
import aiohttp
import requests
from urllib.parse import urlparse, parse_qs
from typing import Optional, Dict, NamedTuple
from config.logger import setup_logging
from core.utils.cache.manager import cache_manager
from core.utils.cache.config import CacheType

TAG = __name__
logger = setup_logging()

# . LLM, . 
UNKNOWN_SPEAKER_NAME = "Tidak diketahui"


class SpeakerIdentification(NamedTuple):
    """Sidik Suara (Voiceprint)Hasil. speaker_id Konfigurasi. """

    speaker_id: Optional[str]
    name: str


def resolve_speaker_identification(
    speaker_id: Optional[str],
    score: float,
    speaker_map: Dict[str, Dict[str, str]],
    similarity_threshold: float,
) -> SpeakerIdentification:
    """ speaker_id / score Urai, id. """
    if score < similarity_threshold:
        return SpeakerIdentification(None, UNKNOWN_SPEAKER_NAME)
    if speaker_id and speaker_id in speaker_map:
        return SpeakerIdentification(speaker_id, speaker_map[speaker_id]["name"])
    return SpeakerIdentification(None, UNKNOWN_SPEAKER_NAME)


class VoiceprintProvider:
    """Sidik Suara (Voiceprint)"""
    
    def __init__(self, config: dict):
        self.original_url = config.get("url", "")
        self.speakers = config.get("speakers", [])
        self.speaker_map = self._parse_speakers()
        # Sidik Suara (Voiceprint), Default0.4
        self.similarity_threshold = float(config.get("similarity_threshold", 0.4))
        
        # UraiAPIAlamatKunci API
        self.api_url = None
        self.api_key = None
        self.speaker_ids = []
        
        if not self.original_url:
            logger.bind(tag=TAG).warning("Sidik Suara (Voiceprint)URLbelum dikonfigurasi, Sidik Suara (Voiceprint)Nonaktif")
            self.enabled = False
        else:
            # UraiURLkey
            parsed_url = urlparse(self.original_url)
            base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
            
            # CariParameterkey
            query_params = parse_qs(parsed_url.query)
            self.api_key = query_params.get('key', [''])[0]
            
            if not self.api_key:
                logger.bind(tag=TAG).error("URLkeyParameter, Sidik Suara (Voiceprint)Nonaktif")
                self.enabled = False
            else:
                # identifyAlamat
                self.api_url = f"{base_url}/voiceprint/identify"
                
                # speaker_ids
                for speaker_str in self.speakers:
                    try:
                        parts = speaker_str.split(",", 2)
                        if len(parts) >= 1:
                            speaker_id = parts[0].strip()
                            self.speaker_ids.append(speaker_id)
                    except Exception:
                        continue
                
                # Konfigurasi
                if not self.speaker_ids:
                    logger.bind(tag=TAG).warning("belum dikonfigurasi, Sidik Suara (Voiceprint)Nonaktif")
                    self.enabled = False
                else:
                    # , VerifikasiServer
                    if self._check_server_health():
                        self.enabled = True
                        logger.bind(tag=TAG).info(f"Sidik Suara (Voiceprint)Aktif: API={self.api_url}, ={len(self.speaker_ids)}, ={self.similarity_threshold}")
                    else:
                        self.enabled = False
                        logger.bind(tag=TAG).warning(f"Sidik Suara (Voiceprint)Server, Sidik Suara (Voiceprint)Nonaktif: {self.api_url}")
    
    def _parse_speakers(self) -> Dict[str, Dict[str, str]]:
        """UraiKonfigurasi"""
        speaker_map = {}
        for speaker_str in self.speakers:
            try:
                parts = speaker_str.split(",", 2)
                if len(parts) >= 3:
                    speaker_id, name, description = parts[0].strip(), parts[1].strip(), parts[2].strip()
                    speaker_map[speaker_id] = {
                        "name": name,
                        "description": description
                    }
            except Exception as e:
                logger.bind(tag=TAG).warning(f"UraiKonfigurasiGagal: {speaker_str}, Kesalahan: {e}")
        return speaker_map
    
    def _check_server_health(self) -> bool:
        """Sidik Suara (Voiceprint)ServerStatus"""
        if not self.api_url or not self.api_key:
            return False
    
        cache_key = f"{self.api_url}:{self.api_key}"
        
        # Cache
        cached_result = cache_manager.get(CacheType.VOICEPRINT_HEALTH, cache_key)
        if cached_result is not None:
            logger.bind(tag=TAG).debug(f"CacheStatus: {cached_result}")
            return cached_result
        
        # Cachetidak ditemukan
        logger.bind(tag=TAG).info("Server")
        
        try:
            # URL
            parsed_url = urlparse(self.api_url)
            health_url = f"{parsed_url.scheme}://{parsed_url.netloc}/voiceprint/health?key={self.api_key}"
            
            # KirimPermintaan
            response = requests.get(health_url, timeout=3)
            
            if response.status_code == 200:
                result = response.json()
                if result.get("status") == "healthy":
                    logger.bind(tag=TAG).info("Sidik Suara (Voiceprint)Server")
                    is_healthy = True
                else:
                    logger.bind(tag=TAG).warning(f"Sidik Suara (Voiceprint)ServerStatusPengecualian: {result}")
                    is_healthy = False
            else:
                logger.bind(tag=TAG).warning(f"Sidik Suara (Voiceprint)ServerGagal: HTTP {response.status_code}")
                is_healthy = False
                
        except requests.exceptions.ConnectTimeout:
            logger.bind(tag=TAG).warning("Sidik Suara (Voiceprint)ServerKoneksiHabis waktu")
            is_healthy = False
        except requests.exceptions.ConnectionError:
            logger.bind(tag=TAG).warning("Sidik Suara (Voiceprint)ServerKoneksi")
            is_healthy = False
        except Exception as e:
            logger.bind(tag=TAG).warning(f"Sidik Suara (Voiceprint)ServerPengecualian: {e}")
            is_healthy = False
        
        # CacheCacheHasil
        cache_manager.set(CacheType.VOICEPRINT_HEALTH, cache_key, is_healthy)
        logger.bind(tag=TAG).info(f"HasilCache: {is_healthy}")
        
        return is_healthy
    
    async def identify_speaker(self, audio_data: bytes, session_id: str) -> Optional[str]:
        """, . speaker_id identify_speaker_detail. """
        identified = await self.identify_speaker_detail(audio_data, session_id)
        if identified is None:
            return None
        return identified.name

    async def identify_speaker_detail(
        self, audio_data: bytes, session_id: str
    ) -> Optional[SpeakerIdentification]:
        """, id . """
        if not self.enabled or not self.api_url or not self.api_key:
            logger.bind(tag=TAG).debug("Sidik Suara (Voiceprint)Nonaktifbelum dikonfigurasi, ")
            return None
            
        try:
            api_start_time = time.monotonic()
            
            # Permintaan
            headers = {
                'Authorization': f'Bearer {self.api_key}',
                'Accept': 'application/json'
            }
            
            # multipart/form-dataData
            data = aiohttp.FormData()
            data.add_field('speaker_ids', ','.join(self.speaker_ids))
            data.add_field('file', audio_data, filename='audio.wav', content_type='audio/wav')
            
            timeout = aiohttp.ClientTimeout(total=10)
            
            # Permintaan
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.post(self.api_url, headers=headers, data=data) as response:
                    
                    if response.status == 200:
                        result = await response.json()
                        speaker_id = result.get("speaker_id")
                        score = result.get("score", 0)
                        total_elapsed_time = time.monotonic() - api_start_time
                        
                        logger.bind(tag=TAG).info(f"Sidik Suara (Voiceprint)Durasi: {total_elapsed_time:.3f}s")
                        
                        identified = resolve_speaker_identification(
                            speaker_id, score, self.speaker_map, self.similarity_threshold
                        )
                        # Hasil: / / idKonfigurasi
                        if identified.speaker_id:
                            logger.bind(tag=TAG).info(
                                f"Sidik Suara (Voiceprint)Berhasil: {identified.name} (id: {identified.speaker_id}, : {score:.3f})"
                            )
                        elif score < self.similarity_threshold:
                            logger.bind(tag=TAG).warning(f"Sidik Suara (Voiceprint){score:.3f}{self.similarity_threshold}")
                        else:
                            logger.bind(tag=TAG).warning(f"ID: {speaker_id}")
                        return identified
                    else:
                        logger.bind(tag=TAG).error(f"Sidik Suara (Voiceprint)APIKesalahan: HTTP {response.status}")
                        return None
                        
        except asyncio.TimeoutError:
            elapsed = time.monotonic() - api_start_time
            logger.bind(tag=TAG).error(f"Sidik Suara (Voiceprint)Habis waktu: {elapsed:.3f}s")
            return None
        except Exception as e:
            elapsed = time.monotonic() - api_start_time
            logger.bind(tag=TAG).error(f"Sidik Suara (Voiceprint)Gagal: {e}")
            return None

