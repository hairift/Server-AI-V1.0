package mrgreat.common.service;

import java.io.Serializable;
import java.util.Collection;

import com.baomidou.mybatisplus.core.conditions.Wrapper;

/**
 * , Service
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
public interface BaseService<T> {
    Class<T> currentModelClass();

    /**
     * <p>
 * (, )
     * </p>
     *
 * @param entity 
     */
    boolean insert(T entity);

    /**
     * <p>
 * (), tidak didukung Oracle, SQL Server
     * </p>
     *
 * @param entityList 
     */
    boolean insertBatch(Collection<T> entityList);

    /**
     * <p>
 * (), tidak didukung Oracle, SQL Server
     * </p>
     *
 * @param entityList 
 * @param batchSize 
     */
    boolean insertBatch(Collection<T> entityList, int batchSize);

    /**
     * <p>
 * ID Ubah
     * </p>
     *
 * @param entity 
     */
    boolean updateById(T entity);

    /**
     * <p>
 * whereEntity , Perbarui
     * </p>
     *
 * @param entity 
 * @param updateWrapper 
     *                      {@link com.baomidou.mybatisplus.core.conditions.update.UpdateWrapper}
     */
    boolean update(T entity, Wrapper<T> updateWrapper);

    /**
     * <p>
 * ID Perbarui
     * </p>
     *
 * @param entityList 
     */
    boolean updateBatchById(Collection<T> entityList);

    /**
     * <p>
 * ID Perbarui
     * </p>
     *
 * @param entityList 
 * @param batchSize Perbarui
     */
    boolean updateBatchById(Collection<T> entityList, int batchSize);

    /**
     * <p>
 * ID Cari
     * </p>
     *
 * @param id ID
     */
    T selectById(Serializable id);

    /**
     * <p>
 * ID Hapus
     * </p>
     *
 * @param id ID
     */
    boolean deleteById(Serializable id);

    /**
     * <p>
 * Hapus(ID Hapus)
     * </p>
     *
 * @param idList IDDaftar
     */
    boolean deleteBatchIds(Collection<? extends Serializable> idList);
}