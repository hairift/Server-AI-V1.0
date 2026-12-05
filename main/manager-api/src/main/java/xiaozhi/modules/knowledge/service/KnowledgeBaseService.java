package xiaozhi.modules.knowledge.service;

import java.util.List;
import java.util.Map;

import xiaozhi.common.page.PageData;
import xiaozhi.common.service.BaseService;
import xiaozhi.modules.knowledge.dto.KnowledgeBaseDTO;
import xiaozhi.modules.knowledge.entity.KnowledgeBaseEntity;
import xiaozhi.modules.model.dto.ModelBasicInfoDTO;

/**
 * Basis PengetahuanBasis Pengetahuan
 */
public interface KnowledgeBaseService extends BaseService<KnowledgeBaseEntity> {

    /**
 * CariBasis PengetahuanDaftar
     * 
 * @param knowledgeBaseDTO Cari
 * @param page 
 * @param limit 
 * @return Data
     */
    PageData<KnowledgeBaseDTO> getPageList(KnowledgeBaseDTO knowledgeBaseDTO, Integer page, Integer limit);

    /**
 * IDAmbilBasis PengetahuanDetail
     * 
 * @param id Basis PengetahuanID
 * @return Basis PengetahuanDetail
     */
    KnowledgeBaseDTO getById(String id);

    /**
 * TambahBasis Pengetahuan
     * 
 * @param knowledgeBaseDTO Basis Pengetahuan
 * @return TambahBasis Pengetahuan
     */
    KnowledgeBaseDTO save(KnowledgeBaseDTO knowledgeBaseDTO);

    /**
 * PerbaruiBasis Pengetahuan
     * 
 * @param knowledgeBaseDTO Basis Pengetahuan
 * @return PerbaruiBasis Pengetahuan
     */
    KnowledgeBaseDTO update(KnowledgeBaseDTO knowledgeBaseDTO);

    /**
 * Basis PengetahuanIDCariBasis Pengetahuan
     * 
 * @param datasetId Basis PengetahuanID
 * @return Basis PengetahuanDetail
     */
    KnowledgeBaseDTO getByDatasetId(String datasetId);

    /**
 * Basis PengetahuanIDCariBasis Pengetahuan
     *
 * @param datasetIdList Basis PengetahuanID
 * @return Basis PengetahuanDetail
     */
    List<KnowledgeBaseDTO> getByDatasetIdList(List<String> datasetIdList);

    /**
 * Basis PengetahuanIDHapusBasis Pengetahuan
     * 
 * @param datasetId Basis PengetahuanID
     */
    void deleteByDatasetId(String datasetId);

    /**
 * AmbilRAGKonfigurasi
     * 
 * @param ragModelId RAGKonfigurasi ModelID
 * @return RAGKonfigurasi
     */
    Map<String, Object> getRAGConfig(String ragModelId);

    /**
 * Basis PengetahuanIDAmbilRAGKonfigurasi
     * 
 * @param datasetId Basis PengetahuanID
 * @return RAGKonfigurasi
     */
    Map<String, Object> getRAGConfigByDatasetId(String datasetId);

    /**
 * AmbilRAGDaftar
     * 
 * @return RAGDaftar
     */
    List<ModelBasicInfoDTO> getRAGModels();

    /**
 * PerbaruiBasis Pengetahuan (Berkas)
     * 
 * @param datasetId Basis PengetahuanID
 * @param docDelta Dokumen
 * @param chunkDelta 
 * @param tokenDelta Token
     */
    void updateStatistics(String datasetId, Integer docDelta, Long chunkDelta, Long tokenDelta);
}
