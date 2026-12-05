package xiaozhi.modules.agent.vo;

import java.util.Date;
import java.util.List;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import xiaozhi.modules.agent.dto.AgentSnapshotDataDTO;

@Data
@Schema(description = "Agen AIKonfigurasi")
public class AgentSnapshotVO {
    private String id;
    private String agentId;
 @Schema(description = "PenggunaID, Agen AI")
    private Long userId;
    private Integer versionNo;
    private List<String> changedFields;
    private List<String> fieldOrder;
    private String source;
 @Schema(description = "ID, Hasil")
    private String restoreFromSnapshotId;
 @Schema(description = ", Hasil")
    private Integer restoreFromVersionNo;
 @Schema(description = "Buat, ")
    private Long creator;
    private Date createdAt;
    private AgentSnapshotDataDTO snapshotData;
    private AgentSnapshotDataDTO afterSnapshotData;
 @Schema(description = "Konfigurasi, Detail")
    private AgentSnapshotDataDTO currentSnapshotData;
 @Schema(description = "KonfigurasiStatus, Detail")
    private String currentStateToken;
}
