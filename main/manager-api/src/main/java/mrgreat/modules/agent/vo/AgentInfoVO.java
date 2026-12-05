package mrgreat.modules.agent.vo;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import lombok.EqualsAndHashCode;
import mrgreat.modules.agent.dto.ContextProviderDTO;
import mrgreat.modules.agent.entity.AgentEntity;
import mrgreat.modules.agent.entity.AgentPluginMapping;

import java.util.List;

/**
 * AgentVO
 * extendAgentAgentEntity, copy
 */
@EqualsAndHashCode(callSuper = true)
@Data
public class AgentInfoVO extends AgentEntity
{
 @Schema(description = "DaftarId")
    private List<AgentPluginMapping> functions;

 @Schema(description = "Konfigurasi")
    private List<ContextProviderDTO> contextProviders;

 @Schema(description = "BerkasIDDaftar")
    private List<String> correctWordFileIds;

 @Schema(description = "Konfigurasi")
    private Integer currentVersionNo;
}
