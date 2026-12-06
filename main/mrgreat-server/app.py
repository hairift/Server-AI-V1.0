import sys
import uuid
import signal
import asyncio
from aioconsole import ainput
from config.settings import load_config
from config.logger import setup_logging
from core.utils.util import get_local_ip, validate_mcp_endpoint
from core.http_server import SimpleHttpServer
from core.websocket_server import WebSocketServer
from core.utils.util import check_ffmpeg_installed
from core.utils.gc_manager import get_gc_manager
from core.handle.helloHandle import preheat_wakeup_audio_cache
from core.knowledge import get_campus_rag

TAG = __name__
logger = setup_logging()


async def wait_for_exit() -> None:
    """Menunggu sinyal keluar (Ctrl-C / SIGTERM)."""
    loop = asyncio.get_running_loop()
    stop_event = asyncio.Event()

    if sys.platform != "win32":
        for sig in (signal.SIGINT, signal.SIGTERM):
            loop.add_signal_handler(sig, stop_event.set)
        await stop_event.wait()
    else:
        try:
            await asyncio.Future()
        except KeyboardInterrupt:
            pass


async def monitor_stdin():
    """Memantau input standar (stdin) secara aman agar event loop tetap responsif."""
    while True:
        try:
            await ainput()
        except (EOFError, OSError, RuntimeError):
            await asyncio.sleep(3600)
            return


async def main():
    check_ffmpeg_installed()
    config = await load_config()

    # Prioritas auth_key: server.auth_key > manager-api.secret > UUID acak
    auth_key = config["server"].get("auth_key", "")
    if not auth_key or len(auth_key) == 0 or "your" in auth_key.lower():
        auth_key = config.get("manager-api", {}).get("secret", "")
        if not auth_key or len(auth_key) == 0 or "your" in auth_key.lower():
            auth_key = str(uuid.uuid4().hex)
    config["server"]["auth_key"] = auth_key

    stdin_task = asyncio.create_task(monitor_stdin())

    # Panaskan cache audio kata bangun dan indeks RAG Kampus UCIC sejak awal
    asyncio.create_task(preheat_wakeup_audio_cache())
    try:
        if config.get("knowledge_base", {}).get("enabled", True):
            get_campus_rag(config)
    except Exception as e:
        logger.bind(tag=TAG).warning(f"Gagal memuat awal UCIC Campus RAG: {e}")

    # Jalankan GC Manager setiap 5 menit
    gc_manager = get_gc_manager(interval_seconds=300)
    await gc_manager.start()

    # Jalankan Server WebSocket & HTTP OTA/Vision
    ws_server = WebSocketServer(config)
    ws_task = asyncio.create_task(ws_server.start())
    ota_server = SimpleHttpServer(config)
    ota_task = asyncio.create_task(ota_server.start())

    read_config_from_api = config.get("read_config_from_api", False)
    port = int(config["server"].get("http_port", 8003))
    if not read_config_from_api:
        logger.bind(tag=TAG).info(
            "Endpoint OTA\t\thttp://{}:{}/mrgreat/ota/",
            get_local_ip(),
            port,
        )
    logger.bind(tag=TAG).info(
        "Endpoint Vision\thttp://{}:{}/mcp/vision/explain",
        get_local_ip(),
        port,
    )
    mcp_endpoint = config.get("mcp_endpoint", None)
    if mcp_endpoint and "your" not in mcp_endpoint.lower():
        if validate_mcp_endpoint(mcp_endpoint):
            logger.bind(tag=TAG).info("Endpoint MCP\t{}", mcp_endpoint)
            mcp_endpoint = mcp_endpoint.replace("/mcp/", "/call/")
            config["mcp_endpoint"] = mcp_endpoint
        else:
            logger.bind(tag=TAG).error("Format endpoint MCP tidak valid")
            config["mcp_endpoint"] = ""

    websocket_port = 8000
    server_config = config.get("server", {})
    if isinstance(server_config, dict):
        websocket_port = int(server_config.get("port", 8000))

    logger.bind(tag=TAG).info(
        "Alamat WebSocket\tws://{}:{}/mrgreat/v1/",
        get_local_ip(),
        websocket_port,
    )
    logger.bind(tag=TAG).info(
        "=== MrGreat Server (UCIC) siap menerima koneksi ESP32 ==="
    )

    try:
        await wait_for_exit()
    except asyncio.CancelledError:
        print("Tugas dibatalkan, membersihkan sumber daya...")
    finally:
        await gc_manager.stop()
        stdin_task.cancel()
        ws_task.cancel()
        if ota_task:
            ota_task.cancel()

        await asyncio.wait(
            [stdin_task, ws_task, ota_task] if ota_task else [stdin_task, ws_task],
            timeout=3.0,
            return_when=asyncio.ALL_COMPLETED,
        )
        print("MrGreat Server telah dimatikan.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Dihentikan secara manual oleh pengguna.")
