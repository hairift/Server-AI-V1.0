package mrgreat.modules.device.dao;

import java.util.Date;

import org.apache.ibatis.annotations.Mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;

import mrgreat.modules.device.entity.DeviceEntity;

@Mapper
public interface DeviceDao extends BaseMapper<DeviceEntity> {
    /**
 * AmbilAgen AIPerangkatKoneksiWaktu
     * 
 * @param agentId Agen AIid
     * @return
     */
    Date getAllLastConnectedAtByAgentId(String agentId);

}