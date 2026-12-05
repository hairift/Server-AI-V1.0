package mrgreat.modules.timbre.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

/**
 * SuaraParameterDTO
 * 
 * @author zjy
 * @since 2025-3-21
 */
@Data
@Schema(description = "SuaraParameter")
public class TimbrePageDTO {

 @Schema(description = " TTS ")
    @NotBlank(message = "{timbre.ttsModelId.require}")
    private String ttsModelId;

 @Schema(description = "SuaraNama")
    private String name;

 @Schema(description = "")
    private String page;

 @Schema(description = "")
    private String limit;
}
