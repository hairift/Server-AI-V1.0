"""Pytest configuration — must run BEFORE any test imports project modules.

Adds the mrgreat-server directory to sys.path so the existing implicit
relative imports (`from core.utils.textUtils import ...`) resolve.

External-API mock toggle (default: mocked)
-------------------------------------------
The dep-upgrade orchestrator and CI run this test suite *without* any
real API credentials. By default the tests construct the actual provider
objects from ``data/.config.yaml`` but route every network call through
a recording shim, so no traffic leaves the host.

Set ``RUN_LIVE_API_TESTS=1`` to opt in to real network calls. In that
mode the 5-module readiness check runs in strict form (any missing key
→ ``sys.exit(3)``), the mock shims are uninstalled, and tests hit the
real providers.

Configuration loading
---------------------
Always uses the file-merge path (``config.yaml`` + ``data/.config.yaml``).
``manager-api`` is intentionally NOT contacted — pytest must work in a
single-module deployment.
"""
from __future__ import annotations

import os
import sys
import types
from pathlib import Path

import yaml

# Windows console Default GBK ; emoji / print , UTF-8. 
try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))


# ---------------------------------------------------------------------------
# opuslib_next stub: import ; AudioGagal, try/except
# ---------------------------------------------------------------------------
try:
    import opuslib_next  # noqa: F401
except Exception as _opus_import_error:
    # opuslib_next ctypes , pip Python , 
    # libopus.so. runner libopus import Gagal, . 
    # import , libopus 
    # (apt-get install libopus0, Dockerfile-server-base ). 
    print(
        f"[conftest] opuslib_next , : {_opus_import_error}",
        flush=True,
    )

    def _opus_unavailable(_self, *_args, **_kwargs):
        raise RuntimeError(
            "libopus , Opus . "
            ": apt-get install libopus0( Dockerfile-server-base )"
        )

    _stub = types.ModuleType("opuslib_next")
    _stub.Encoder = type(
        "Encoder", (), {"__init__": lambda *a, **kw: None, "encode": _opus_unavailable}
    )
    _stub.Decoder = type(
        "Decoder", (), {"__init__": lambda *a, **kw: None, "decode": _opus_unavailable}
    )
    _stub.APPLICATION_AUDIO = 0
    _stub.OpusError = type("OpusError", (Exception,), {})
    _stub.constants = types.SimpleNamespace()
    sys.modules["opuslib_next"] = _stub
    for sub in ("api", "exceptions"):
        sys.modules[f"opuslib_next.{sub}"] = types.ModuleType(f"opuslib_next.{sub}")


# ---------------------------------------------------------------------------
# KonfigurasiMuat: Berkas
# ---------------------------------------------------------------------------
# : 
# 1. ``PYTEST_CONFIG_FILE`` Berkas( — Konfigurasi)
# 2. data/.config.yaml( / Konfigurasi)
_DEFAULT_CUSTOM = _PROJECT_ROOT / "data" / ".config.yaml"
_CUSTOM_CONFIG = Path(os.environ["PYTEST_CONFIG_FILE"]) if os.environ.get(
    "PYTEST_CONFIG_FILE"
) else _DEFAULT_CUSTOM


def _load_via_file_merge() -> dict:
    """Berkas: config.yaml + data/.config.yaml. . """
    from config.config_loader import merge_configs

    config: dict = {}
    default_path = _PROJECT_ROOT / "config.yaml"
    if default_path.exists():
        config = yaml.safe_load(default_path.read_text(encoding="utf-8")) or {}

    if _CUSTOM_CONFIG.exists():
        custom = yaml.safe_load(_CUSTOM_CONFIG.read_text(encoding="utf-8")) or {}
        config = merge_configs(config, custom)

    return config


# ( fail-fast, API). 
# ``load_config`` manager-api , pytest . 
if _CUSTOM_CONFIG.exists():
    _raw_custom = yaml.safe_load(_CUSTOM_CONFIG.read_text(encoding="utf-8")) or {}
    _api_cfg = _raw_custom.get("manager-api", {})
    _has_url = bool(_api_cfg.get("url"))
    _has_secret = bool(_api_cfg.get("secret")) and "" not in str(
        _api_cfg.get("secret", "")
    )
    if _has_url and _has_secret:
        print(
            "\n[conftest] ============================================================\n"
            "[conftest] FAIL: (manager-api.url + secret Konfigurasi), \n"
            "[conftest] pytest tidak didukung. \n"
            "[conftest] : manager-api server.secret token, \n"
            "[conftest] sys:role:superAdmin Izin, \n"
            "[conftest] LLM/TTS/Memory configJson( api_key). \n"
            "[conftest] : \n"
            "[conftest] 1) manager-web → Parameter → Konfigurasi Model, \n"
            "[conftest] LLM/TTS/Memory configJson \n"
            "[conftest] 2) data/.config.yaml( config.yaml )\n"
            "[conftest] 3) data/.config.yaml manager-api \n"
            "[conftest] 4) pytest\n"
            "[conftest] ============================================================",
            flush=True,
        )
        sys.exit(2)


