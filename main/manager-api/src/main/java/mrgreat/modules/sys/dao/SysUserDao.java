package mrgreat.modules.sys.dao;

import org.apache.ibatis.annotations.Mapper;

import mrgreat.common.dao.BaseDao;
import mrgreat.modules.sys.entity.SysUserEntity;

/**
 * Pengguna
 */
@Mapper
public interface SysUserDao extends BaseDao<SysUserEntity> {

}