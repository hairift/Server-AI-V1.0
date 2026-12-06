"""

Perbarui, Inisialisasi
"""

import os
import asyncio
import hashlib
import threading
from typing import Dict, Any, TYPE_CHECKING

if TYPE_CHECKING:
    from core.connection import ConnectionHandler
from config.logger import setup_logging
from jinja2 import Template

TAG = __name__

WEEKDAY_MAP = {
    "Monday": "",
    "Tuesday": "",
    "Wednesday": "",
    "Thursday": "",
    "Friday": "",
    "Saturday": "",
    "Sunday": "",
}

EMOJI_List = [
    "😶",
    "🙂",
    "😆",
    "😂",
    "😔",
    "😠",
    "😭",
    "😍",
    "😳",
    "😲",
    "😱",
    "🤔",
    "😉",
    "😎",
    "😌",
    "🤤",
    "😘",
    "😏",
    "😴",
    "😜",
    "🙄",
]


class PromptManager:
    """, Perbarui"""

    def __init__(self, config: Dict[str, Any], logger=None):
        self.config = config
        self.logger = logger or setup_logging()
        self.base_prompt_template = None
        self.last_update_time = 0

        # Cache
        from core.utils.cache.manager import cache_manager, CacheType

        self.cache_manager = cache_manager
        self.CacheType = CacheType

        # Inisialisasi
        from core.utils.context_provider import ContextDataProvider

        self.context_provider = ContextDataProvider(config, self.logger)
        self.context_data = {}

        self._load_base_template()

    def _load_base_template(self):
        """MuatTemplate"""
        try:
            template_path = self.config.get("prompt_template", None)
            if not template_path:
                template_path = "agent-base-prompt.txt"
            cache_key = f"prompt_template:{template_path}"

            # CacheAmbil
            cached_template = self.cache_manager.get(self.CacheType.CONFIG, cache_key)
            if cached_template is not None:
                self.base_prompt_template = cached_template
                self.logger.bind(tag=TAG).debug("CacheMuatTemplate")
                return

            # Cache, Berkas
            if os.path.exists(template_path):
                with open(template_path, "r", encoding="utf-8") as f:
                    template_content = f.read()

                # Cache(CONFIGTipeDefault, )
                self.cache_manager.set(
                    self.CacheType.CONFIG, cache_key, template_content
                )
                self.base_prompt_template = template_content
                self.logger.bind(tag=TAG).debug("BerhasilMuatTemplateCache")
            else:
                self.logger.bind(tag=TAG).warning(f"{template_path}Berkas")
        except Exception as e:
            self.logger.bind(tag=TAG).error(f"MuatTemplateGagal: {e}")

    def get_quick_prompt(self, user_prompt: str, device_id: str = None) -> str:
        """Ambil(PenggunaKonfigurasi)"""
        device_cache_key = f"device_prompt:{device_id}"
        cached_device_prompt = self.cache_manager.get(
            self.CacheType.DEVICE_PROMPT, device_cache_key
        )
        if cached_device_prompt is not None:
            self.logger.bind(tag=TAG).debug(f"Perangkat {device_id} Cache")
            return cached_device_prompt
        else:
            self.logger.bind(tag=TAG).debug(
                f"Perangkat {device_id} Cache, "
            )

        # Cache(PerangkatID)
        if device_id:
            self.cache_manager.set(
                self.CacheType.DEVICE_PROMPT, device_cache_key, user_prompt
            )
            self.logger.bind(tag=TAG).debug(f"Perangkat {device_id} Cache")

        self.logger.bind(tag=TAG).info(f": {user_prompt[:50]}...")
        return user_prompt

    def _get_current_time_info(self) -> tuple:
        """Ambil informasi tanggal dan hari saat ini (WIB Indonesia)."""
        from datetime import datetime, timezone, timedelta
        hari_id = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
        now = datetime.now(timezone(timedelta(hours=7)))
        today_date = now.strftime("%Y-%m-%d")
        today_weekday = hari_id[now.weekday()]
        return today_date, today_weekday, ""

    def _get_location_info(self, client_ip: str) -> str:
        """Ambil"""
        try:
            # CacheAmbil
            cached_location = self.cache_manager.get(self.CacheType.LOCATION, client_ip)
            if cached_location is not None:
                return cached_location

            # Cache, APIAmbil
            from core.utils.util import get_ip_info

            ip_info = get_ip_info(client_ip, self.logger)
            city = ip_info.get("city", "Tidak diketahui")
            location = f"{city}"

            # Cache
            self.cache_manager.set(self.CacheType.LOCATION, client_ip, location)
            return location
        except Exception as e:
            self.logger.bind(tag=TAG).error(f"AmbilGagal: {e}")
            return "Tidak diketahui"

    def _get_weather_info(self, conn: "ConnectionHandler", location: str) -> str:
        """Ambil"""
        try:
            # CacheAmbil
            cached_weather = self.cache_manager.get(self.CacheType.WEATHER, location)
            if cached_weather is not None:
                return cached_weather

            # Cache, async get_weather 
            # Windows ProactorEventLoop tidak didukung run_coroutine_threadsafe().result()
            # call_soon_threadsafe Tugas + threading.Event Hasil
            # : Event.wait() ThreadThread, 
            from plugins_func.functions.get_weather import get_weather
            from plugins_func.register import ActionResponse

            result_holder = []
            exception_holder = []

            async def _call():
                try:
                    result_holder.append(
                        await get_weather(conn, location=location, lang="zh_CN")
                    )
                except Exception as e:
                    exception_holder.append(e)
                finally:
                    event.set()

            event = threading.Event()
            conn.loop.call_soon_threadsafe(lambda: asyncio.ensure_future(_call()))
            if not event.wait(timeout=10):
                raise TimeoutError("AmbilHabis waktu")
            if exception_holder:
                raise exception_holder[0]
            result = result_holder[0]
            if isinstance(result, ActionResponse):
                weather_report = result.result
                self.cache_manager.set(self.CacheType.WEATHER, location, weather_report)
                return weather_report
            return "AmbilGagal"

        except Exception as e:
            self.logger.bind(tag=TAG).error(f"AmbilGagal: {e}")
            return "AmbilGagal"

    def update_context_info(self, conn, client_ip: str):
        """Perbarui"""
        try:
            local_address = ""
            if (
                client_ip
                and self.base_prompt_template
                and (
                    "local_address" in self.base_prompt_template
                    or "weather_info" in self.base_prompt_template
                )
            ):
                # Ambil(Cache)
                local_address = self._get_location_info(client_ip)

            if (
                self.base_prompt_template
                and "weather_info" in self.base_prompt_template
                and local_address
            ):
                # Ambil(Cache)
                self._get_weather_info(conn, local_address)

            # AmbilKonfigurasiData
            if hasattr(conn, "device_id") and conn.device_id:
                if (
                    self.base_prompt_template
                    and "dynamic_context" in self.base_prompt_template
                ):
                    self.context_data = self.context_provider.fetch_all(conn.device_id)
                else:
                    self.context_data = ""

            self.logger.bind(tag=TAG).debug(f"Perbarui")

        except Exception as e:
            self.logger.bind(tag=TAG).error(f"PerbaruiGagal: {e}")

    def build_enhanced_prompt(
        self, user_prompt: str, device_id: str, client_ip: str = None, *args, **kwargs
    ) -> str:
        """"""
        if not self.base_prompt_template:
            return user_prompt

        # Cache: emoji , Perangkat prompt 
        emoji_enabled = kwargs.get("emoji_enabled", True)
        prompt_hash = hashlib.md5(user_prompt.encode("utf-8")).hexdigest()[:8]
        enhanced_cache_key = (
            f"enhanced_prompt:{device_id}:{emoji_enabled}:{prompt_hash}"
        )
        cached_prompt = self.cache_manager.get(
            self.CacheType.DEVICE_PROMPT, enhanced_cache_key
        )
        if cached_prompt is not None:
            return cached_prompt

        try:
            # AmbilWaktu(Cache)
            today_date, today_weekday, lunar_date = self._get_current_time_info()

            # AmbilCache
            local_address = ""
            weather_info = ""

            if client_ip:
                # Ambil(Cache)
                local_address = (
                    self.cache_manager.get(self.CacheType.LOCATION, client_ip) or ""
                )

                # Ambil(Cache)
                if local_address:
                    weather_info = (
                        self.cache_manager.get(self.CacheType.WEATHER, local_address)
                        or ""
                    )

            # AmbilTTSBahasa, Default
            language = (
                self.config.get("TTS", {})
                .get(self.config.get("selected_module", {}).get("TTS", ""), {})
                .get("language")
                or ""
            )
            self.logger.bind(tag=TAG).debug(f"AmbilBahasa: {language}")

            # Template
            template = Template(self.base_prompt_template)
            enhanced_prompt = template.render(
                base_prompt=user_prompt,
                current_time="{{current_time}}",
                today_date=today_date,
                today_weekday=today_weekday,
                lunar_date=lunar_date,
                local_address=local_address,
                weather_info=weather_info,
                emojiList=EMOJI_List,
                device_id=device_id,
                client_ip=client_ip,
                dynamic_context=self.context_data,
                language=language,
                *args,
                **kwargs,
            )
            self.cache_manager.set(
                self.CacheType.DEVICE_PROMPT,
                enhanced_cache_key,
                enhanced_prompt,
                ttl=300,
            )
            self.logger.bind(tag=TAG).debug(
                f"Berhasil, : {len(enhanced_prompt)}"
            )
            return enhanced_prompt

        except Exception as e:
            self.logger.bind(tag=TAG).error(f"Gagal: {e}")
            return user_prompt
