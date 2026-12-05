package mrgreat.modules.security.service;

import mrgreat.common.page.TokenDTO;
import mrgreat.common.service.BaseService;
import mrgreat.common.utils.Result;
import mrgreat.modules.security.entity.SysUserTokenEntity;
import mrgreat.modules.sys.dto.PasswordDTO;
import mrgreat.modules.sys.dto.SysUserDTO;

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