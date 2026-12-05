package mrgreat.modules.agent.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

@Data
@TableName("ai_agent_snapshot")
@Schema(description = "Agen AIKonfigurasi")
public class AgentSnapshotEntity {

    @TableId(type = IdType.ASSIGN_UUID)
 @Schema(description = "ID")
    private String id;

 @Schema(description = "Agen AIID")
    private String agentId;

 @Schema(description = "PenggunaID")
    private Long userId;

 @Schema(description = "")
    private Integer versionNo;

 @Schema(description = "DataJSON")
    private String snapshotData;

 @Schema(description = "JSON")
    private String changedFields;

 @Schema(description = "")
    private String source;

 @Schema(description = "ID")
    private String restoreFromSnapshotId;

 @Schema(description = "")
    private Integer restoreFromVersionNo;

 @Schema(description = "Buat")
    private Long creator;

 @Schema(description = "BuatWaktu")
    private Date createdAt;

 @Schema(description = "Data")
    private Integer redactionVersion;
}
