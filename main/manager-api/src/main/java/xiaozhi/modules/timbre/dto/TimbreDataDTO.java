package xiaozhi.modules.timbre.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

/**
 * SuaraDataDTO
 * 
 * @author zjy
 * @since 2025-3-21
 */
@Data
@Schema(description = "Suara")
public class TimbreDataDTO {

 @Schema(description = "Bahasa")
    @NotBlank(message = "{timbre.languages.require}")
    private String languages;

 @Schema(description = "SuaraNama")
    @NotBlank(message = "{timbre.name.require}")
    private String name;

 @Schema(description = "Catatan")
    private String remark;

 @Schema(description = "AudioPath")
    private String referenceAudio;

 @Schema(description = "Teks")
    private String referenceText;

 @Schema(description = "")
    @Min(value = 0, message = "{sort.number}")
    private Long sort;

 @Schema(description = " TTS ")
    @NotBlank(message = "{timbre.ttsModelId.require}")
    private String ttsModelId;

 @Schema(description = "Suara")
    @NotBlank(message = "{timbre.ttsVoice.require}")
    private String ttsVoice;

 @Schema(description = "AudioAlamat")
    private String voiceDemo;
}
