import random
import httpx
from io import BytesIO
from urllib.parse import quote, urlsplit, urlunsplit, parse_qsl
from markitdown import MarkItDown, StreamInfo
from config.logger import setup_logging
from plugins_func.register import register_function, ToolType, ActionResponse, Action
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from core.connection import ConnectionHandler


TAG = __name__
logger = setup_logging()

CHANNEL_MAP = {
    "V2EX": "v2ex-share",
    "": "zhihu",
    "": "weibo",
    "": "zaobao",
    "": "coolapk",
    "MKTNews": "mktnews-flash",
    "": "wallstreetcn-quick",
    "36": "36kr-quick",
    "": "douyin",
    "": "hupu",
    "": "tieba",
    "": "toutiao",
    "IT": "ithome",
    "": "thepaper",
    "": "sputniknewscn",
    "Pesan": "cankaoxiaoxi",
    "": "pcbeta-windows11",
    "": "cls-depth",
    "": "xueqiu-hotstock",
    "": "gelonghui",
    "": "fastbull-express",
    "Solidot": "solidot",
    "Hacker News": "hackernews",
    "Product Hunt": "producthunt",
    "Github": "github-trending-today",
    "": "bilibili-hot-search",
    "": "kuaishou",
    "": "kaopu",
    "Data": "jin10",
    "": "baidu",
    "": "nowcoder",
    "": "sspai",
    "": "juejin",
    "": "ifeng",
    "": "chongbuluo-latest",
}

# DefaultKamus, Konfigurasi
DEFAULT_NEWS_SOURCES = ";;"

DEFAULT_NEWS_API_URL = "https://newsnow.busiyi.world/api/s?id="


def _build_news_api_url(source, configured_url=None):
    """PermintaanAlamatCariParameter. 

 Konfigurasi {source} ; id id, 
 Konfigurasi id . 
 """
    api_url = str(configured_url).strip() if configured_url else DEFAULT_NEWS_API_URL
    if "{source}" in api_url:
        return api_url.replace("{source}", quote(source, safe="")), None
    parts = urlsplit(api_url)
    query = dict(parse_qsl(parts.query, keep_blank_values=True))
    query["id"] = source
    return (
        urlunsplit((parts.scheme, parts.netloc, parts.path, "", parts.fragment)),
        query,
    )


def _get_newsnow_config(conn):
    # KoneksiKonfigurasiAmbil
    plugins = conn.config.get("plugins", {})
    newsnow = plugins.get("get_news_from_newsnow", {})
    sources = newsnow.get("news_sources", "")
    if isinstance(sources, str) and sources.strip():
        return sources
    if isinstance(sources, (list, tuple)):
        return ";".join(str(item).strip() for item in sources if str(item).strip())

    return ""

def get_news_sources_from_config(conn):
    """KonfigurasiAmbil"""
    try:
        result = _get_newsnow_config(conn)
        if result:
            logger.bind(tag=TAG).debug(f"Konfigurasi: {result}")
            return result

        logger.bind(tag=TAG).debug("Konfigurasi, DefaultKonfigurasi")
        return DEFAULT_NEWS_SOURCES

    except Exception as e:
        logger.bind(tag=TAG).error(f"AmbilKonfigurasiGagal: {e}, DefaultKonfigurasi")
        return DEFAULT_NEWS_SOURCES


# DefaultKonfigurasiAmbilNama(get_news_sources_from_configAmbil)
example_sources_str = DEFAULT_NEWS_SOURCES.replace(";","、")

