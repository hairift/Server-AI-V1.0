package mrgreat.modules.sys.service;

import java.util.List;
import java.util.Map;

import mrgreat.common.page.PageData;
import mrgreat.common.service.BaseService;
import mrgreat.modules.sys.dto.SysParamsDTO;
import mrgreat.modules.sys.entity.SysParamsEntity;

/**
 * Parameter
 */
public interface SysParamsService extends BaseService<SysParamsEntity> {

    PageData<SysParamsDTO> page(Map<String, Object> params);

    List<SysParamsDTO> list(Map<String, Object> params);

    SysParamsDTO get(Long id);

    void save(SysParamsDTO dto);

    void update(SysParamsDTO dto);

    void delete(String[] ids);

    /**
 * Parameter, AmbilParametervalue
     *
 * @param paramCode Parameter
 * @param fromCache CacheAmbil
     */
    String getValue(String paramCode, Boolean fromCache);

    /**
 * Parameter, AmbilvalueObject
     *
 * @param paramCode Parameter
 * @param clazz Object
     */
    <T> T getValueObject(String paramCode, Class<T> clazz);

    /**
 * Parameter, Perbaruivalue
     *
 * @param paramCode Parameter
 * @param paramValue Parameter
     */
    int updateValueByCode(String paramCode, String paramValue);

    /**
 * InisialisasiServerKunci API
     */
    void initServerSecret();

    /**
 * AmbilKonfigurasi
     *
 * @param fromCache CacheAmbil
 * @return KonfigurasiJSON
     */
    String getSystemWebMenu(boolean fromCache);

    /**
 * PerbaruiKonfigurasi(Proses)
     *
 * @param configJson KonfigurasiJSON
     */
    void updateSystemWebMenu(String configJson);
}
