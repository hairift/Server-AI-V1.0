package mrgreat.modules.knowledge.dao;

import org.apache.ibatis.annotations.Mapper;
import mrgreat.common.dao.BaseDao;
import mrgreat.modules.knowledge.entity.DocumentEntity;

/**
 * Dokumen DAO
 */
@Mapper
public interface DocumentDao extends BaseDao<DocumentEntity> {
}
