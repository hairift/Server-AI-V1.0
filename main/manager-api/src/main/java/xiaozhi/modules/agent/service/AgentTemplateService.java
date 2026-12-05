package xiaozhi.modules.agent.service;

import com.baomidou.mybatisplus.extension.repository.IRepository;

import xiaozhi.modules.agent.entity.AgentTemplateEntity;

/**
 * @author chenerlei
 * @description [ai_agent_template(Agen AIKonfigurasiTemplate)]DataService
 * @createDate 2025-03-22 11:48:18
 */
public interface AgentTemplateService extends IRepository<AgentTemplateEntity> {

    /**
 * AmbilDefaultTemplate
     * 
 * @return DefaultTemplate
     */
    AgentTemplateEntity getDefaultTemplate();

    /**
 * PerbaruiDefaultTemplateID
     * 
 * @param modelType Tipe
 * @param modelId ID
     */
    void updateDefaultTemplateModelId(String modelType, String modelId);

    /**
 * HapusTemplateTemplate
     * 
 * @param deletedSort HapusTemplate
     */
    void reorderTemplatesAfterDelete(Integer deletedSort);

    /**
 * Ambil()
     * 
 * @return 
     */
    Integer getNextAvailableSort();
}
