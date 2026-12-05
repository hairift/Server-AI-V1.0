package mrgreat.modules.agent.service;

import mrgreat.common.service.BaseService;
import mrgreat.modules.agent.entity.AgentContextProviderEntity;

public interface AgentContextProviderService extends BaseService<AgentContextProviderEntity> {
    /**
 * Agen AIIDAmbilKonfigurasi
 * @param agentId Agen AIID
 * @return Konfigurasi
     */
    AgentContextProviderEntity getByAgentId(String agentId);

    /**
 * SimpanPerbaruiKonfigurasi
 * @param entity 
     */
    void saveOrUpdateByAgentId(AgentContextProviderEntity entity);

    /**
 * Agen AIIDHapusKonfigurasi
 * @param agentId Agen AIID
     */
    void deleteByAgentId(String agentId);
}