GET_NEWS_FROM_NEWSNOW_FUNCTION_DESC = {
    "type": "function",
    "function": {
        "name": "get_news_from_newsnow",
        "description": "Pengguna(''''). ",
        "parameters": {
            "type": "object",
            "properties": {
                "source": {
                    "type": "string",
                    "description": f"Nama, {example_sources_str}. Parameter, Default",
                },
                "detail": {
                    "type": "boolean",
                    "description": "Ambil, Defaultfalse. true, Ambil",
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


async def fetch_news_from_api(conn: "ConnectionHandler", source="thepaper"):
    """APIAmbilDaftar"""
    try:
        news_config = conn.config.get("plugins", {}).get("get_news_from_newsnow", {})
        configured_url = news_config.get("url") if isinstance(news_config, dict) else None
        api_url, request_params = _build_news_api_url(source, configured_url)

        headers = {"User-Agent": "Mozilla/5.0"}
        async with httpx.AsyncClient(timeout=httpx.Timeout(10.0, connect=3.0)) as client:
            response = await client.get(api_url, params=request_params, headers=headers)

        if response.status_code != 200:
            logger.bind(tag=TAG).error(
                f"AmbilAPIGagal: HTTP {response.status_code}, source={source}"
            )
            return []
        data = response.json()

        items = data.get("items") if isinstance(data, dict) else None
        if not isinstance(items, list):
            logger.bind(tag=TAG).error(f"AmbilAPIResponsFormatKesalahan: {data}")
            return []
        return [item for item in items if isinstance(item, dict) and item.get("title")]

    except Exception as e:
        logger.bind(tag=TAG).error(f"AmbilAPIGagal: {e}")
        return []


async def fetch_news_detail(url):
    """AmbilDetailMarkItDownHTML"""
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        async with httpx.AsyncClient(timeout=httpx.Timeout(10.0, connect=3.0)) as client:
            response = await client.get(url, headers=headers)

        # MarkItDownHTML
        md = MarkItDown(enable_plugins=False)
        result = md.convert_stream(
            BytesIO(response.content),
            stream_info=StreamInfo(
                mimetype="text/html",
                extension=".html",
                charset=response.encoding or "utf-8",
            ),
        )

        # AmbilTeks
        clean_text = result.text_content

        # , 
        if not clean_text or len(clean_text.strip()) == 0:
            logger.bind(tag=TAG).warning(f": {url}")
            return "UraiDetail, . "

        return clean_text
    except Exception as e:
        logger.bind(tag=TAG).error(f"AmbilDetailGagal: {e}")
        return "Ambil"


@register_function(
    "get_news_from_newsnow",
    GET_NEWS_FROM_NEWSNOW_FUNCTION_DESC,
    ToolType.SYSTEM_CTL,
)
async def get_news_from_newsnow(
    conn: "ConnectionHandler",
    source: str = "",
    detail: bool = False,
    lang: str = "zh_CN",
):
    """Ambil, Ambil"""
    try:
        # AmbilKonfigurasi
        news_sources = get_news_sources_from_config(conn)

        # detailTrue, Ambil
        detail = str(detail).lower() == "true"
        if detail:
            if (
                not hasattr(conn, "last_newsnow_link")
                or not conn.last_newsnow_link
                or "url" not in conn.last_newsnow_link
            ):
                return ActionResponse(
                    Action.REQLLM,
                    ", Cari, Silakan Ambil. ",
                    None,
                )

            url = conn.last_newsnow_link.get("url")
            title = conn.last_newsnow_link.get("title", "Tidak diketahui")
            source_id = conn.last_newsnow_link.get("source_id", "thepaper")
            source_name = CHANNEL_MAP.get(source_id, "Tidak diketahui")

            if not url or url == "#":
                return ActionResponse(
                    Action.REQLLM, ", Ambil. ", None
                )

            logger.bind(tag=TAG).debug(
                f"AmbilDetail: {title}, : {source_name}, URL={url}"
            )

            # AmbilDetail
            detail_content = await fetch_news_detail(url)

            if not detail_content or detail_content == "Ambil":
                return ActionResponse(
                    Action.REQLLM,
                    f", Ambil {title} , . ",
                    None,
                )

            # Detail
            detail_report = (
                f"Data, {lang}PenggunaDetailCariPermintaan: \n\n"
                f": {title}\n"
                # f": {source_name}\n"
                f": {detail_content}\n\n"
                f"(Silakan , , , Pengguna, "
                f", )"
            )

            return ActionResponse(Action.REQLLM, detail_report, None)

        # , AmbilDaftar
        # NamaID
        english_source_id = None

        # NamaKonfigurasi
        news_sources_list = [name.strip() for name in news_sources.split(";") if name.strip()]
        if source in news_sources_list:
            english_source_id = CHANNEL_MAP.get(source)
        elif not source and news_sources_list:
            source = news_sources_list[0]
            english_source_id = CHANNEL_MAP.get(source)

        # ID, Default
        if not english_source_id:
            fallback_source = next(
                (name for name in news_sources_list if CHANNEL_MAP.get(name)),
                "",
            )
            logger.bind(tag=TAG).warning(
                f"tidak valid: {source}, KonfigurasiDefault{fallback_source}"
            )
            english_source_id = CHANNEL_MAP[fallback_source]
            source = fallback_source

        logger.bind(tag=TAG).info(f"Ambil: ={source}({english_source_id})")

        # AmbilDaftar
        news_items = await fetch_news_from_api(conn, english_source_id)

        if not news_items:
            return ActionResponse(
                Action.REQLLM,
                f", {source}Ambil, Silakan . ",
                None,
            )

        # 
        selected_news = random.choice(news_items)
        title = selected_news.get("title", "Tidak diketahui")

        # SimpanKoneksi, CariDetail
        if not hasattr(conn, "last_newsnow_link"):
            conn.last_newsnow_link = {}
        conn.last_newsnow_link = {
            "url": selected_news.get("url", "#"),
            "title": title,
            "source_id": english_source_id,
        }

        # 
        news_report = (
            f"Data, {lang}PenggunaCariPermintaan: \n\n"
            f": {title}\n"
            # f": {source}\n"
            f"(Silakan , Pengguna, "
            f"PenggunaAmbil, Ambil. )"
        )

        return ActionResponse(Action.REQLLM, news_report, None)

    except Exception as e:
        logger.bind(tag=TAG).error(f"Ambil: {e}")
        return ActionResponse(
            Action.REQLLM, ", AmbilKesalahan, Silakan . ", None
        )
