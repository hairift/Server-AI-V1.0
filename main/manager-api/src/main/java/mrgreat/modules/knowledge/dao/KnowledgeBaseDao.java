package mrgreat.modules.knowledge.dao;

import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import mrgreat.common.dao.BaseDao;
import mrgreat.modules.knowledge.entity.KnowledgeBaseEntity;

/**
 * Basis PengetahuanBasis Pengetahuan
 */
@Mapper
public interface KnowledgeBaseDao extends BaseDao<KnowledgeBaseEntity> {

    /**
 * Basis PengetahuanIDHapus
     * 
 * @param knowledgeBaseId Basis PengetahuanID
     */
    void deletePluginMappingByKnowledgeBaseId(@Param("knowledgeBaseId") String knowledgeBaseId);

    /**
 * PerbaruiBasis Pengetahuan
     * 
 * @param datasetId DataID
 * @param docDelta Dokumen
 * @param chunkDelta 
 * @param tokenDelta Token
     */
    void updateStatsAfterChange(@Param("datasetId") String datasetId,
            @Param("docDelta") Integer docDelta,
            @Param("chunkDelta") Long chunkDelta,
            @Param("tokenDelta") Long tokenDelta);

}