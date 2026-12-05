package mrgreat.modules.sys.service;

import java.util.List;
import java.util.Map;

import mrgreat.common.page.PageData;
import mrgreat.common.service.BaseService;
import mrgreat.modules.sys.dto.SysDictTypeDTO;
import mrgreat.modules.sys.entity.SysDictTypeEntity;
import mrgreat.modules.sys.vo.SysDictTypeVO;

/**
 * DataKamus
 */
public interface SysDictTypeService extends BaseService<SysDictTypeEntity> {

    /**
 * CariKamusTipe
     *
 * @param params CariParameter, Cari
 * @return KamusTipeData
     */
    PageData<SysDictTypeVO> page(Map<String, Object> params);

    /**
 * IDAmbilKamusTipe
     *
 * @param id KamusTipeID
 * @return KamusTipe
     */
    SysDictTypeVO get(Long id);

    /**
 * SimpanKamusTipe
     *
 * @param dto KamusTipeData
     */
    void save(SysDictTypeDTO dto);

    /**
 * PerbaruiKamusTipe
     *
 * @param dto KamusTipeData
     */
    void update(SysDictTypeDTO dto);

    /**
 * HapusKamusTipe
     *
 * @param ids HapusKamusTipeID
     */
    void delete(Long[] ids);

    /**
 * KamusTipe
     *
 * @return KamusTipeDaftar
     */
    List<SysDictTypeVO> list(Map<String, Object> params);
}