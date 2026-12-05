import httpx
from config.logger import setup_logging
from plugins_func.register import (
    register_function,
    ToolType,
    ActionResponse,
    Action,
)
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from core.connection import ConnectionHandler

TAG = __name__
logger = setup_logging()

_DEFAULT_DESCRIPTION = (
    ". Pengguna. "
)

WEB_SEARCH_FUNCTION_DESC = {
    "type": "function",
    "function": {
        "name": "web_search",
        "description": _DEFAULT_DESCRIPTION,
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "",
                }
            },
            "required": ["query"],
        },
    },
}


async def _search_metaso(api_key: str, query: str, max_results: int) -> str:
    """API"""
    url = "https://metaso.cn/api/v1/search"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "q": query,
        "size": max_results,
        "stream": False,
        "scope": "webpage",
        "includeSummary": True,
        "includeRawContent": False,
        "conciseSnippet": False,
    }
    logger.bind(tag=TAG).debug(f"Permintaan | URL: {url} | payload: {payload}")
    async with httpx.AsyncClient(timeout=httpx.Timeout(15.0, connect=3.0)) as client:
        response = await client.post(url, json=payload, headers=headers)
    data = response.json()
    logger.bind(tag=TAG).debug(f"Respons | status: {response.status_code}")

    webpages = data.get("webpages", [])
    if not webpages:
        return "Hasil. "

    lines = ["[Hasil]"]
    for i, item in enumerate(webpages, 1):
        title = item.get("title", "")
        snippet = item.get("summary", "")
        date = item.get("date", "")
        lines.append(f"{i}. : {title}")
        if date:
            lines.append(f" : {date}")
        if snippet:
            lines.append(f" : {snippet}")

    return "\n".join(lines)


async def _search_tavily(api_key: str, query: str, max_results: int) -> str:
    """TavilyAPI"""
    url = "https://api.tavily.com/search"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "query": query,
        "max_results": max_results,
        "search_depth": "advanced",
        "include_answer": "advanced",
    }
    logger.bind(tag=TAG).debug(f"TavilyPermintaan | URL: {url} | payload: {payload}")
    async with httpx.AsyncClient(timeout=httpx.Timeout(15.0, connect=3.0)) as client:
        response = await client.post(url, json=payload, headers=headers)
    data = response.json()
    logger.bind(tag=TAG).debug(f"TavilyRespons | status: {response.status_code} | data: {data}")

    results = data.get("results", [])
    if not results:
        return "Hasil. "

    answer = data.get("answer", "")
    lines = [f"[Hasil]\n: {answer}"]
    # for i, item in enumerate(results, 1):
    # title = item.get("title", "")
    #     summary = item.get("content", "")
    # lines.append(f"{i}. : {title}")
    #     if summary:
    # lines.append(f" : {summary}")

    return "\n".join(lines)


async def _search_serply(api_key: str, query: str, max_results: int) -> str:
    """SerplyAPI"""
    url = "https://api.serply.io/v1/search"
    headers = {
        "X-Api-Key": api_key,
        "User-Agent": "mrgreat-server",
    }
    # Serply10, num, 
    params = {"q": query, "num": min(max_results, 10)}
    logger.bind(tag=TAG).debug(f"SerplyPermintaan | URL: {url} | params: {params}")
    async with httpx.AsyncClient(timeout=httpx.Timeout(15.0, connect=3.0)) as client:
        response = await client.get(url, params=params, headers=headers)
    data = response.json()
    logger.bind(tag=TAG).debug(f"SerplyRespons | status: {response.status_code}")

    if response.status_code != 200:
        detail = data.get("detail", "") if isinstance(data, dict) else ""
        logger.bind(tag=TAG).error(
            f"SerplyGagal | status: {response.status_code} | detail: {detail}"
        )
        return "Permintaan gagal, Silakan API Key. "

    results = data.get("results", [])
    if not results:
        return "Hasil. "

    lines = ["[Hasil]"]
    for i, item in enumerate(results[:max_results], 1):
        title = item.get("title", "")
        snippet = item.get("description", "")
        lines.append(f"{i}. : {title}")
        if snippet:
            lines.append(f" : {snippet}")

    return "\n".join(lines)


async def _search_outcrawl(api_key: str, query: str, max_results: int) -> str:
    """OutcrawlAPI"""
    url = "https://api.outcrawl.ai/v1/search"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "mrgreat-server",
    }
    # Outcrawl20
    payload = {"query": query, "limit": max(1, min(max_results, 20))}
    logger.bind(tag=TAG).debug(f"OutcrawlPermintaan | URL: {url} | payload: {payload}")
    async with httpx.AsyncClient(timeout=httpx.Timeout(15.0, connect=3.0)) as client:
        response = await client.post(url, json=payload, headers=headers)
    data = response.json()
    logger.bind(tag=TAG).debug(f"OutcrawlRespons | status: {response.status_code}")

    if response.status_code != 200:
        # Kesalahan {"code": "...", "message": "...", "details": {}}, 
        # code 
        code = data.get("code", "") if isinstance(data, dict) else ""
        detail = data.get("message", "") if isinstance(data, dict) else ""
        logger.bind(tag=TAG).error(
            f"OutcrawlGagal | status: {response.status_code} | code: {code} | detail: {detail}"
        )
        if code == "quota_exceeded":
            # code: Permintaan, credits
            return ", Silakan Outcrawl. "
        if code == "unauthorized":
            return "Permintaan gagal, Silakan API Key. "
        # code(bad_request, no_capacity, search_refused, internal)
        # , 
        return "Permintaan gagal, Silakan . "

    hits = data.get("hits", [])
    if not hits:
        return "Hasil. "

    lines = ["[Hasil]"]
    for i, item in enumerate(hits[:max_results], 1):
        title = item.get("title") or ""
        snippet = item.get("snippet", "")
        lines.append(f"{i}. : {title}")
        if snippet:
            lines.append(f" : {snippet}")

    return "\n".join(lines)


