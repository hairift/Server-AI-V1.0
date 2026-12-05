import json
import math
import os
import re
import threading
import time
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from typing import Dict, List, Optional, Tuple

try:
    from config.logger import setup_logging
    TAG = __name__
    logger = setup_logging()
except Exception:
    import logging
    TAG = __name__
    _std_logger = logging.getLogger(TAG)
    class _LoggerWrapper:
        def bind(self, **kwargs):
            return _std_logger
    logger = _LoggerWrapper()

_STOPWORDS = {
    "yang", "dan", "di", "ke", "dari", "ini", "itu", "untuk", "dengan", "pada",
    "adalah", "apa", "siapa", "bagaimana", "kapan", "dimana", "mengapa", "berapa",
    "the", "a", "an", "is", "are", "was", "were", "in", "on", "at", "to", "for",
    "of", "and", "or", "what", "who", "how", "when", "where", "why", "tolong",
    "jelaskan", "sebutkan", "tentang", "saya", "aku", "kamu", "bisa", "ada",
}


def _tokenize(text: str) -> List[str]:
    tokens = re.findall(r"[a-z0-9]+", (text or "").lower())
    return [t for t in tokens if len(t) > 1 and t not in _STOPWORDS]


def _chunk_text(text: str, chunk_size: int = 700, overlap: int = 120) -> List[str]:
    clean = re.sub(r"\s+", " ", (text or "")).strip()
    if not clean:
        return []
    if len(clean) <= chunk_size:
        return [clean]
    chunks = []
    start = 0
    while start < len(clean):
        end = min(len(clean), start + chunk_size)
        chunks.append(clean[start:end].strip())
        if end >= len(clean):
            break
        start = max(0, end - overlap)
    return chunks


class KnowledgeChunk:
    __slots__ = ("doc_id", "title", "category", "keywords", "content", "source", "tokens", "tf")

    def __init__(
        self,
        doc_id: str,
        title: str,
        content: str,
        category: str = "umum",
        keywords: Optional[List[str]] = None,
        source: str = "ucic_dataset.json",
    ):
        self.doc_id = doc_id
        self.title = title
        self.category = category
        self.keywords = [k.lower() for k in (keywords or []) if k]
        self.content = content
        self.source = source
        combined = f"{title} {' '.join(self.keywords)} {content}"
        self.tokens = _tokenize(combined)
        self.tf = Counter(self.tokens)


