import asyncio
from aiohttp import web
from config.logger import setup_logging
from core.api.ota_handler import OTAHandler
from core.api.vision_handler import VisionHandler

TAG = __name__


class SimpleHttpServer:
    def __init__(self, config: dict):
        self.config = config
        self.logger = setup_logging()
        self.ota_handler = OTAHandler(config)
        self.vision_handler = VisionHandler(config)

    def _get_websocket_url(self, local_ip: str, port: int) -> str:
        """Mendapatkan alamat WebSocket MrGreat Server."""
        server_config = self.config["server"]
        websocket_config = server_config.get("websocket")

        if websocket_config and "your-ip" not in websocket_config:
            return websocket_config
        return f"ws://{local_ip}:{port}/mrgreat/v1/"

    async def start(self):
        try:
            server_config = self.config["server"]
            read_config_from_api = self.config.get("read_config_from_api", False)
            host = server_config.get("ip", "0.0.0.0")
            port = int(server_config.get("http_port", 8003))

            if port:
                app = web.Application()

                if not read_config_from_api:
                    # Endpoint OTA mendukung rute utama /mrgreat/ota/ dan kompatibilitas /xiaozhi/ota/
                    app.add_routes(
                        [
                            web.get("/mrgreat/ota/", self.ota_handler.handle_get),
                            web.post("/mrgreat/ota/", self.ota_handler.handle_post),
                            web.options("/mrgreat/ota/", self.ota_handler.handle_options),
                            web.get("/mrgreat/ota/download/{filename}", self.ota_handler.handle_download),
                            web.options("/mrgreat/ota/download/{filename}", self.ota_handler.handle_options),
                            web.get("/xiaozhi/ota/", self.ota_handler.handle_get),
                            web.post("/xiaozhi/ota/", self.ota_handler.handle_post),
                            web.options("/xiaozhi/ota/", self.ota_handler.handle_options),
                            web.get("/xiaozhi/ota/download/{filename}", self.ota_handler.handle_download),
                            web.options("/xiaozhi/ota/download/{filename}", self.ota_handler.handle_options),
                        ]
                    )

                app.add_routes(
                    [
                        web.get("/mcp/vision/explain", self.vision_handler.handle_get),
                        web.post("/mcp/vision/explain", self.vision_handler.handle_post),
                        web.options("/mcp/vision/explain", self.vision_handler.handle_options),
                    ]
                )

                runner = web.AppRunner(app)
                await runner.setup()
                site = web.TCPSite(runner, host, port)
                await site.start()

                while True:
                    await asyncio.sleep(3600)
        except Exception as e:
            self.logger.bind(tag=TAG).error(f"Gagal memulai server HTTP: {e}")
            import traceback
            self.logger.bind(tag=TAG).error(traceback.format_exc())
