package mrgreat.modules.security.service.impl;

import java.util.Date;

import org.apache.commons.lang3.StringUtils;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import cn.hutool.core.date.DateUtil;
import lombok.AllArgsConstructor;
import mrgreat.common.exception.ErrorCode;
import mrgreat.common.exception.RenException;
import mrgreat.common.page.TokenDTO;
import mrgreat.common.service.impl.BaseServiceImpl;
import mrgreat.common.utils.HttpContextUtils;
import mrgreat.common.utils.Result;
import mrgreat.modules.security.dao.SysUserTokenDao;
import mrgreat.modules.security.entity.SysUserTokenEntity;
import mrgreat.modules.security.oauth2.TokenGenerator;
import mrgreat.modules.security.service.SysUserTokenService;
import mrgreat.modules.sys.dto.PasswordDTO;
import mrgreat.modules.sys.dto.SysUserDTO;
import mrgreat.modules.sys.service.SysUserService;

@AllArgsConstructor
@Service
public class SysUserTokenServiceImpl extends BaseServiceImpl<SysUserTokenDao, SysUserTokenEntity>
        implements SysUserTokenService {

    private final SysUserService sysUserService;
    /**
 * 12
     */
    private final static int EXPIRE = 3600 * 12;

    @Override
    public Result<TokenDTO> createToken(Long userId) {
 // Penggunatoken
        String token;

 // Waktu
        Date now = new Date();
 // Waktu
        Date expireTime = new Date(now.getTime() + EXPIRE * 1000);

 // token
        SysUserTokenEntity tokenEntity = baseDao.getByUserId(userId);
        if (tokenEntity == null) {
 // token
            token = TokenGenerator.generateValue();

            tokenEntity = new SysUserTokenEntity();
            tokenEntity.setUserId(userId);
            tokenEntity.setToken(token);
            tokenEntity.setUpdateDate(now);
            tokenEntity.setExpireDate(expireTime);

 // Simpantoken
            this.insert(tokenEntity);
        } else {
 // token
            if (tokenEntity.getExpireDate().getTime() < System.currentTimeMillis()) {
 // token, token
                token = TokenGenerator.generateValue();
            } else {
                token = tokenEntity.getToken();
            }

            tokenEntity.setToken(token);
            tokenEntity.setUpdateDate(now);
            tokenEntity.setExpireDate(expireTime);

 // Perbaruitoken
            this.updateById(tokenEntity);
        }

        String clientHash = HttpContextUtils.getClientCode();

        TokenDTO tokenDTO = new TokenDTO();
        tokenDTO.setToken(token);
        tokenDTO.setExpire(EXPIRE);
        tokenDTO.setClientHash(clientHash);
        return new Result<TokenDTO>().ok(tokenDTO);
    }

    @Override
    @Transactional
    public Result<TokenDTO> refreshToken(String oldToken) {
        if (StringUtils.isBlank(oldToken)) {
            throw new RenException(ErrorCode.UNAUTHORIZED);
        }
        SysUserTokenEntity tokenEntity = baseDao.getByToken(oldToken);
        if (tokenEntity == null) {
            throw new RenException(ErrorCode.TOKEN_INVALID);
        }
        if (tokenEntity.getExpireDate().before(new Date())) {
            throw new RenException(ErrorCode.UNAUTHORIZED);
        }

 // CAS Perbarui: Permintaan oldToken, 0 
        String newToken = TokenGenerator.generateValue();
        Date now = new Date();
        Date expireTime = new Date(now.getTime() + EXPIRE * 1000L);
        int affected = baseDao.refreshTokenCAS(tokenEntity.getUserId(), oldToken, newToken, expireTime, now);
        if (affected == 0) {
            throw new RenException(ErrorCode.TOKEN_INVALID);
        }

        TokenDTO dto = new TokenDTO();
        dto.setToken(newToken);
        dto.setExpire(EXPIRE);
        dto.setClientHash(HttpContextUtils.getClientCode());
        return new Result<TokenDTO>().ok(dto);
    }

    @Override
    public SysUserDTO getUserByToken(String token) {
        SysUserTokenEntity userToken = baseDao.getByToken(token);
        if (null == userToken) {
            throw new RenException(ErrorCode.TOKEN_INVALID);
        }

        Date now = new Date();
        if (userToken.getExpireDate().before(now)) {
            throw new RenException(ErrorCode.UNAUTHORIZED);
        }

        SysUserDTO userDTO = sysUserService.getByUserId(userToken.getUserId());
        userDTO.setPassword("");
        return userDTO;
    }

    @Override
    public void logout(Long userId) {
        Date expireDate = DateUtil.offsetMinute(new Date(), -1);
        baseDao.logout(userId, expireDate);
    }

    @Override
    public void changePassword(Long userId, PasswordDTO passwordDTO) {
 // UbahKata Sandi
        sysUserService.changePassword(userId, passwordDTO);

 // token , Masuk
        Date expireDate = DateUtil.offsetMinute(new Date(), -1);
        baseDao.logout(userId, expireDate);
    }
}