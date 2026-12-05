package mrgreat.modules.timbre.vo;

import java.io.Serializable;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

/**
 * SuaraDetailVO
 * 
 * @author zjy
 * @since 2025-3-21
 */
@Data
public class TimbreDetailsVO implements Serializable {
 @Schema(description = "Suaraid")
    private String id;

 @Schema(description = "Bahasa")
    private String languages;

 @Schema(description = "SuaraNama")
    private String name;

 @Schema(description = "Catatan")
    private String remark;

 @Schema(description = "AudioPath")
    private String referenceAudio;

 @Schema(description = "Teks")
    private String referenceText;

 @Schema(description = "")
    private Long sort;

 @Schema(description = " TTS ")
    private String ttsModelId;

 @Schema(description = "Suara")
    private String ttsVoice;

 @Schema(description = "AudioAlamat")
    private String voiceDemo;

}
