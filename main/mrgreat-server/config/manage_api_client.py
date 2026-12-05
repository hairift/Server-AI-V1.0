import os
import base64
import asyncio
import functools
import threading
import traceback
from typing import Optional, Dict

import httpx

TAG = __name__

# _retry_wait : safe_close ~100ms , 
_RETRY_WAIT_SLICE = 0.1


class DeviceNotFoundException(Exception):
    pass


class DeviceBindException(Exception):
    def __init__(self, bind_code):
        self.bind_code = bind_code
        super().__init__(f"PerangkatPengecualian, : {bind_code}")


class ManageApiShutdownError(Exception):
    """safe_close Pengecualian, __cause__ Gagal. """


class ManageApiClient:
    _instance = None
    _instance_lock = threading.Lock()  # _instance _closed 
    _secret = None
    _closed = False  # safe_close() True, TutupBuatKoneksi

    def __new__(cls, config):
        """, KonfigurasiParameter"""
        with cls._instance_lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._init_client(config)
            return cls._instance

    @classmethod
    def _init_client(cls, config):
        """InisialisasiKonfigurasi(BuatKlien)"""
        cls.config = config.get("manager-api")

        if not cls.config:
            raise Exception("manager-apiKonfigurasiKesalahan")

        if not cls.config.get("url") or not cls.config.get("secret"):
            raise Exception("manager-apiurlsecretKonfigurasiKesalahan")

        if "" in cls.config.get("secret"):
            raise Exception("Silakan Konfigurasimanager-apisecret")

        cls._secret = cls.config.get("secret")
        cls.max_retries = cls.config.get("max_retries", 6)  # 
        cls.retry_delay = cls.config.get("retry_delay", 10)  # ()
        # Buat AsyncClient, Buat
        cls._closed = False

    @classmethod
    def _build_client(cls) -> httpx.AsyncClient:
        """Permintaan() AsyncClient. 

 : ``async with`` loop Tutup, PermintaanCache; , Permintaan. 
 """
        with cls._instance_lock:
            if cls._closed:
                raise Exception("ManageApiClientTutup, BuatHTTPKlien")
            base_url = cls.config.get("url")
            secret = cls._secret
            timeout = cls.config.get("timeout", 30)
        return httpx.AsyncClient(
            base_url=base_url,
            headers={
                "User-Agent": f"PythonClient/2.0 (PID:{os.getpid()})",
                "Accept": "application/json",
                "Authorization": "Bearer " + secret,
            },
            timeout=timeout,
            # KoneksiPermintaan; keepalive_expiry retry_delay, 
            # Koneksi. 
            limits=httpx.Limits(
                max_keepalive_connections=1,
                keepalive_expiry=max(30, cls.retry_delay + 5),
            ),
            trust_env=False,
            # verify=True context: httpcore 
            # context(), . 
            verify=True,
        )

    @classmethod
    async def _async_request(
        cls, client: httpx.AsyncClient, method: str, endpoint: str, **kwargs
    ) -> Dict:
        """ client Permintaan; ResponsKoneksi. """
        endpoint = endpoint.lstrip("/")
        response = None
        try:
            response = await client.request(method, endpoint, **kwargs)
            response.raise_for_status()
            result = response.json()
            if result.get("code") == 10041:
                raise DeviceNotFoundException(result.get("msg"))
            elif result.get("code") == 10042:
                raise DeviceBindException(result.get("msg"))
            elif result.get("code") != 0:
                raise Exception(f"APIKesalahan: {result.get('msg', 'Tidak diketahuiKesalahan')}")
            return result.get("data")
        finally:
            if response is not None:
                try:
                    await response.aclose()
                except Exception:
                    # : Pengecualian, Pengecualian, 
                    pass

    @classmethod
    def _should_retry(cls, exception: Exception) -> bool:
        """Pengecualian"""
        # KoneksiKesalahan
        if isinstance(
            exception, (httpx.ConnectError, httpx.TimeoutException, httpx.NetworkError)
        ):
            return True

        # RPE "without sending a response"(Respons, ); 
        # ProsesPermintaan, . 
        if isinstance(exception, httpx.RemoteProtocolError):
            return "without sending a response" in str(exception)

        # HTTPStatusKesalahan
        if isinstance(exception, httpx.HTTPStatusError):
            status_code = exception.response.status_code
            return status_code in [408, 429, 500, 502, 503, 504]

        return False

    @classmethod
    async def _retry_wait(cls):
        """ safe_close() (100ms _closed). 

 : retry_delay, Tutup. 
 """
        remaining = cls.retry_delay
        while remaining > 0 and not cls._closed:
            step = min(_RETRY_WAIT_SLICE, remaining)
            await asyncio.sleep(step)
            remaining -= step

    @classmethod
    async def _execute_async_request(cls, method: str, endpoint: str, **kwargs) -> Dict:
        """Permintaan. 

 : client , ``async with`` Tutup; safe_close , ( ManageApiShutdownError). 
 """
        client = cls._build_client()
        async with client:
            retry_count = 0

            while retry_count <= cls.max_retries:
                try:
                    # Permintaan
                    return await cls._async_request(client, method, endpoint, **kwargs)
                except Exception as e:
                    # 
                    if retry_count < cls.max_retries and cls._should_retry(e):
                        retry_count += 1
                        print(
                            f"{method} {endpoint} Permintaan gagal, {cls.retry_delay:.1f} {retry_count} "
                        )
                        await cls._retry_wait()
                        if cls._closed:
                            # : raise shutdown 
                            # , 
                            raise ManageApiShutdownError(
                                f"safe_close : {e}") from e
                        continue
                    else:
                        # , Pengecualian
                        raise

    @classmethod
    def _get_instance(cls) -> Optional["ManageApiClient"]:
        """ThreadAmbil. 

 : , _instance(TOCTOU ). 
 """
        with cls._instance_lock:
            return cls._instance

    @classmethod
    def safe_close(cls):
        """TutupPermintaan; PermintaanKlien. 

 Permintaan; , ( _retry_wait). 
 """
        with cls._instance_lock:
            cls._closed = True
            cls._instance = None


