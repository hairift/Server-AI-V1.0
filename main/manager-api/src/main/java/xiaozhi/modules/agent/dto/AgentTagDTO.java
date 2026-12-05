package xiaozhi.modules.agent.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

import java.io.Serializable;
import java.util.List;

@Data
@Schema(description = "Agen AIDTO")
public class AgentTagDTO implements Serializable {

    private static final long serialVersionUID = 1L;

 @Schema(description = "ID")
    private String id;

 @Schema(description = "Nama")
    private String tagName;
}
