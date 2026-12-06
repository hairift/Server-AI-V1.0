import httpx
import openai
from openai.types import CompletionUsage
from config.logger import setup_logging
from core.utils.util import check_model_key
from core.providers.llm.base import LLMProviderBase
from urllib.parse import urlparse

TAG = __name__
logger = setup_logging()

# NonaktifParameter(DefaultTutup)
THINKING_DISABLED_DOMAINS = {
    "aliyuncs.com": {"enable_thinking": False},
    "deepseek.com": {"thinking": {"type": "disabled"}},
    "bigmodel.cn": {"thinking": {"type": "disabled"}},
    "moonshot.cn": {"thinking": {"type": "disabled"}},
    "volces.com": {"thinking": {"type": "disabled"}},
    "modelarts-maas.com": {"thinking": {"type": "disabled"}},
}

# : Parameter( MaaS glm-5.3 thinking 400)
THINKING_DISABLED_MODEL_EXCLUSIONS = {
    "modelarts-maas.com": ("glm-5.3",),
}


class LLMProvider(LLMProviderBase):
    def __init__(self, config):
        self.model_name = config.get("model_name")
        # : off/disabled/none/disable | low/medium/high | /=Default
        self.thinking_mode = str(config.get("thinking") or "").strip().lower()
        self.api_key = config.get("api_key")
        # : chat_template_kwargs( vLLM/SGLang OpenAI )
        chat_template_kwargs = config.get("chat_template_kwargs")
        if chat_template_kwargs and not isinstance(chat_template_kwargs, dict):
            logger.bind(tag=TAG).warning(
                f"chat_template_kwargs KonfigurasiFormatKesalahan, , : {chat_template_kwargs!r}")
            chat_template_kwargs = None
        self.chat_template_kwargs = chat_template_kwargs or {}
        if "base_url" in config:
            self.base_url = config.get("base_url")
        else:
            self.base_url = config.get("url")
        
        timeout_config = config.get("timeout")
        if isinstance(timeout_config, dict):
            # Habis waktuKonfigurasi
            custom_timeout = httpx.Timeout(
                pool=timeout_config.get("pool", 2.0),
                connect=timeout_config.get("connect", 3.0),
                write=timeout_config.get("write", 5.0),
                read=timeout_config.get("read", 60.0)
            )
        elif isinstance(timeout_config, (int, float)) and timeout_config > 0:
            # Habis waktuKonfigurasi()
            custom_timeout = httpx.Timeout(timeout_config)
        else:
            # belum dikonfigurasiKonfigurasitidak valid, Default
            custom_timeout = httpx.Timeout(300)

        param_defaults = {
            "max_tokens": int,
            "temperature": lambda x: round(float(x), 1),
            "top_p": lambda x: round(float(x), 1),
            "frequency_penalty": lambda x: round(float(x), 1),
        }

        for param, converter in param_defaults.items():
            value = config.get(param)
            try:
                setattr(
                    self,
                    param,
                    converter(value) if value not in (None, "") else None,
                )
            except (ValueError, TypeError):
                setattr(self, param, None)

        logger.debug(
            f"ParameterInisialisasi: {self.temperature}, {self.max_tokens}, {self.top_p}, {self.frequency_penalty}"
        )

        model_key_msg = check_model_key("LLM", self.api_key)
        if model_key_msg:
            logger.bind(tag=TAG).error(model_key_msg)
        self.client = openai.OpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            timeout=custom_timeout,
            default_headers={
                "User-Agent": "MrGreat-UCIC-Server/1.0",
                "HTTP-Referer": "https://ucic.ac.id",
                "X-Title": "MrGreat UCIC",
            },
        )

    @staticmethod
    def normalize_dialogue(dialogue):
        """ dialogue content Pesan"""
        for msg in dialogue:
            if "role" in msg and "content" not in msg:
                msg["content"] = ""
        return dialogue

    def _apply_thinking_disabled(self, request_params: dict):
        """: Konfigurasi(thinking), Default"""
        mode = getattr(self, "thinking_mode", "")
        if mode in ("keep", "passthrough", "default"):
            # : thinking Parameter(/Parameter, MaaS glm-5.3)
            return
        if mode in ("off", "disabled", "none", "disable"):
            request_params.setdefault("extra_body", {}).update({"thinking": {"type": "disabled"}})
            logger.bind(tag=TAG).info("=off: Nonaktif(Konfigurasi)")
            return
        if mode in ("low", "medium", "high"):
            request_params.setdefault("extra_body", {}).update(
                {"reasoning_effort": mode, "thinking": {"type": "enabled"}})
            logger.bind(tag=TAG).info(f"={mode}: reasoning_effort (Konfigurasi)")
            return
        parsed_url = urlparse(self.base_url)
        domain = parsed_url.netloc
        model_name = (self.model_name or "").lower()
        for disabled_domain, params in THINKING_DISABLED_DOMAINS.items():
            if disabled_domain not in domain:
                continue
            exclusions = THINKING_DISABLED_MODEL_EXCLUSIONS.get(disabled_domain, ())
            if any(ex in model_name for ex in exclusions):
                logger.bind(tag=TAG).info(
                    f" {domain} , {self.model_name} Parameter, ")
                break
            request_params.setdefault("extra_body", {}).update(params)
            logger.bind(tag=TAG).info(f" {domain} Nonaktif, Parameter: {params}")
            break

    def _apply_chat_template_kwargs(self, request_params: dict):
        """ chat_template_kwargs extra_body( vLLM/SGLang OpenAI , )"""
        if self.chat_template_kwargs:
            request_params.setdefault("extra_body", {})["chat_template_kwargs"] = self.chat_template_kwargs

    def response(self, session_id, dialogue, **kwargs):
        dialogue = self.normalize_dialogue(dialogue)

        request_params = {
            "model": self.model_name,
            "messages": dialogue,
            "stream": True,
        }

        # Parameter,ParameterNone
        optional_params = {
            "max_tokens": kwargs.get("max_tokens", self.max_tokens),
            "temperature": kwargs.get("temperature", self.temperature),
            "top_p": kwargs.get("top_p", self.top_p),
            "frequency_penalty": kwargs.get("frequency_penalty", self.frequency_penalty),
        }

        for key, value in optional_params.items():
            if value is not None:
                request_params[key] = value

        # Gateway berbasis WordPress/Ptero AI (wp-json) mengirimkan padding SSE yang tidak kompatibel dengan parser stream SDK;
        # gunakan stream=False yang jauh lebih stabil dan cepat (<1s).
        use_stream = not ("ptero.pro" in (self.base_url or "").lower() or "/wp-json/" in (self.base_url or "").lower())
        request_params["stream"] = use_stream

        # Nonaktif
        self._apply_thinking_disabled(request_params)
        self._apply_chat_template_kwargs(request_params)

        if not use_stream:
            resp = self.client.chat.completions.create(**request_params)
            content = (resp.choices[0].message.content or "") if getattr(resp, "choices", None) else ""
            if "<think>" in content and "</think>" in content:
                content = content.split("</think>")[-1]
            if content.strip():
                yield content.strip()
            return

        responses = self.client.chat.completions.create(**request_params)

        is_active = True
        try:            
            for chunk in responses:
                try:
                    delta = chunk.choices[0].delta if getattr(chunk, "choices", None) else None
                    content = getattr(delta, "content", "") if delta else ""
                except IndexError:
                    content = ""
                if content:
                    if "<think>" in content:
                        is_active = False
                        content = content.split("<think>")[0]
                    if "</think>" in content:
                        is_active = True
                        content = content.split("</think>")[-1]
                    if is_active:
                        yield content
        finally:
            responses.close()

    def response_with_functions(self, session_id, dialogue, functions=None, **kwargs):
        dialogue = self.normalize_dialogue(dialogue)

        use_stream = not ("ptero.pro" in (self.base_url or "").lower() or "/wp-json/" in (self.base_url or "").lower())
        request_params = {
            "model": self.model_name,
            "messages": dialogue,
            "stream": use_stream,
        }
        if functions and use_stream:
            request_params["tools"] = functions

        optional_params = {
            "max_tokens": kwargs.get("max_tokens", self.max_tokens),
            "temperature": kwargs.get("temperature", self.temperature),
            "top_p": kwargs.get("top_p", self.top_p),
            "frequency_penalty": kwargs.get("frequency_penalty", self.frequency_penalty),
        }

        for key, value in optional_params.items():
            if value is not None:
                request_params[key] = value

        # Nonaktif
        self._apply_thinking_disabled(request_params)
        self._apply_chat_template_kwargs(request_params)

        if not use_stream:
            resp = self.client.chat.completions.create(**request_params)
            if getattr(resp, "choices", None):
                msg = resp.choices[0].message
                content = msg.content or ""
                if "<think>" in content and "</think>" in content:
                    content = content.split("</think>")[-1]
                tool_calls = getattr(msg, "tool_calls", None)
                yield content.strip(), tool_calls
            return

        stream = self.client.chat.completions.create(**request_params)

        try:
            for chunk in stream:
                if getattr(chunk, "choices", None):
                    delta = chunk.choices[0].delta
                    content = getattr(delta, "content", "")
                    tool_calls = getattr(delta, "tool_calls", None)
                    yield content, tool_calls
                elif isinstance(getattr(chunk, "usage", None), CompletionUsage):
                    usage_info = getattr(chunk, "usage", None)
                    logger.bind(tag=TAG).info(
                        f"Token : {getattr(usage_info, 'prompt_tokens', 'Tidak diketahui')}, "
                        f" {getattr(usage_info, 'completion_tokens', 'Tidak diketahui')}, "
                        f" {getattr(usage_info, 'total_tokens', 'Tidak diketahui')}"
                    )
        finally:
            stream.close()
