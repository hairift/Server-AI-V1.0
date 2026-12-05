package mrgreat.modules.correctword.dao;

import org.apache.ibatis.annotations.Mapper;

import mrgreat.common.dao.BaseDao;
import mrgreat.modules.correctword.entity.CorrectWordFileEntity;

@Mapper
public interface CorrectWordFileDao extends BaseDao<CorrectWordFileEntity> {
}
