package xiaozhi.modules.agent.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

@Data
@Schema(description = "Agen AIPermintaan")
public class AgentSnapshotRestoreDTO {
    @NotBlank
 @Schema(description = "KonfigurasiStatus")
    private String currentStateToken;
}
