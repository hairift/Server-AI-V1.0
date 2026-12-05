import asyncio
import httpx
from bs4 import BeautifulSoup
from config.logger import setup_logging
from plugins_func.register import register_function, ToolType, ActionResponse, Action
from core.utils.util import get_ip_info
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from core.connection import ConnectionHandler

TAG = __name__
logger = setup_logging()

GET_WEATHER_FUNCTION_DESC = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": (
            "Ambil, Pengguna, Pengguna, Parameter: . "
            "Pengguna, Default. Pengguna, Default. "
            ": 7, Pengguna. "
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": ", . Parameter, ",
                },
                "lang": {
                    "type": "string",
                    "description": "PenggunaBahasacode, zh_CN/zh_HK/en_US/ja_JP, Defaultzh_CN",
                },
            },
            "required": ["lang"],
        },
    },
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/92.0.4515.107 Safari/537.36"
    )
}

# https://dev.qweather.com/docs/resource/icons/#weather-icons
WEATHER_CODE_MAP = {
    "100": "",
    "101": "",
    "102": "",
    "103": "",
    "104": "",
    "150": "",
    "151": "",
    "152": "",
    "153": "",
    "300": "",
    "301": "",
    "302": "",
    "303": "",
    "304": "",
    "305": "",
    "306": "",
    "307": "",
    "308": "",
    "309": "/",
    "310": "",
    "311": "",
    "312": "",
    "313": "",
    "314": "",
    "315": "",
    "316": "",
    "317": "",
    "318": "",
    "350": "",
    "351": "",
    "399": "",
    "400": "",
    "401": "",
    "402": "",
    "403": "",
    "404": "",
    "405": "",
    "406": "",
    "407": "",
    "408": "",
    "409": "",
    "410": "",
    "456": "",
    "457": "",
    "499": "",
    "500": "",
    "501": "",
    "502": "",
    "503": "",
    "504": "",
    "507": "",
    "508": "",
    "509": "",
    "510": "",
    "511": "",
    "512": "",
    "513": "",
    "514": "",
    "515": "",
    "900": "",
    "901": "",
    "999": "Tidak diketahui",
}


async def fetch_city_info(location, api_key, api_host):
    url = f"https://{api_host}/geo/v2/city/lookup"
    async with httpx.AsyncClient(timeout=httpx.Timeout(5.0, connect=3.0)) as client:
        response = await client.get(
            url,
            params={
                "key": api_key,
                "location": location,
                "lang": "zh",
                "number": 1,
            },
            headers=HEADERS,
        )
    try:
        data = response.json()
    except ValueError:
        logger.bind(tag=TAG).error(
            f"AmbilGagal: HTTP {response.status_code} JSON "
        )
        return None
    if not isinstance(data, dict):
        logger.bind(tag=TAG).error("AmbilGagal: Respons JSON ")
        return None
    if response.status_code != 200 or data.get("code") != "200":
        logger.bind(tag=TAG).error(
            f"AmbilGagal: HTTP {response.status_code}, {data.get('code')}"
        )
        return None
    return data.get("location", [])[0] if data.get("location") else None


async def fetch_weather_data(city_info, api_key, api_host):
    location_id = city_info.get("id")
    if not location_id:
        return None

    base_url = f"https://{api_host}/v7/weather"
    params = {"key": api_key, "location": location_id, "lang": "zh"}

    async def request(client, endpoint):
        response = await client.get(f"{base_url}/{endpoint}", params=params, headers=HEADERS)
        try:
            data = response.json()
        except ValueError:
            return None
        if response.status_code != 200 or data.get("code") != "200":
            logger.bind(tag=TAG).error(
                f"AmbilDataGagal: ={endpoint} HTTP {response.status_code}, {data.get('code')}"
            )
            return None
        return data

    try:
        async with httpx.AsyncClient(timeout=httpx.Timeout(10.0, connect=3.0)) as client:
            now, daily = await asyncio.gather(
                request(client, "now"), request(client, "7d")
            )
    except Exception as e:
        logger.bind(tag=TAG).warning(f"Ambil JSON Gagal, : {e}")
        return None
    if now is None or daily is None:
        return None
    return now, daily


def build_weather_report(city_info, now_data, daily_data):
    city_name = city_info.get("name") or city_info.get("adm2") or "Tidak diketahui"
    now = now_data.get("now", {})
    weather_report = f"Cari: {city_name}\n\n"
    weather_report += f": {now.get('text', 'Tidak diketahui')}\n"

    current_basic = {
        "": f"{now['temp']}℃" if now.get("temp") is not None else None,
        "": f"{now['feelsLike']}℃" if now.get("feelsLike") is not None else None,
        "": f"{now['humidity']}%" if now.get("humidity") is not None else None,
        "": now.get("windDir"),
        "": now.get("windScale"),
        "": f"{now['vis']}" if now.get("vis") is not None else None,
        "": f"{now['pressure']}" if now.get("pressure") is not None else None,
        "": f"{now['precip']}" if now.get("precip") is not None else None,
    }
    current_basic = {key: value for key, value in current_basic.items() if value}
    if current_basic:
        weather_report += "Parameter: \n"
        weather_report += "".join(f"  · {key}: {value}\n" for key, value in current_basic.items())

    weather_report += "\n7: \n"
    for item in daily_data.get("daily", [])[:7]:
        date = item.get("fxDate", "Tidak diketahui")
        weather = item.get("textDay") or WEATHER_CODE_MAP.get(item.get("iconDay"), "Tidak diketahui")
        high = item.get("tempMax", "Tidak diketahui")
        low = item.get("tempMin", "Tidak diketahui")
        weather_report += f"{date}: {weather}, {low}~{high}℃\n"
    weather_report += "\n(, Silakan )"
    return weather_report