# Berkas: 
CONFIG: dict = _load_via_file_merge()


# ---------------------------------------------------------------------------
# : ``load_config`` / ``get_server_config`` Konfigurasi
# CONFIG, ``config.config_loader.load_config`` 
# ``data/.config.yaml``(DefaultKonfigurasi)
# manager-api . 
# ---------------------------------------------------------------------------
async def _load_config_patched(*_args, **_kwargs):
    return CONFIG


async def _get_server_config_patched(*_args, **_kwargs):
    return None


def _init_service_noop(_config):
    """ ``init_service`` ``ManageApiClient``. """
    return None


import config.config_loader as _cl  # noqa: E402
import config.manage_api_client as _mac  # noqa: E402
_cl.load_config = _load_config_patched
_mac.init_service = _init_service_noop
_mac.get_server_config = _get_server_config_patched
# ManageApiClient , . 
_mac.ManageApiClient._instance = None
_mac.ManageApiClient._closed = True


# ---------------------------------------------------------------------------
# Konfigurasi helper(test )
# ---------------------------------------------------------------------------
def get_provider_config(module: str, provider_name: str | None = None) -> dict:
    """ provider config dict. 

 - provider_name=None: ``selected_module[module]``
 - 
 {} . 
 """
    if provider_name is None:
        provider_name = CONFIG.get("selected_module", {}).get(module)
    if not provider_name:
        return {}
    return CONFIG.get(module, {}).get(provider_name, {}) or {}


def get_selected_provider_name(module: str) -> str | None:
    return CONFIG.get("selected_module", {}).get(module)


def get_provider_type(module: str, provider_name: str | None = None) -> str | None:
    """ ``create_instance`` type ( section ). 

 ( core/utils/modules_initialize.py): type tidak ditemukan section . 
 """
    cfg = get_provider_config(module, provider_name)
    if not cfg:
        return None
    return cfg.get("type") or (provider_name or get_selected_provider_name(module))


def has_real_key(config: dict, *keys: str) -> bool:
    """ key Kunci API. 

 : / "..." / "placeholder" / "none" / "ollama"
 (Ollama, config.yamlDefault"ollama"). 
 """
    if not config:
        return False
    for key in keys:
        val = config.get(key)
        if val is None:
            continue
        s = str(val).strip().lower()
        if not s or s == "none" or s == "ollama":
            continue
        if s.startswith("") or "placeholder" in s:
            continue
        return True
    return False


# ---------------------------------------------------------------------------
# Default mock : HTTP/SDK , Kunci API
# ---------------------------------------------------------------------------
LIVE_API_TESTS: bool = os.environ.get("RUN_LIVE_API_TESTS") == "1"

# SDK Daftar. ( import). 
# Mock sys.modules, Pengecualian / Klien. 
_MOCKED_MODULES: tuple[str, ...] = (
    # : openai / httpx / requests conda , 
    # shim module ``openai.types`` / ``httpx.AsyncClient`` 
    # Urai. shim(__getattr__ import Path). 
    "anthropic",
    "dashscope",
    "tencentcloud",
    "xunfei",
    "vosk",
    "edge_tts",
    "elevenlabs",
    "mem0",
    "mem0ai",
    "freezegun",
)

# shim — import 
# (funasr torch, torch DLL Path), GPU , mock . 
_FORCE_SHIM_MODULES: tuple[str, ...] = (
    "funasr",
    "torch",
    "torchaudio",
    "modelscope",
)


def _try_import_real(name: str) -> bool:
    """Muat( import, importer.find_spec). 

 ``__import__`` (funasr torch ), 
 sys.path / site-packages . 
 """
    import importlib.util

    spec = importlib.util.find_spec(name)
    return spec is not None


class _RecordingShim:
    """A no-op stand-in for any object reachable through a shimmed module.

    Acts as both a callable and an attribute container: every attribute
    access returns a callable that records the call and yields another
    shim. Used as a base class for fake exception classes so
    ``except httpx.ConnectError`` blocks evaluate correctly.
    """

    _calls: list = []

    def __init__(self, *_args, **_kwargs):
        pass

    def __getattr__(self, attr):
        def _record(*args, **kwargs):
            type(self)._calls.append((attr, args, kwargs))
            return _RecordingShim()

        return _record

    def __call__(self, *args, **kwargs):
        type(self)._calls.append(("__call__", args, kwargs))
        return _RecordingShim()


class _ShimModule(types.ModuleType):
    """PEP 562 module — any attribute access returns a recording shim."""

    def __getattr__(self, attr):
        if attr in ("__path__", "__loader__", "__spec__"):
            raise AttributeError(attr)
        # Cache so identity stays stable across accesses.
        value = _RecordingShim()
        setattr(self, attr, value)
        return value


