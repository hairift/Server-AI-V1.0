package mrgreat.modules.agent.service;

import java.util.List;
import java.util.Map;

import mrgreat.common.page.PageData;
import mrgreat.common.service.BaseService;
import mrgreat.modules.agent.dto.AgentCreateDTO;
import mrgreat.modules.agent.dto.AgentDTO;
import mrgreat.modules.agent.dto.AgentMemoryDTO;
import mrgreat.modules.agent.dto.AgentUpdateDTO;
import mrgreat.modules.agent.entity.AgentEntity;
import mrgreat.modules.agent.vo.AgentInfoVO;

/**
 * Agen AIProsesservice
 *
 * @author Goody
 * @version 1.0, 2025/4/30
 * @since 1.0.0
 */
public interface AgentService extends BaseService<AgentEntity> {
    /**
 * AmbilAgen AIDaftar
     *
 * @param params CariParameter
 * @return Data
     */
    PageData<AgentEntity> adminAgentList(Map<String, Object> params);

    /**
 * IDAmbilAgen AI
     *
 * @param id Agen AIID
 * @return Agen AI
     */
    AgentInfoVO getAgentById(String id);

    /**
 * IDAmbilPenggunaAgen AI
     *
 * @param id Agen AIID
 * @param userId PenggunaID
 * @return Agen AI
     */
    AgentInfoVO getAgentById(String id, Long userId);

    /**
 * Agen AI
     *
 * @param entity Agen AI
 * @return Berhasil
     */
    boolean insert(AgentEntity entity);

    /**
 * PenggunaIDHapusAgen AI
     *
 * @param userId PenggunaID
     */
    void deleteAgentByUserId(Long userId);

    /**
 * HapusAgen AIData
     *
 * @param agentId Agen AIID
     */
    void deleteAgent(String agentId);

    /**
 * AmbilPenggunaAgen AIDaftar
     *
 * @param userId PenggunaID
 * @param keyword 
 * @param searchType Tipe(name - Nama, mac - MACAlamat)
 * @return Agen AIDaftar
     */
    List<AgentDTO> getUserAgents(Long userId, String keyword, String searchType);

    /**
 * Agen AIIDAmbilPerangkat
     *
 * @param agentId Agen AIID
 * @return Perangkat
     */
    Integer getDeviceCountByAgentId(String agentId);

    /**
 * PerangkatMACAlamatCariPerangkatDefaultAgen AI
     *
 * @param macAddress PerangkatMACAlamat
 * @return DefaultAgen AI, tidak ditemukannull
     */
    AgentEntity getDefaultAgentByMacAddress(String macAddress);

    /**
 * PenggunaIzinAgen AI
     *
 * @param agentId Agen AIID
 * @param userId PenggunaID
 * @return Izin
     */
    boolean checkAgentPermission(String agentId, Long userId);

    /**
 * PerbaruiAgen AI
     *
 * @param agentId Agen AIID
 * @param dto PerbaruiAgen AI
     */
    void updateAgentById(String agentId, AgentUpdateDTO dto);

    /**
 * PerbaruiPenggunaAgen AI
     *
 * @param agentId Agen AIID
 * @param dto PerbaruiAgen AI
 * @param userId PenggunaID
     */
    void updateAgentById(String agentId, AgentUpdateDTO dto, Long userId);

    /**
 * PerangkatMACAlamatPerbaruiPenggunaAgen AI
     *
 * @param macAddress PerangkatMACAlamat
 * @param dto Agen AI
 * @param userId PenggunaID
     */
    void updateAgentMemoryByDeviceMacAddress(String macAddress, AgentMemoryDTO dto, Long userId);

    /**
 * HapusPenggunaAgen AI
     *
 * @param agentId Agen AIID
 * @param userId PenggunaID
     */
    void deleteAgentById(String agentId, Long userId);

    /**
 * PerbaruiAgen AI
     *
 * @param agentId Agen AIID
 * @param dto PerbaruiAgen AI
 * @param createSnapshot BuatKonfigurasi
     */
    void updateAgentById(String agentId, AgentUpdateDTO dto, boolean createSnapshot);

    /**
 * BuatAgen AI
     *
 * @param dto BuatAgen AI
 * @return BuatAgen AIID
     */
    String createAgent(AgentCreateDTO dto);


}
