package mrgreat.modules.agent.dto;

import java.io.Serializable;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

/**
 * Agen AIPerbaruiDTO
 */
@Data
@Schema(description = "Agen AIPerbarui")
public class AgentMemoryDTO implements Serializable {
    private static final long serialVersionUID = 1L;

 @Schema(description = "", example = ", , \n" +
 ", user, ", requiredMode = Schema.RequiredMode.NOT_REQUIRED)
    private String summaryMemory;
}