def api_guard(error_msg: str = None, raise_when_closed: bool = False):
    """: Ambil, Pengecualian

 - _get_instance() Ambil, 
 Parameter, safe_close() TOCTOU ; 
 - InisialisasiTutup: raise_when_closed=True Pengecualian
 (MulaiPath), None(ThreadPath); 
 - error_msg None PermintaanPengecualian, None; 
 None Pengecualian, Proses. 
 """

    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            instance = ManageApiClient._get_instance()
            if instance is None:
                if raise_when_closed:
                    raise Exception("ManageApiClientInisialisasiTutup")
                return None
            if error_msg is None:
                return await func(instance, *args, **kwargs)
            try:
                return await func(instance, *args, **kwargs)
            except Exception as e:
                # : httpx / UraiPengecualian; Pengecualian
                # message(Pesan, )
                if isinstance(e, (httpx.HTTPError, ValueError)):
                    print(f"{error_msg}: {e}\n{traceback.format_exc()}")
                else:
                    print(f"{error_msg}: {e}")
                return None

        return wrapper

    return decorator


@api_guard(raise_when_closed=True)
async def get_server_config(instance) -> Optional[Dict]:
    """AmbilServerKonfigurasi"""
    return await instance._execute_async_request("POST", "/config/server-base")


@api_guard(raise_when_closed=True)
async def get_agent_models(
    instance, mac_address: str, client_id: str, selected_module: Dict
) -> Optional[Dict]:
    """AmbilKonfigurasi Model"""
    return await instance._execute_async_request(
        "POST",
        "/config/agent-models",
        json={
            "macAddress": mac_address,
            "clientId": client_id,
            "selectedModule": selected_module,
        },
    )


@api_guard("AmbilGagal")
async def get_correct_words(instance, mac_address: str) -> Optional[Dict]:
    """AmbilAgen AI"""
    return await instance._execute_async_request(
        "POST", "/config/correct-words",
        json={"macAddress": mac_address}
    )


@api_guard("SimpanGagal")
async def generate_and_save_chat_summary(instance, session_id: str) -> Optional[Dict]:
    """Simpan(Thread, Tutup None)"""
    return await instance._execute_async_request(
        "POST",
        f"/agent/chat-summary/{session_id}/save",
    )


@api_guard("SimpanGagal")
async def generate_and_save_chat_title(instance, session_id: str) -> Optional[Dict]:
    """Simpan(Thread, Tutup None)"""
    return await instance._execute_async_request(
        "POST",
        f"/agent/chat-title/{session_id}/generate",
    )


@api_guard("TTSGagal")
async def report(
    instance, mac_address: str, session_id: str, chat_type: int, content: str, audio, report_time
) -> Optional[Dict]:
    """"""
    if not content:
        return None
    return await instance._execute_async_request(
        "POST",
        f"/agent/chat-history/report",
        json={
            "macAddress": mac_address,
            "sessionId": session_id,
            "chatType": chat_type,
            "content": content,
            "reportTime": report_time,
            "audioBase64": (
                base64.b64encode(audio).decode("utf-8") if audio else None
            ),
        },
    )


@api_guard("Gagal")
async def lookup_address_book(instance, caller_mac: str, nickname: str) -> Optional[Dict]:
    """Perangkat"""
    return await instance._execute_async_request(
        "GET",
        f"/device/address-book/lookup?callerMac={caller_mac}&nickname={nickname}",
    )


def init_service(config):
    ManageApiClient(config)


def manage_api_http_safe_close():
    ManageApiClient.safe_close()
