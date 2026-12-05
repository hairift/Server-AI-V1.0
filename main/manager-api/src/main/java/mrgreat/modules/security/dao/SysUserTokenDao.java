package mrgreat.modules.security.dao;

import java.util.Date;

import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import mrgreat.common.dao.BaseDao;
import mrgreat.modules.security.entity.SysUserTokenEntity;

/**
 * PenggunaToken
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
@Mapper
public interface SysUserTokenDao extends BaseDao<SysUserTokenEntity> {

    SysUserTokenEntity getByToken(String token);

    SysUserTokenEntity getByUserId(Long userId);

    void logout(@Param("userId") Long userId, @Param("expireDate") Date expireDate);

    /**
 * token token CAS Perbarui: token user . 
 * (0 = token ). 
     */
    int refreshTokenCAS(@Param("userId") Long userId,
            @Param("oldToken") String oldToken,
            @Param("newToken") String newToken,
            @Param("newExpire") Date newExpire,
            @Param("updateDate") Date updateDate);
}
