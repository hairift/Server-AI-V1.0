package xiaozhi.modules.agent.dto;

import java.util.Date;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

/**
 * Agen AIDTO
 */
@Data
@Schema(description = "Agen AI")
public class AgentChatHistoryDTO {
 @Schema(description = "BuatWaktu(Waktu, )")
    private Long createdAtTimestamp;

 @Schema(description = "BuatWaktu(, Klien)")
    @Deprecated
    private Date createdAt;

 @Schema(description = "PesanTipe: 1-Pengguna, 2-Agen AI")
    private Byte chatType;

 @Schema(description = "")
    private String content;

 @Schema(description = "AudioID")
    private String audioId;

 @Schema(description = "MACAlamat")
    private String macAddress;
}
