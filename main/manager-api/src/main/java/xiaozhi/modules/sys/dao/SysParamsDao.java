package xiaozhi.modules.sys.dao;

import java.util.List;

import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import xiaozhi.common.dao.BaseDao;
import xiaozhi.modules.sys.entity.SysParamsEntity;

/**
 * Parameter
 */
@Mapper
public interface SysParamsDao extends BaseDao<SysParamsEntity> {
    /**
 * Parameter, Carivalue
     *
 * @param paramCode Parameter
 * @return Parameter
     */
    String getValueByCode(String paramCode);

    /**
 * AmbilParameterDaftar
     *
     * @param ids ids
 * @return ParameterDaftar
     */
    List<String> getParamCodeList(String[] ids);

    /**
 * Parameter, Perbaruivalue
     *
 * @param paramCode Parameter
 * @param paramValue Parameter
     */
    int updateValueByCode(@Param("paramCode") String paramCode, @Param("paramValue") String paramValue);
}
