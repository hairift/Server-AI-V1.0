from config.logger import setup_logging
from core.knowledge import get_campus_rag
from plugins_func.register import register_function, ToolType, ActionResponse, Action

TAG = __name__
logger = setup_logging()

search_campus_knowledge_function_desc = {
    "type": "function",
    "function": {
        "name": "search_campus_knowledge",
        "description": (
            "Cari informasi akurat dari basis pengetahuan resmi Universitas Catur Insan Cendekia (UCIC) "
            "dan dokumen pengetahuan yang diunggah pengguna (PDF, JSON, TXT, MD, DOCX). "
            "Gunakan untuk pertanyaan seputar UCIC, rektor, fakultas, program studi, lokasi, pendaftaran, "
            "atau pencipta MrGreat (Muhammad Arif Triyana)."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Kata kunci atau pertanyaan pencarian basis pengetahuan",
                }
            },
            "required": ["query"],
        },
    },
}


@register_function(
    "search_campus_knowledge",
    search_campus_knowledge_function_desc,
    ToolType.SYSTEM_CTL,
)
def search_campus_knowledge(conn, query: str):
    try:
        rag = get_campus_rag(getattr(conn, "config", None))
        results = rag.retrieve(query, top_k=4, min_score=0.12)
        if not results:
            return ActionResponse(
                Action.REQLLM,
                "Tidak ditemukan data spesifik pada basis pengetahuan kampus untuk kueri tersebut. "
                "Jawab dengan jujur bahwa informasi tersebut belum tercatat dalam basis pengetahuan.",
                None,
            )
        formatted = "\n".join(
            f"[{ch.title}] ({ch.source}): {ch.content}" for _, ch in results
        )
        return ActionResponse(Action.REQLLM, formatted, None)
    except Exception as e:
        logger.bind(tag=TAG).error(f"Kesalahan saat mencari basis pengetahuan UCIC: {e}")
        return ActionResponse(
            Action.REQLLM,
            "Terjadi gangguan saat membaca basis pengetahuan kampus.",
            None,
        )