async def _search_specstream(api_key: str, query: str, max_results: int) -> str:
    """SpecStreamAPI"""
    url = "https://api.specstream.ai/v1/web-search"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "User-Agent": "mrgreat-server",
    }
    # 10, num110
    params = {"q": query, "num": max(1, min(max_results, 10))}
    logger.bind(tag=TAG).debug(f"SpecStreamPermintaan | URL: {url} | params: {params}")
    async with httpx.AsyncClient(timeout=httpx.Timeout(15.0, connect=3.0)) as client:
        response = await client.get(url, params=params, headers=headers)
    data = response.json()
    logger.bind(tag=TAG).debug(f"SpecStreamRespons | status: {response.status_code}")

    if response.status_code != 200:
        # Kesalahan {"error": {"code": "...", "message": "...", "details": {}}}
        error = data.get("error", {}) if isinstance(data, dict) else {}
        code = error.get("code", "") if isinstance(error, dict) else ""
        detail = error.get("message", "") if isinstance(error, dict) else ""
        logger.bind(tag=TAG).error(
            f"SpecStreamGagal | status: {response.status_code} | code: {code} | detail: {detail}"
        )
        if code in ("missing_api_key", "invalid_token"):
            return "Permintaan gagal, Silakan API Key. "
        if code in ("insufficient_balance", "payment_required"):
            return ", Silakan SpecStream. "
        # code(rate_limited, capacity, bad_request)
        return "Permintaan gagal, Silakan . "

    page = data.get("data") or {}
    sources = page.get("sources", [])
    if not sources:
        return "Hasil. "

    lines = ["[Hasil]"]
    answer = (page.get("answer") or {}).get("value", "")
    if answer:
        lines.append(f": {answer}")
    for i, item in enumerate(sources[:max_results], 1):
        title = item.get("title") or ""
        snippet = item.get("snippet", "")
        date = item.get("published") or ""
        lines.append(f"{i}. : {title}")
        if date:
            lines.append(f" : {date}")
        if snippet:
            lines.append(f" : {snippet}")

    return "\n".join(lines)


@register_function("web_search", WEB_SEARCH_FUNCTION_DESC, ToolType.SYSTEM_CTL)
async def web_search(conn: "ConnectionHandler", query: str = None):
    logger.bind(tag=TAG).info(f"web_search | query={query}")
    if not query:
        return ActionResponse(Action.REQLLM, "Silakan . ", None)

    web_search_config = conn.config.get("plugins", {}).get("web_search", {})
    provider = web_search_config.get("provider", "").lower()
    max_results = int(web_search_config.get("max_results", 3))
    logger.bind(tag=TAG).info(f"web_search Konfigurasi | provider={provider} | max_results={max_results} | config_keys={list(web_search_config.keys())}")

    api_key = web_search_config.get("api_key", "")
    if not api_key:
        return ActionResponse(
            Action.REQLLM,
            "belum dikonfigurasiAPI Key, Silakan File Konfigurasi. ",
            None,
        )

    try:
        if provider == "metaso":
            result_text = await _search_metaso(api_key, query, max_results)
        elif provider == "tavily":
            result_text = await _search_tavily(api_key, query, max_results)
        elif provider == "serply":
            result_text = await _search_serply(api_key, query, max_results)
        elif provider == "outcrawl":
            result_text = await _search_outcrawl(api_key, query, max_results)
        elif provider == "specstream":
            result_text = await _search_specstream(api_key, query, max_results)
        else:
            return ActionResponse(
                Action.REQLLM,
                f"belum dikonfigurasiKonfigurasitidak valid(: {provider}), Silakan Konfigurasi. ",
                None,
            )
        logger.bind(tag=TAG).info(f"Hasil:\n{result_text}")
    except httpx.TimeoutException:
        logger.bind(tag=TAG).error("Permintaan habis waktu")
        result_text = "Permintaan habis waktu, Silakan . "
    except httpx.HTTPStatusError as e:
        logger.bind(tag=TAG).error(f"Permintaan gagal: {e}")
        result_text = "Permintaan gagal, Silakan . "
    except Exception as e:
        logger.bind(tag=TAG).error(f"Pengecualian: {e}")
        result_text = "Pengecualian, Silakan . "

    return ActionResponse(Action.REQLLM, result_text, None)
