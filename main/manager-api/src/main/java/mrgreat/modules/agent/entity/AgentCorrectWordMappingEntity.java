package mrgreat.modules.agent.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

@Data
@TableName("ai_agent_correct_word_mapping")
@Schema(description = "Agen AIBerkas")
public class AgentCorrectWordMappingEntity {

    @TableId(type = IdType.ASSIGN_UUID)
 @Schema(description = "")
    private String id;

 @Schema(description = "Agen AIID")
    private String agentId;

 @Schema(description = "BerkasID")
    private String fileId;

 @Schema(description = "Buat")
    private Long creator;

 @Schema(description = "BuatWaktu")
    private Date createdAt;

 @Schema(description = "Perbarui")
    private Long updater;

 @Schema(description = "PerbaruiWaktu")
    private Date updatedAt;
}
