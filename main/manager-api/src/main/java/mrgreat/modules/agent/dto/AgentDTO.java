package mrgreat.modules.agent.dto;

import java.util.Date;
import java.util.List;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import mrgreat.modules.agent.dto.AgentTagDTO;

/**
 * Agen AIData
 * Agen AIData
 */
@Data
@Schema(description = "Agen AI")
public class AgentDTO {
 @Schema(description = "Agen AI", example = "AGT_1234567890")
    private String id;

 @Schema(description = "Agen AINama", example = "")
    private String agentName;

 @Schema(description = "Sintesis Suara (TTS)Nama", example = "tts_model_01")
    private String ttsModelName;

 @Schema(description = "SuaraNama", example = "voice_01")
    private String ttsVoiceName;

 @Schema(description = "Model Bahasa (LLM)Nama", example = "llm_model_01")
    private String llmModelName;

 @Schema(description = "Nama", example = "vllm_model_01")
    private String vllmModelName;

 @Schema(description = "ID", example = "mem_model_01")
    private String memModelId;

 @Schema(description = "PeranParameter", example = ", Pengguna")
    private String systemPrompt;

 @Schema(description = "", example = ", , \n" +
 ", user, ", requiredMode = Schema.RequiredMode.NOT_REQUIRED)
    private String summaryMemory;

 @Schema(description = "KoneksiWaktu", example = "2024-03-20 10:00:00")
    private Date lastConnectedAt;

 @Schema(description = "Perangkat", example = "10")
    private Integer deviceCount;

 @Schema(description = "Daftar")
    private List<AgentTagDTO> tags;
}
