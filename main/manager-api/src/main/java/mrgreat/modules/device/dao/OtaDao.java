package mrgreat.modules.device.dao;

import org.apache.ibatis.annotations.Mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;

import mrgreat.modules.device.entity.OtaEntity;

/**
 * OTA
 */
@Mapper
public interface OtaDao extends BaseMapper<OtaEntity> {
    
}