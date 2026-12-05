package xiaozhi.modules.security.service;

import xiaozhi.modules.security.entity.SysUserTokenEntity;
import xiaozhi.modules.sys.entity.SysUserEntity;

/**
 * shiro
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
public interface ShiroService {

    SysUserTokenEntity getByToken(String token);

    /**
 * PenggunaID, CariPengguna
     *
     * @param userId
     */
    SysUserEntity getUser(Long userId);

}
