package mrgreat.modules.agent.dao;

import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import org.apache.ibatis.annotations.Select;
import mrgreat.common.dao.BaseDao;
import mrgreat.modules.agent.entity.AgentEntity;
import mrgreat.modules.agent.vo.AgentInfoVO;

@Mapper
public interface AgentDao extends BaseDao<AgentEntity> {
    /**
 * AmbilAgen AIPerangkat
     * 
 * @param agentId Agen AIID
 * @return Perangkat
     */
    Integer getDeviceCountByAgentId(@Param("agentId") String agentId);

    /**
 * PerangkatMACAlamatCariPerangkatDefaultAgen AI
     *
 * @param macAddress PerangkatMACAlamat
 * @return DefaultAgen AI
     */
    @Select(" SELECT a.* FROM ai_device d " +
            " LEFT JOIN ai_agent a ON d.agent_id = a.id " +
            " WHERE d.mac_address = #{macAddress} " +
            " ORDER BY d.id DESC LIMIT 1")
    AgentEntity getDefaultAgentByMacAddress(@Param("macAddress") String macAddress);

    /**
 * idCariagent, 
     *
 * @param agentId Agen AIID
     */
    AgentInfoVO selectAgentInfoById(@Param("agentId") String agentId);

    /**
 * Agen AI, Agen AIKonfigurasi
     *
 * @param agentId Agen AIID
     */
    AgentEntity selectByIdForUpdate(@Param("agentId") String agentId);

    /**
 * Agen AI, null . 
 * PerbaruiPengguna, Buat. 
     *
 * @param agent Agen AI
 * @return 
     */
    int updateSnapshotFields(@Param("agent") AgentEntity agent);
}
