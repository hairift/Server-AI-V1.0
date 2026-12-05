package xiaozhi.modules.security.service;

import xiaozhi.common.page.TokenDTO;
import xiaozhi.common.service.BaseService;
import xiaozhi.common.utils.Result;
import xiaozhi.modules.security.entity.SysUserTokenEntity;
import xiaozhi.modules.sys.dto.PasswordDTO;
import xiaozhi.modules.sys.dto.SysUserDTO;

/**
 * PenggunaToken
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
public interface SysUserTokenService extends BaseService<SysUserTokenEntity> {

    /**
 * token
     *
 * @param userId PenggunaID
     */
    Result<TokenDTO> createToken(Long userId);

    /**
 * tokentoken, token
     *
 * @param oldToken token
     */
    Result<TokenDTO> refreshToken(String oldToken);

    SysUserDTO getUserByToken(String token);

    /**
 * Keluar
     *
 * @param userId PenggunaID
     */
    void logout(Long userId);

    /**
 * UbahKata Sandi
     *
     * @param userId
     * @param passwordDTO
     */
    void changePassword(Long userId, PasswordDTO passwordDTO);

}