package xiaozhi.modules.knowledge.service;

import java.util.List;

/**
 * Basis Pengetahuan
 * Proses KnowledgeBase KnowledgeFiles , Service . 
 */
public interface KnowledgeManagerService {

    /**
 * HapusBasis PengetahuanDokumen ( DB RAGFlow Data)
     * 
 * @param datasetId Basis Pengetahuan ID
     */
    void deleteDatasetWithFiles(String datasetId);

    /**
 * HapusBasis Pengetahuan
     * 
 * @param datasetIds Basis Pengetahuan ID Daftar
     */
    void batchDeleteDatasetsWithFiles(List<String> datasetIds);
}
