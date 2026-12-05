package mrgreat.modules.agent.vo;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

/**
 * Agen AIPenggunaDataVO
 */
@Data
public class AgentChatHistoryUserVO {
 @Schema(description = "")
    private String content;

 @Schema(description = "AudioID")
    private String audioId;
}