class CampusRAG:
    """
    Mesin RAG Hibrida Lokal (Keyword + BM25/TF-IDF) untuk Pengetahuan Kampus UCIC
    dan Dokumen Kustom (.json, .txt, .md, .pdf, .docx).
    Dirancang untuk latensi sangat rendah (<10ms) tanpa ketergantungan Docker eksternal.
    """

    def __init__(
        self,
        default_dataset: str = "config/assets/ucic_dataset.json",
        custom_dir: str = "data/knowledge",
    ):
        self.default_dataset = default_dataset
        self.custom_dir = custom_dir
        self.chunks: List[KnowledgeChunk] = []
        self.idf: Dict[str, float] = {}
        self.avg_dl: float = 1.0
        self._lock = threading.RLock()
        self.reload()

    def reload(self):
        with self._lock:
            t0 = time.time()
            loaded: List[KnowledgeChunk] = []

            # 1. Muat dataset resmi kampus UCIC bawaan
            if self.default_dataset and os.path.exists(self.default_dataset):
                loaded.extend(self._load_file(self.default_dataset))

            # 2. Muat dokumen kustom yang ditambahkan pengguna
            if self.custom_dir and os.path.isdir(self.custom_dir):
                for root_dir, _, files in os.walk(self.custom_dir):
                    for fname in sorted(files):
                        fpath = os.path.join(root_dir, fname)
                        loaded.extend(self._load_file(fpath))

            self.chunks = loaded
            self._build_index()
            logger.bind(tag=TAG).info(
                f"UCIC Campus RAG siap: {len(self.chunks)} fragmen pengetahuan dimuat dalam {(time.time() - t0)*1000:.1f}ms"
            )

    def _build_index(self):
        n_docs = len(self.chunks)
        if n_docs == 0:
            self.idf = {}
            self.avg_dl = 1.0
            return
        df: Counter = Counter()
        total_len = 0
        for ch in self.chunks:
            total_len += len(ch.tokens)
            for tok in set(ch.tokens):
                df[tok] += 1
        self.avg_dl = max(1.0, total_len / n_docs)
        self.idf = {
            tok: math.log(1.0 + (n_docs - freq + 0.5) / (freq + 0.5))
            for tok, freq in df.items()
        }

    def _load_file(self, path: str) -> List[KnowledgeChunk]:
        ext = os.path.splitext(path)[1].lower()
        fname = os.path.basename(path)
        try:
            if ext == ".json":
                return self._parse_json(path, fname)
            if ext in (".txt", ".md", ".csv"):
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    text = f.read()
                return [
                    KnowledgeChunk(
                        doc_id=f"{fname}#{i}",
                        title=fname,
                        content=chunk,
                        category="dokumen",
                        source=fname,
                    )
                    for i, chunk in enumerate(_chunk_text(text))
                ]
            if ext == ".pdf":
                text = self._extract_pdf(path)
                return [
                    KnowledgeChunk(
                        doc_id=f"{fname}#{i}",
                        title=fname,
                        content=chunk,
                        category="pdf",
                        source=fname,
                    )
                    for i, chunk in enumerate(_chunk_text(text))
                ]
            if ext == ".docx":
                text = self._extract_docx(path)
                return [
                    KnowledgeChunk(
                        doc_id=f"{fname}#{i}",
                        title=fname,
                        content=chunk,
                        category="docx",
                        source=fname,
                    )
                    for i, chunk in enumerate(_chunk_text(text))
                ]
        except Exception as e:
            logger.bind(tag=TAG).warning(f"Gagal memuat dokumen RAG {path}: {e}")
        return []

    def _parse_json(self, path: str, fname: str) -> List[KnowledgeChunk]:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        out: List[KnowledgeChunk] = []
        if isinstance(data, list):
            for idx, item in enumerate(data):
                if isinstance(item, dict):
                    doc_id = str(item.get("id", f"{fname}#{idx}"))
                    title = str(item.get("title", fname))
                    category = str(item.get("category", "kampus"))
                    keywords = item.get("keywords", [])
                    content = str(item.get("content", ""))
                    if content:
                        out.append(
                            KnowledgeChunk(
                                doc_id=doc_id,
                                title=title,
                                content=content,
                                category=category,
                                keywords=keywords if isinstance(keywords, list) else [],
                                source=fname,
                            )
                        )
                elif isinstance(item, str) and item.strip():
                    out.append(
                        KnowledgeChunk(
                            doc_id=f"{fname}#{idx}",
                            title=fname,
                            content=item.strip(),
                            source=fname,
                        )
                    )
        elif isinstance(data, dict):
            text = json.dumps(data, ensure_ascii=False, indent=2)
            for idx, chunk in enumerate(_chunk_text(text)):
                out.append(
                    KnowledgeChunk(
                        doc_id=f"{fname}#{idx}",
                        title=fname,
                        content=chunk,
                        source=fname,
                    )
                )
        return out

    @staticmethod
    def _extract_pdf(path: str) -> str:
        try:
            import pypdf
            reader = pypdf.PdfReader(path)
            return "\n".join(page.extract_text() or "" for page in reader.pages)
        except ImportError:
            pass
        try:
            import fitz  # PyMuPDF
            doc = fitz.open(path)
            return "\n".join(page.get_text() for page in doc)
        except ImportError:
            logger.bind(tag=TAG).warning(
                f"Paket pypdf/pymupdf belum terpasang untuk membaca {path}. Jalankan: pip install pypdf"
            )
            return ""

    @staticmethod
    def _extract_docx(path: str) -> str:
        with zipfile.ZipFile(path) as zf:
            if "word/document.xml" not in zf.namelist():
                return ""
            xml_bytes = zf.read("word/document.xml")
        root = ET.fromstring(xml_bytes)
        texts = [elem.text for elem in root.iter() if elem.text and elem.text.strip()]
        return " ".join(texts)

    def retrieve(
        self, query: str, top_k: int = 4, min_score: float = 0.15
    ) -> List[Tuple[float, KnowledgeChunk]]:
        if not query or not self.chunks:
            return []
        q_lower = query.lower().strip()
        q_tokens = _tokenize(query)
        if not q_tokens and not q_lower:
            return []

        k1 = 1.5
        b = 0.75
        scored: List[Tuple[float, KnowledgeChunk]] = []

        with self._lock:
            for ch in self.chunks:
                # 1. Skor BM25
                bm25 = 0.0
                dl = max(1, len(ch.tokens))
                for tok in q_tokens:
                    tf = ch.tf.get(tok, 0)
                    if tf == 0:
                        continue
                    idf = self.idf.get(tok, 0.5)
                    denom = tf + k1 * (1.0 - b + b * (dl / self.avg_dl))
                    bm25 += idf * ((tf * (k1 + 1.0)) / denom)

                # 2. Exact keyword & title phrase boost (krusial untuk nama rektor, prodi, UCIC, dll.)
                kw_boost = 0.0
                for kw in ch.keywords:
                    if kw and kw in q_lower:
                        kw_boost += 3.5 + (len(kw.split()) * 1.0)
                if ch.title.lower() in q_lower:
                    kw_boost += 3.0

                # Normalisasi skor agar mudah dibandingkan dengan min_score
                raw_score = bm25 + kw_boost
                norm_score = 1.0 - math.exp(-raw_score / 4.0) if raw_score > 0 else 0.0

                if norm_score >= min_score:
                    scored.append((norm_score, ch))

        scored.sort(key=lambda x: x[0], reverse=True)
        return scored[:top_k]

    def format_context(self, query: str, top_k: int = 4, min_score: float = 0.25) -> str:
        results = self.retrieve(query, top_k=top_k, min_score=min_score)
        if not results:
            return ""
        lines = [
            "<campus_knowledge>",
            "Gunakan fakta terverifikasi berikut sebagai acuan utama untuk menjawab pertanyaan pengguna tanpa mengarang:",
        ]
        for score, ch in results:
            lines.append(f"- [{ch.title}] ({ch.source}, relevansi {score:.2f}): {ch.content}")
        lines.append("</campus_knowledge>")
        return "\n".join(lines)


_rag_instance: Optional[CampusRAG] = None
_rag_lock = threading.Lock()


def get_campus_rag(config: Optional[dict] = None) -> CampusRAG:
    global _rag_instance
    with _rag_lock:
        if _rag_instance is None:
            kb_cfg = (config or {}).get("knowledge_base", {}) if isinstance(config, dict) else {}
            default_ds = kb_cfg.get("default_dataset", "config/assets/ucic_dataset.json")
            custom_dir = kb_cfg.get("custom_dir", "data/knowledge")
            _rag_instance = CampusRAG(default_dataset=default_ds, custom_dir=custom_dir)
        return _rag_instance
