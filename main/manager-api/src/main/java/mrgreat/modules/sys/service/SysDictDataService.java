package mrgreat.modules.sys.service;

import java.util.List;
import java.util.Map;

import mrgreat.common.page.PageData;
import mrgreat.common.service.BaseService;
import mrgreat.modules.sys.dto.SysDictDataDTO;
import mrgreat.modules.sys.entity.SysDictDataEntity;
import mrgreat.modules.sys.vo.SysDictDataItem;
import mrgreat.modules.sys.vo.SysDictDataVO;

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