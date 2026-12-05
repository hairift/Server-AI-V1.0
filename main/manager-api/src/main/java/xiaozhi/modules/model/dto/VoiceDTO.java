package xiaozhi.modules.model.dto;

import java.io.Serializable;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
@Schema(description = "Suara")
public class VoiceDTO implements Serializable {
    private static final long serialVersionUID = 1L;

 @Schema(description = "SuaraID")
    private String id;

 @Schema(description = "SuaraNama")
    private String name;

 @Schema(description = "AudioAlamat")
    private String voiceDemo;
    
 @Schema(description = "BahasaTipe")
    private String languages;
    
 @Schema(description = "Suara")
    private Boolean isClone;

 // Parameter, 
    public VoiceDTO(String id, String name) {
        this.id = id;
        this.name = name;
        this.voiceDemo = null;
        this.languages = null;
 this.isClone = false; // DefaultSuara
    }
    
 // Parameter, Suara
    public VoiceDTO(String id, String name, String voiceDemo) {
        this.id = id;
        this.name = name;
        this.voiceDemo = voiceDemo;
        this.languages = null;
        this.isClone = false;
    }

}