async def fetch_weather_page(url):
    async with httpx.AsyncClient(
        timeout=httpx.Timeout(10.0, connect=3.0), follow_redirects=True
    ) as client:
        response = await client.get(url, headers=HEADERS)
    return BeautifulSoup(response.text, "html.parser") if response.status_code == 200 else None


def parse_weather_info(soup):
    city_name = soup.select_one("h1.c-submenu__location").get_text(strip=True)

    current_abstract = soup.select_one(".c-city-weather-current .current-abstract")
    current_abstract = (
        current_abstract.get_text(strip=True) if current_abstract else "Tidak diketahui"
    )

    current_basic = {}
    for item in soup.select(
        ".c-city-weather-current .current-basic .current-basic___item"
    ):
        parts = item.get_text(strip=True, separator=" ").split(" ")
        if len(parts) == 2:
            key, value = parts[1], parts[0]
            current_basic[key] = value

    temps_list = []
    for row in soup.select(".city-forecast-tabs__row")[:7]:  # 7Data
        date = row.select_one(".date-bg .date").get_text(strip=True)
        weather_code = (
            row.select_one(".date-bg .icon")["src"].split("/")[-1].split(".")[0]
        )
        weather = WEATHER_CODE_MAP.get(weather_code, "Tidak diketahui")
        temps = [span.get_text(strip=True) for span in row.select(".tmp-cont .temp")]
        high_temp, low_temp = (temps[0], temps[-1]) if len(temps) >= 2 else (None, None)
        temps_list.append((date, weather, high_temp, low_temp))

    return city_name, current_abstract, current_basic, temps_list


@register_function("get_weather", GET_WEATHER_FUNCTION_DESC, ToolType.SYSTEM_CTL)
async def get_weather(conn: "ConnectionHandler", location: str = None, lang: str = "zh_CN"):
    from core.utils.cache.manager import cache_manager, CacheType

    weather_config = conn.config.get("plugins", {}).get("get_weather", {})
    api_host = weather_config.get("api_host", "mj7p3y7naa.re.qweatherapi.com")
    api_key = weather_config.get("api_key", "a861d0d5e7bf4ee1a83d9a9e4f96d4da")
    default_location = weather_config.get("default_location", "")
    client_ip = conn.client_ip

    # PenggunalocationParameter
    if not location:
        # KlienIPUrai
        if client_ip:
            # CacheAmbilIP
            cached_ip_info = cache_manager.get(CacheType.IP_INFO, client_ip)
            if cached_ip_info:
                location = cached_ip_info.get("city")
            else:
                # Cache, APIAmbil
                # get_ip_info requests , Thread, 
                ip_info = await asyncio.to_thread(get_ip_info, client_ip, logger)
                if ip_info:
                    cache_manager.set(CacheType.IP_INFO, client_ip, ip_info)
                    location = ip_info.get("city")

            if not location:
                location = default_location
        else:
            # IP, Default
            location = default_location
    # CacheAmbil
    weather_cache_key = f"full_weather_{location}_{lang}"
    cached_weather_report = cache_manager.get(CacheType.WEATHER, weather_cache_key)
    if cached_weather_report:
        return ActionResponse(Action.REQLLM, cached_weather_report, None)

    # Cache, AmbilData
    city_info = await fetch_city_info(location, api_key, api_host)
    if not city_info:
        return ActionResponse(
            Action.REQLLM,
            f" {location} (), Silakan ",
            None,
        )
    weather_data = await fetch_weather_data(city_info, api_key, api_host)
    if weather_data:
        weather_report = build_weather_report(city_info, *weather_data)
    else:
        fx_link = city_info.get("fxLink")
        soup = await fetch_weather_page(fx_link) if fx_link else None
        if not soup:
            return ActionResponse(Action.REQLLM, None, "PermintaanDataGagal")
        city_name, current_abstract, current_basic, temps_list = parse_weather_info(soup)
        weather_report = f"Cari: {city_name}\n\n: {current_abstract}\n"
        if current_basic:
            weather_report += "Parameter: \n"
            weather_report += "".join(
                f"  · {key}: {value}\n" for key, value in current_basic.items() if value != "0"
            )
        weather_report += "\n7: \n"
        weather_report += "".join(
            f"{date}: {weather}, {low}~{high}\n"
            for date, weather, high, low in temps_list
        )
        weather_report += "\n(, Silakan )"

    # Cache
    cache_manager.set(CacheType.WEATHER, weather_cache_key, weather_report)

    return ActionResponse(Action.REQLLM, weather_report, None)
