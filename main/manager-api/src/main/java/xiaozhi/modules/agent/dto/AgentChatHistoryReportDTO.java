package xiaozhi.modules.agent.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import lombok.Data;

/**
 * MrGreatPerangkatPermintaan
 *
 * @author Haotian
 * @version 1.0, 2025/5/8
 */
@Data
@Schema(description = "MrGreatPerangkatPermintaan")
public class AgentChatHistoryReportDTO {
 @Schema(description = "MACAlamat", example = "00:11:22:33:44:55")
    @NotBlank
    private String macAddress;
 @Schema(description = "ID", example = "79578c31-f1fb-426a-900e-1e934215f05a")
    @NotBlank
    private String sessionId;
 @Schema(description = "PesanTipe: 1-Pengguna, 2-Agen AI", example = "1")
    @NotNull
    private Byte chatType;
 @Schema(description = "", example = "")
    @NotBlank
    private String content;
 @Schema(description = "base64opusAudioData", example = "")
    private String audioBase64;
 @Schema(description = "Waktu, Waktu, DefaultWaktu", example = "1745657732")
    private Long reportTime;
}
