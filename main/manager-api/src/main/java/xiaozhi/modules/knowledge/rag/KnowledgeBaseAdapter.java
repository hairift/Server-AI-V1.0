package xiaozhi.modules.knowledge.rag;

import java.util.List;
import java.util.Map;

import xiaozhi.modules.knowledge.dto.dataset.DatasetDTO;

import xiaozhi.common.page.PageData;
import xiaozhi.modules.knowledge.dto.KnowledgeFilesDTO;
import xiaozhi.modules.knowledge.dto.document.DocumentDTO;
import xiaozhi.modules.knowledge.dto.document.ChunkDTO;
import xiaozhi.modules.knowledge.dto.document.RetrievalDTO;
import java.util.function.Consumer;

/**
 * Basis PengetahuanAPI
 * Basis Pengetahuan, API
 */
public abstract class KnowledgeBaseAdapter {

        /**
 * AmbilTipe
         * 
 * @return Tipe(: ragflow, milvus, pinecone)
         */
        public abstract String getAdapterType();

        /**
 * InisialisasiKonfigurasi
         * 
 * @param config KonfigurasiParameter
         */
        public abstract void initialize(Map<String, Object> config);

        /**
 * VerifikasiKonfigurasi
         * 
 * @param config KonfigurasiParameter
 * @return VerifikasiHasil
         */
        public abstract boolean validateConfig(Map<String, Object> config);

        /**
 * CariDokumenDaftar
         * 
 * @param datasetId Basis PengetahuanID
 * @param queryParams CariParameter
 * @param page 
 * @param limit 
 * @return Data
         */
        public abstract PageData<KnowledgeFilesDTO> getDocumentList(String datasetId,
                        DocumentDTO.ListReq req);

        /**
 * DokumenIDAmbilDokumenDetail
         * 
 * @param datasetId Basis PengetahuanID
 * @param documentId DokumenID
 * @return DokumenDetail (Tipe InfoVO)
         */
        public abstract DocumentDTO.InfoVO getDocumentById(String datasetId, String documentId);

        /**
 * UnggahDokumenBasis Pengetahuan
         * 
 * @param req UnggahPermintaanParameter
 * @return UnggahDokumen
         */
        public abstract KnowledgeFilesDTO uploadDocument(DocumentDTO.UploadReq req);

        /**
 * StatusCariDokumenDaftar
         * 
 * @param datasetId Basis PengetahuanID
 * @param status DokumenUraiStatus
 * @param page 
 * @param limit 
 * @return Data
         */
        public abstract PageData<KnowledgeFilesDTO> getDocumentListByStatus(String datasetId,
                        Integer status,
                        Integer page,
                        Integer limit);

        /**
 * HapusDokumen (Hapus)
         * 
 * @param datasetId Basis PengetahuanID
 * @param req DokumenIDDaftarPermintaan
         */
        public abstract void deleteDocument(String datasetId, DocumentDTO.BatchIdReq req);

        /**
 * UraiDokumen()
         * 
 * @param datasetId Basis PengetahuanID
 * @param documentIds DokumenIDDaftar
 * @return UraiHasil
         */
        public abstract boolean parseDocuments(String datasetId, List<String> documentIds);

        /**
 * Dokumen
         * 
 * @param datasetId Basis PengetahuanID
 * @param documentId DokumenID
 * @param req DaftarPermintaanParameter (, )
 * @return DaftarVO
         */
        public abstract ChunkDTO.ListVO listChunks(String datasetId,
                        String documentId,
                        ChunkDTO.ListReq req);

        /**
 * - Basis Pengetahuan
         * 
 * @param req PermintaanParameter
 * @return Hasil
         */
        public abstract RetrievalDTO.ResultVO retrievalTest(
                        RetrievalDTO.TestReq req);

        /**
 * Koneksi
         * 
 * @return KoneksiHasil
         */
        public abstract boolean testConnection();

        /**
 * AmbilStatus
         * 
 * @return Status
         */
        public abstract Map<String, Object> getStatus();

        /**
 * AmbilKonfigurasiParameter
         * 
 * @return KonfigurasiParameter
         */
        public abstract Map<String, Object> getSupportedConfig();

        /**
 * AmbilDefaultKonfigurasi
         * 
 * @return DefaultKonfigurasi
         */
        public abstract Map<String, Object> getDefaultConfig();

        /**
 * BuatData
         * 
 * @param req BuatParameter
 * @return DataDetail
         */
        public abstract DatasetDTO.InfoVO createDataset(DatasetDTO.CreateReq req);

        /**
 * PerbaruiData
         * 
 * @param datasetId DataID
 * @param req PerbaruiParameter
 * @return DataDetail
         */
        public abstract DatasetDTO.InfoVO updateDataset(String datasetId, DatasetDTO.UpdateReq req);

        /**
 * HapusData
         * 
 * @param req HapusPermintaanParameter(IDDaftar)
 * @return Hasil
         */
        public abstract DatasetDTO.BatchOperationVO deleteDataset(DatasetDTO.BatchIdReq req);

        /**
 * AmbilDataDokumen
         *
 * @param datasetId DataID
 * @return Dokumen
         */
        public abstract Integer getDocumentCount(String datasetId);

        /**
 * AmbilData(Nama, , Dokumen)
 * RAGFlow Hapus, Nama/
         *
 * @param datasetId DataID
 * @return DataDetail, RAGFlow tidak ditemukan null
         */
        public abstract DatasetDTO.InfoVO getDatasetInfo(String datasetId);

        /**
 * KirimPermintaan (SSE)
         * 
 * @param endpoint API
 * @param body Permintaan
 * @param onData Data
         */
        public abstract void postStream(String endpoint, Object body, Consumer<String> onData);

        /**
 * SearchBot 
         *
 * @param config RAGKonfigurasi
 * @param body Permintaan
 * @param onData Data
 * @return Respons
         */
        public abstract Object postSearchBotAsk(Map<String, Object> config, Object body,
                        Consumer<String> onData);

        /**
 * AgentBot 
         *
 * @param config RAGKonfigurasi
         * @param agentId Agent ID
 * @param body Permintaan
 * @param onData Data
         */
        public abstract void postAgentBotCompletion(Map<String, Object> config, String agentId, Object body,
                        Consumer<String> onData);
}