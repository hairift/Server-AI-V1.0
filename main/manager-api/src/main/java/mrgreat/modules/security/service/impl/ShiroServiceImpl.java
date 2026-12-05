package mrgreat.modules.security.service.impl;

import org.springframework.stereotype.Service;

import lombok.AllArgsConstructor;
import mrgreat.modules.security.dao.SysUserTokenDao;
import mrgreat.modules.security.entity.SysUserTokenEntity;
import mrgreat.modules.security.service.ShiroService;
import mrgreat.modules.sys.dao.SysUserDao;
import mrgreat.modules.sys.entity.SysUserEntity;

@AllArgsConstructor
@Service
public class ShiroServiceImpl implements ShiroService {
    private final SysUserDao sysUserDao;
    private final SysUserTokenDao sysUserTokenDao;

    @Override
    public SysUserTokenEntity getByToken(String token) {
        return sysUserTokenDao.getByToken(token);
    }

    @Override
    public SysUserEntity getUser(Long userId) {
        return sysUserDao.selectById(userId);
    }
}