package xiaozhi.modules.sys.service;

import java.util.List;
import java.util.Map;

import xiaozhi.common.page.PageData;
import xiaozhi.common.service.BaseService;
import xiaozhi.modules.sys.dto.SysDictDataDTO;
import xiaozhi.modules.sys.entity.SysDictDataEntity;
import xiaozhi.modules.sys.vo.SysDictDataItem;
import xiaozhi.modules.sys.vo.SysDictDataVO;

/**
 * DataKamus
 */
public interface SysDictDataService extends BaseService<SysDictDataEntity> {

    /**
 * CariDataKamus
     *
 * @param params CariParameter, Cari
 * @return DataKamusCariHasil
     */
    PageData<SysDictDataVO> page(Map<String, Object> params);

    /**
 * IDAmbilDataKamus
     *
 * @param id DataKamus
 * @return DataKamus
     */
    SysDictDataVO get(Long id);

    /**
 * SimpanDataKamus
     *
 * @param dto DataKamusSimpanData
     */
    void save(SysDictDataDTO dto);

    /**
 * PerbaruiDataKamus
     *
 * @param dto DataKamusPerbaruiData
     */
    void update(SysDictDataDTO dto);

    /**
 * HapusDataKamus
     *
 * @param ids HapusDataKamusID
     */
    void delete(Long[] ids);

    /**
 * KamusTipeIDHapusKamusData
     *
 * @param dictTypeId KamusTipeID
     */
    void deleteByTypeId(Long dictTypeId);

    /**
 * KamusTipeAmbilKamusDataDaftar
     *
 * @param dictType KamusTipe
 * @return KamusDataDaftar
     */
    List<SysDictDataItem> getDictDataByType(String dictType);

}