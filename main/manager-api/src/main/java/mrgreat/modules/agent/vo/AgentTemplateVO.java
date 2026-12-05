package mrgreat.modules.agent.vo;

import lombok.Data;
import lombok.EqualsAndHashCode;
import mrgreat.modules.agent.entity.AgentTemplateEntity;

@Data
@EqualsAndHashCode(callSuper = true)
public class AgentTemplateVO extends AgentTemplateEntity {
 // PeranSuara
    private String ttsModelName;

 // Peran
    private String llmModelName;
}
