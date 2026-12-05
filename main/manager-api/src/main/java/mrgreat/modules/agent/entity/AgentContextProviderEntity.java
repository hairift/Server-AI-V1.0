package mrgreat.modules.agent.entity;

import java.util.Date;
import java.util.List;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import mrgreat.modules.agent.dto.ContextProviderDTO;
import mrgreat.modules.agent.typehandler.ContextProviderListTypeHandler;

@Data
@TableName(value = "ai_agent_context_provider", autoResultMap = true)
@Schema(description = "Agen AIKonfigurasi")
public class AgentContextProviderEntity {

    @TableId(type = IdType.ASSIGN_UUID)
 @Schema(description = "")
    private String id;

 @Schema(description = "Agen AIID")
    private String agentId;

 @Schema(description = "Konfigurasi")
    @TableField(typeHandler = ContextProviderListTypeHandler.class)
    private List<ContextProviderDTO> contextProviders;

 @Schema(description = "Buat")
    private Long creator;

 @Schema(description = "BuatWaktu")
    private Date createdAt;

 @Schema(description = "Perbarui")
    private Long updater;

 @Schema(description = "PerbaruiWaktu")
    private Date updatedAt;
}
