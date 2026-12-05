package mrgreat.modules.agent.service;

import java.util.List;

import com.baomidou.mybatisplus.extension.repository.IRepository;

import mrgreat.modules.agent.entity.AgentPluginMapping;

/**
 * @description [ai_agent_plugin_mapping(Agent)]DataService
 * @createDate 2025-05-25 22:33:17
 */
public interface AgentPluginMappingService extends IRepository<AgentPluginMapping> {

    /**
 * Agen AIidAmbilParameter
     *
     * @param agentId
     * @return
     */
    List<AgentPluginMapping> agentPluginParamsByAgentId(String agentId);

    /**
 * Agen AIidHapusParameter
     *
     * @param agentId
     */
    void deleteByAgentId(String agentId);

    /**
 * IDHapusAgen AI
     *
 * @param pluginId ID
     */
    void deleteByPluginId(String pluginId);
}
