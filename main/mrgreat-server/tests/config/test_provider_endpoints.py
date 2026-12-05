"""PenyediaDefault: provider base_url . 

: ``config.yaml`` provider ``base_url`` / ``url`` 
Dokumen, provider . : ``VLLM``
 ``XunfeiSparkLLM`` ``LLM.DoubaoLLM`` Alamat
(ark.cn-beijing.volces.com), api_key 
, ``model_name: lite`` tidak ditemukan. 

 Konfigurasi -> . Tambah provider
. 

: **** ``config.yaml``, Pengguna
``data/.config.yaml`` Hasil —— Default. 
"""
from __future__ import annotations

from urllib.parse import urlparse

import pytest

from config.config_loader import get_project_dir, read_config


# (, provider , )
PROVIDER_ENDPOINT_HOSTS = [
    ("LLM", "AliLLM", "dashscope.aliyuncs.com"),
    ("LLM", "AliAppLLM", "dashscope.aliyuncs.com"),
    ("LLM", "ChatGLMLLM", "bigmodel.cn"),
    ("LLM", "DeepSeekLLM", "deepseek.com"),
    ("LLM", "DifyLLM", "dify.ai"),
    ("LLM", "DoubaoLLM", "volces.com"),
    ("LLM", "VolcesAiGatewayLLM", "volces.com"),
    ("VLLM", "ChatGLMVLLM", "bigmodel.cn"),
    ("VLLM", "QwenVLVLLM", "dashscope.aliyuncs.com"),
    ("VLLM", "XunfeiSparkLLM", "xf-yun.com"),
    ("ASR", "OpenaiASR", "api.openai.com"),
    ("ASR", "GroqASR", "api.groq.com"),
    ("ASR", "Qwen3ASRFlash", "dashscope.aliyuncs.com"),
    ("TTS", "OpenAITTS", "api.openai.com"),
    ("TTS", "DoubaoTTS", "bytedance.com"),
    ("TTS", "TTS302AI", "302ai.cn"),
    ("TTS", "VolcesAiGatewayTTS", "volces.com"),
]


@pytest.fixture(scope="module")
def default_config():
    """DefaultKonfigurasi(Pengguna data/.config.yaml ). """
    return read_config(get_project_dir() + "config.yaml")


def _endpoint_of(block: dict) -> str:
    """ provider Konfigurasi. 

 : ``core/providers/vllm/openai.py`` 
 ``core/providers/llm/openai/openai.py`` ``base_url`` , 
 ``url`` ; TTS ``api_url``. 
 """
    return block.get("base_url") or block.get("url") or block.get("api_url") or ""


@pytest.mark.parametrize(
    "module,provider,expected_host",
    PROVIDER_ENDPOINT_HOSTS,
    ids=[f"{m}.{p}" for m, p, _ in PROVIDER_ENDPOINT_HOSTS],
)
def test_provider_endpoint_matches_platform(
    default_config, module, provider, expected_host
):
    """provider . """
    block = default_config.get(module, {}).get(provider)
    assert block is not None, f"config.yaml {module}.{provider} Konfigurasi"

    endpoint = _endpoint_of(block)
    assert endpoint, f"{module}.{provider} Konfigurasi base_url / url / api_url"

    host = urlparse(endpoint).netloc
    assert expected_host in host, (
        f"{module}.{provider} {endpoint!r} Urai {host!r}, "
        f"( {expected_host!r})—— provider "
    )
