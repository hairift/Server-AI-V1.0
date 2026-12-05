from config.logger import setup_logging
from openai import OpenAI
from urllib.parse import urlsplit
import json
from core.providers.llm.base import LLMProviderBase

TAG = __name__
logger = setup_logging()


class LLMProvider(LLMProviderBase):
    def __init__(self, config):
        self.model_name = config.get("model_name")
        self.base_url = (
            str(config.get("base_url") or "").strip() or "http://localhost:11434"
        ).rstrip("/")
        # ProsesPengguna
        if self.base_url.endswith("/chat/completions"):
            self.base_url = self.base_url[:-len("/chat/completions")].rstrip("/")
        # Initialize OpenAI client with Ollama base URL
        # Alamat/v1(OllamaDefault); PathAlamatPengguna, 
        if not urlsplit(self.base_url).path.strip("/"):
            self.base_url = f"{self.base_url}/v1"

        self.client = OpenAI(
            base_url=self.base_url,
            api_key=config.get("api_key") or "ollama",
        )

        # qwen3
        self.is_qwen3 = self.model_name and self.model_name.lower().startswith("qwen3")

    def response(self, session_id, dialogue, **kwargs):
        # qwen3, PenggunaPesan/no_think
        if self.is_qwen3:
            # Daftar, Ubah
            dialogue_copy = dialogue.copy()

            # PenggunaPesan
            for i in range(len(dialogue_copy) - 1, -1, -1):
                if dialogue_copy[i]["role"] == "user":
                    # PenggunaPesan/no_think
                    dialogue_copy[i]["content"] = (
                        "/no_think " + dialogue_copy[i]["content"]
                    )
                    logger.bind(tag=TAG).debug(f"qwen3/no_think")
                    break

            # Ubah
            dialogue = dialogue_copy

        responses = self.client.chat.completions.create(
            model=self.model_name, messages=dialogue, stream=True
        )
        is_active = True
        # Proseschunk
        buffer = ""

        try:
            for chunk in responses:
                try:
                    delta = (
                        chunk.choices[0].delta
                        if getattr(chunk, "choices", None)
                        else None
                    )
                    content = delta.content if hasattr(delta, "content") else ""

                    if content:
                        # 
                        buffer += content

                        # Proses
                        while "<think>" in buffer and "</think>" in buffer:
                            # <think></think>
                            pre = buffer.split("<think>", 1)[0]
                            post = buffer.split("</think>", 1)[1]
                            buffer = pre + post

                        # Proses
                        if "<think>" in buffer:
                            is_active = False
                            buffer = buffer.split("<think>", 1)[0]

                        # Proses
                        if "</think>" in buffer:
                            is_active = True
                            buffer = buffer.split("</think>", 1)[1]

                        # Status, 
                        if is_active and buffer:
                            yield buffer
                            buffer = ""  # 

                except Exception as e:
                    logger.bind(tag=TAG).error(f"Error processing chunk: {e}")
        finally:
            responses.close()

    def response_with_functions(self, session_id, dialogue, functions=None):
        # qwen3, PenggunaPesan/no_think
        if self.is_qwen3:
            # Daftar, Ubah
            dialogue_copy = dialogue.copy()

            # PenggunaPesan
            for i in range(len(dialogue_copy) - 1, -1, -1):
                if dialogue_copy[i]["role"] == "user":
                    # PenggunaPesan/no_think
                    dialogue_copy[i]["content"] = (
                        "/no_think " + dialogue_copy[i]["content"]
                    )
                    logger.bind(tag=TAG).debug(f"qwen3/no_think")
                    break

            # Ubah
            dialogue = dialogue_copy

        stream = self.client.chat.completions.create(
            model=self.model_name,
            messages=dialogue,
            stream=True,
            tools=functions,
        )

        is_active = True
        buffer = ""

        try:
            for chunk in stream:
                try:
                    delta = (
                        chunk.choices[0].delta
                        if getattr(chunk, "choices", None)
                        else None
                    )
                    content = delta.content if hasattr(delta, "content") else None
                    tool_calls = (
                        delta.tool_calls if hasattr(delta, "tool_calls") else None
                    )

                    # , 
                    if tool_calls:
                        yield None, tool_calls
                        continue

                    # ProsesTeks
                    if content:
                        # 
                        buffer += content

                        # Proses
                        while "<think>" in buffer and "</think>" in buffer:
                            # <think></think>
                            pre = buffer.split("<think>", 1)[0]
                            post = buffer.split("</think>", 1)[1]
                            buffer = pre + post

                        # Proses
                        if "<think>" in buffer:
                            is_active = False
                            buffer = buffer.split("<think>", 1)[0]

                        # Proses
                        if "</think>" in buffer:
                            is_active = True
                            buffer = buffer.split("</think>", 1)[1]

                        # Status, 
                        if is_active and buffer:
                            yield buffer, None
                            buffer = ""  # 
                except Exception as e:
                    logger.bind(tag=TAG).error(f"Error processing function chunk: {e}")
                    continue
        finally:
            stream.close()