def _install_mock_layer() -> None:
    """Insert PEP 562 shims for every third-party SDK in :data:`_MOCKED_MODULES`.

    Exception classes (e.g. ``httpx.ConnectError``) become ``_RecordingShim``
    subclasses — so ``except`` blocks match and ``isinstance`` checks pass.
    Common callable symbols (``Client`` / ``OpenAI`` / ``AutoModel``) are
    pre-bound to the shim type so ``Client(...)`` constructions succeed.

    If a real package is already importable (e.g. openai installed in conda),
    we leave it alone — shimming would break submodule resolution like
    ``openai.types``.
    """
    for name in list(_MOCKED_MODULES) + list(_FORCE_SHIM_MODULES):
        if name in sys.modules and isinstance(sys.modules[name], _ShimModule):
            continue
        if name not in _FORCE_SHIM_MODULES and _try_import_real(name):
            # Real package is available — use it. We'll patch network I/O
            # at the request layer in mock mode (see below).
            continue
        shim = _ShimModule(name)
        shim.OpenAI = _RecordingShim
        shim.AsyncOpenAI = _RecordingShim
        shim.Client = _RecordingShim
        shim.AsyncClient = _RecordingShim
        shim.AutoModel = _RecordingShim
        shim.completions = _RecordingShim()
        shim.chat = _RecordingShim()
        shim.exceptions = _ShimModule(f"{name}.exceptions")
        sys.modules[name] = shim
        sys.modules[f"{name}.exceptions"] = shim.exceptions

    # asyncio.sleep Waktu. 
    import asyncio

    async def _fast_sleep(_seconds):
        return None

    asyncio.sleep = _fast_sleep  # type: ignore[assignment]

    # mock: httpx Muat, send 
    # ConnectError , ``_should_retry`` ``raise``, 
    # Permintaan. Live . 
    if not LIVE_API_TESTS:
        try:
            import httpx as _httpx

            async def _fake_async_send(self, request, **kwargs):
                raise _httpx.ConnectError("MOCK: connect refused")

            def _fake_send(self, request, **kwargs):
                raise _httpx.ConnectError("MOCK: connect refused")

            # send , . (openai 2.x 
            # SyncHttpxClientWrapper) httpx.Client Permintaan, 
            # , Permintaan
            # AttributeError, mock 
            _httpx.AsyncClient.send = _fake_async_send  # type: ignore[assignment]
            _httpx.Client.send = _fake_send  # type: ignore[assignment]
        except ImportError:
            pass


if not LIVE_API_TESTS:
    _install_mock_layer()


# ---------------------------------------------------------------------------
# Live-mode MulaiValidasi: BerkasMuat
# ---------------------------------------------------------------------------
if LIVE_API_TESTS:
    print("[conftest] OK: (BerkasKonfigurasi)")


_REQUIRED_MODULES = ("ASR", "LLM", "TTS", "Memory", "VAD")
_SECRET_FIELDS = (
    "api_key", "token", "access_token", "authorization",
    "secret_key", "access_key", "app_id", "app_secret",
    "bot_id", "user_id",
)


def _check_modules_ready() -> None:
    """Live : 5 . Mock soft warning. """
    problems: list[str] = []
    selected = CONFIG.get("selected_module") or {}
    for module in _REQUIRED_MODULES:
        provider_name = selected.get(module)
        if not provider_name:
            problems.append(f"{module} selected_module Konfigurasi(dev )")
            continue
        cfg = CONFIG.get(module, {}).get(provider_name)
        if not cfg:
            problems.append(
                f"{module}.{provider_name} Konfigurasi(CFG Kamus provider)"
            )
            continue
        # OllamaPenyediakey, 
        if str(cfg.get("type", "")).lower() == "ollama":
            continue
        secret_keys_present = [k for k in _SECRET_FIELDS if k in cfg]
        if secret_keys_present and not any(
            has_real_key(cfg, k) for k in secret_keys_present
        ):
            problems.append(
                f"{module}.{provider_name} secret "
                f"{secret_keys_present} (dev key)"
            )
    if not problems:
        return
    if LIVE_API_TESTS:
        msg = (
            "\n[conftest] ============================================================\n"
            "[conftest] FAIL: pytest 5 . \n"
            "[conftest] /: \n"
            + "\n".join(f"[conftest]   - {p}" for p in problems)
            + "\n[conftest] data/.config.yaml 5 "
            "(ASR/LLM/TTS/Memory/VAD) pytest. \n"
            "[conftest] ============================================================"
        )
        print(msg, file=sys.stderr, flush=True)
        sys.exit(3)
    print(
        "[conftest] NOTE: Default mock — , pytest : \n - "
        + "\n  - ".join(problems)
        + "\n[conftest] Permintaan: export RUN_LIVE_API_TESTS=1 . ",
        flush=True,
    )


_check_modules_ready()


# ---------------------------------------------------------------------------
# : mock Pengguna
# ---------------------------------------------------------------------------
if not LIVE_API_TESTS:
    print(
        "[conftest] MOCK (Default): HTTP/SDK shim, Permintaan. \n"
        "[conftest] Permintaan: export RUN_LIVE_API_TESTS=1 pytest tests/ -v",
        flush=True,
    )


import pytest  # noqa: E402  (after conftest hooks so pytest is initialised)


def pytest_collection_modifyitems(config, items):
    """Live : ``live_api`` Kunci API( skip). """
    if LIVE_API_TESTS:
        return
    # Mock skip: ( shim). 
    return
