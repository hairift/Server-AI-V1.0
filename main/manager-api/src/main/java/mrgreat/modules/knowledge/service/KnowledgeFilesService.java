package mrgreat.modules.knowledge.service;

import java.util.List;
import java.util.Map;

import org.springframework.web.multipart.MultipartFile;

import mrgreat.common.page.PageData;
import mrgreat.modules.knowledge.dto.KnowledgeFilesDTO;
import mrgreat.modules.knowledge.dto.document.ChunkDTO;
import mrgreat.modules.knowledge.dto.document.RetrievalDTO;
import mrgreat.modules.knowledge.dto.document.DocumentDTO;

/**
 * Basis PengetahuanDokumen
 */
public interface KnowledgeFilesService {

        /**
 * CariDokumenDaftar
         * 
 * @param knowledgeFilesDTO Cari
 * @param page 
 * @param limit 
 * @return Data
         */
        PageData<KnowledgeFilesDTO> getPageList(KnowledgeFilesDTO knowledgeFilesDTO, Integer page, Integer limit);

        /**
 * DokumenIDBasis PengetahuanIDAmbilDokumenDetail
         * 
 * @param documentId DokumenID
 * @param datasetId Basis PengetahuanID
 * @return DokumenDetail (Tipe InfoVO)
         */
        DocumentDTO.InfoVO getByDocumentId(String documentId, String datasetId);

        /**
 * UnggahDokumenBasis Pengetahuan
         * 
 * @param datasetId Basis PengetahuanID
 * @param file UnggahBerkas
 * @param name DokumenNama
 * @param metaFields Data
 * @param chunkMethod 
 * @param parserConfig UraiKonfigurasi
 * @return UnggahDokumen
         */
        KnowledgeFilesDTO uploadDocument(String datasetId, MultipartFile file, String name,
                        Map<String, Object> metaFields, String chunkMethod,
                        Map<String, Object> parserConfig);

        /**
 * HapusDokumen
         * 
 * @param datasetId Basis PengetahuanID
 * @param req HapusPermintaanParameter (DokumenIDDaftar)
         */
        void deleteDocuments(String datasetId, DocumentDTO.BatchIdReq req);

        /**
 * AmbilRAGKonfigurasi
         * 
 * @param ragModelId RAGKonfigurasi ModelID
 * @return RAGKonfigurasi
         */
        Map<String, Object> getRAGConfig(String ragModelId);

        /**
 * UraiDokumen()
         * 
 * @param datasetId Basis PengetahuanID
 * @param documentIds DokumenIDDaftar
 * @return UraiHasil
         */
        boolean parseDocuments(String datasetId, List<String> documentIds);

        /**
 * Dokumen
         * 
 * @param datasetId Basis PengetahuanID
 * @param documentId DokumenID
 * @param req DaftarPermintaanParameter
 * @return Daftar
         */
        ChunkDTO.ListVO listChunks(String datasetId, String documentId, ChunkDTO.ListReq req);

        /**
 * 
         * 
 * @param req PermintaanParameter
 * @return Hasil
         */
        RetrievalDTO.ResultVO retrievalTest(RetrievalDTO.TestReq req);

        /**
 * SimpanDokumen
         */
        boolean saveDocumentShadow(String datasetId, KnowledgeFilesDTO result, String originalName, String chunkMethod,
                        Map<String, Object> parserConfig);

        /**
 * HapusDokumenData
         * 
 * @param documentIds DokumenIDDaftar
 * @param datasetId DataID
 * @param chunkDelta 
 * @param tokenDelta Token
         */
        void deleteDocumentShadows(List<String> documentIds, String datasetId, Long chunkDelta, Long tokenDelta);

        /**
 * DataIDDokumen (Hapus)
         * 
 * @param datasetId DataID
         */
        void deleteDocumentsByDatasetId(String datasetId);

        /**
 * RUNNING StatusDokumen (Tugas)
         */
        void syncRunningDocuments();

        /**
 * RAGFlowDokumen
 * Dokumen, , 
         *
 * @param datasetId DataID
 * @return Dokumen
         */
        int syncDocumentsFromRAG(String datasetId);
}