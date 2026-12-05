import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from core.knowledge.ucic_rag import CampusRAG


class TestUCICCampusRAG(unittest.TestCase):
    def setUp(self):
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
        self.dataset_path = os.path.join(base_dir, "config", "assets", "ucic_dataset.json")
        self.tmp_dir = tempfile.mkdtemp()
        self.rag = CampusRAG(default_dataset=self.dataset_path, custom_dir=self.tmp_dir)

    def test_ucic_rector_retrieval(self):
        results = self.rag.retrieve("Siapa rektor Universitas Catur Insan Cendekia?")
        self.assertTrue(len(results) > 0)
        top_content = results[0][1].content
        self.assertIn("Chandra Lukita", top_content)

    def test_creator_retrieval(self):
        results = self.rag.retrieve("Siapa pencipta atau pembuat kamu?")
        self.assertTrue(len(results) > 0)
        combined = " ".join(ch.content for _, ch in results)
        self.assertIn("Muhammad Arif Triyana", combined)

    def test_custom_txt_document_ingestion(self):
        custom_file = os.path.join(self.tmp_dir, "jadwal_wisuda.txt")
        with open(custom_file, "w", encoding="utf-8") as f:
            f.write("Wisuda UCIC Angkatan 2026 dilaksanakan pada bulan Oktober di Cirebon.")
        self.rag.reload()
        results = self.rag.retrieve("Kapan wisuda UCIC Angkatan 2026?")
        self.assertTrue(len(results) > 0)
        self.assertIn("Oktober", results[0][1].content)


if __name__ == "__main__":
    unittest.main()
