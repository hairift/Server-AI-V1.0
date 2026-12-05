import json
import httpx
from config.logger import setup_logging
from plugins_func.register import register_function, ToolType, ActionResponse, Action
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from core.connection import ConnectionHandler

TAG = __name__
logger = setup_logging()

# DeskripsiTemplate
SEARCH_FROM_RAGFLOW_FUNCTION_DESC = {
    "type": "function",
    "function": {
        "name": "search_from_ragflow",
        "description": "Basis PengetahuanCari",
        "parameters": {
            "type": "object",
            "properties": {"question": {"type": "string", "description": "Cari"}},
            "required": ["question"],
        },
    },
}


@register_function(
    "search_from_ragflow", SEARCH_FROM_RAGFLOW_FUNCTION_DESC, ToolType.SYSTEM_CTL
)
async def search_from_ragflow(conn: "ConnectionHandler", question=None):
    # ParameterProses
    if question and isinstance(question, str):
        # ParameterUTF-8
        pass
    else:
        question = str(question) if question is not None else ""

    ragflow_config = conn.config.get("plugins", {}).get("search_from_ragflow", {})
    base_url = ragflow_config.get("base_url", "")
    api_key = ragflow_config.get("api_key", "")
    dataset_ids = ragflow_config.get("dataset_ids", [])

    url = base_url + "/api/v1/retrieval"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

    # payloadUTF-8
    payload = {"question": question, "dataset_ids": dataset_ids}

    try:
        # ensure_ascii=FalseJSONProses
        async with httpx.AsyncClient(timeout=httpx.Timeout(5.0, connect=3.0), verify=False) as client:
            response = await client.post(url, json=payload, headers=headers)

        # Responsutf-8
        response.encoding = "utf-8"

        response.raise_for_status()

        # AmbilTeks, ProsesJSON
        response_text = response.text

        result = json.loads(response_text)

        if result.get("code") != 0:
            error_detail = result.get("error", {}).get("detail", "Tidak diketahuiKesalahan")
            error_message = result.get("error", {}).get("message", "")
            error_code = result.get("code", "")

            # Kesalahan
            logger.bind(tag=TAG).error(
                f"RAGFlow APIGagal, Respons: {error_code}, KesalahanDetail: {error_detail}, Respons: {result}"
            )

            # KesalahanRespons
            error_response = f"RAGPengecualian(Kesalahan: {error_code})"

            if error_message:
                error_response += f"：{error_message}"
            if error_detail:
                error_response += f"\nDetail: {error_detail}"

            return ActionResponse(Action.RESPONSE, None, error_response)

        chunks = result.get("data", {}).get("chunks", [])
        contents = []
        for chunk in chunks:
            content = chunk.get("content", "")
            if content:
                # Proses
                if isinstance(content, str):
                    contents.append(content)
                elif isinstance(content, bytes):
                    contents.append(content.decode("utf-8", errors="replace"))
                else:
                    contents.append(str(content))

        if contents:
            # Basis Pengetahuan
            context_text = f"# [{question}]Basis Pengetahuan\n"
            context_text += "```\n\n\n".join(contents[:5])
            context_text += "\n```"
        else:
            context_text = "Basis PengetahuanCariHasil, . "
        return ActionResponse(Action.REQLLM, context_text, None)

    except httpx.TimeoutException as e:
        error_response = "RAGPermintaan habis waktu"
        error_response += "\n: RAGflowRespons"
        error_response += "\n: Silakan RAGflow"
        return ActionResponse(Action.RESPONSE, None, error_response)

    except httpx.HTTPStatusError as e:
        if hasattr(e.response, "status_code"):
            status_code = e.response.status_code
            error_response = f"RAGHTTPKesalahan(Status: {status_code})"
            try:
                error_detail = e.response.json().get("error", {}).get("message", "")
                if error_detail:
                    error_response += f"\nKesalahanDetail: {error_detail}"
            except:
                pass
        else:
            error_response = f"RAGHTTPPengecualian: {str(e)}"
        return ActionResponse(Action.RESPONSE, None, error_response)

    except httpx.HTTPError as e:
        error_response = "KoneksiRAG"
        error_response += "\n: RAGflowAlamatKesalahan"
        error_response += "\n: Silakan RAGflowAlamatKonfigurasiStatus"
        return ActionResponse(Action.RESPONSE, None, error_response)

    except Exception as e:
        # Pengecualian
        error_type = type(e).__name__
        logger.bind(tag=TAG).error(
            f"RAGflowProsesPengecualian, PengecualianTipe: {error_type}, Detail: {str(e)}"
        )

        # Kesalahan
        error_response = f"RAGProsesPengecualian({error_type}): {str(e)}"
        return ActionResponse(Action.RESPONSE, None, error_response)
