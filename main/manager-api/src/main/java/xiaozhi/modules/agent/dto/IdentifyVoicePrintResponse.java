package xiaozhi.modules.agent.dto;

import com.fasterxml.jackson.annotation.JsonProperty;

import lombok.Data;

/**
 * Sidik Suara (Voiceprint)
 */
@Data
public class IdentifyVoicePrintResponse {
    /**
 * id
     */
    @JsonProperty("speaker_id")
    private String speakerId;
    /**
 * 
     */
    private Double score;
}
