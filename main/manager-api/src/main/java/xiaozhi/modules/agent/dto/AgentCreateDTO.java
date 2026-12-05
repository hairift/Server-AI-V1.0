package xiaozhi.modules.agent.dto;

import java.io.Serializable;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

/**
 * Agen AIBuatDTO
 * TambahAgen AI, id, agentCodesort, /Default
 */
@Data
@Schema(description = "Agen AIBuat")
public class AgentCreateDTO implements Serializable {
    private static final long serialVersionUID = 1L;

 @Schema(description = "Agen AINama", example = "")
 @NotBlank(message = "Agen AINamatidak boleh kosong")
    private String agentName;
}