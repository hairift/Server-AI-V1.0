package mrgreat.modules.sys.dao;

import java.util.List;

import org.apache.ibatis.annotations.Mapper;

import org.apache.ibatis.annotations.Param;
import mrgreat.common.dao.BaseDao;
import mrgreat.modules.sys.entity.SysDictDataEntity;
import mrgreat.modules.sys.vo.SysDictDataItem;

/**
 * KamusData
 */
@Mapper
public interface SysDictDataDao extends BaseDao<SysDictDataEntity> {

    List<SysDictDataItem> getDictDataByType(String dictType);

    /**
 * KamusTipeIDAmbilKamusTipe
     * 
 * @param dictTypeId KamusTipeID
 * @return KamusTipe
     */
    String getTypeByTypeId(Long dictTypeId);

    /**
 * KamusDataIDAmbilKamusTipe
     */
    List<String> getDictTypesByIdList(@Param("dictDataIdList") List<Long> dictDataIdList);
}
