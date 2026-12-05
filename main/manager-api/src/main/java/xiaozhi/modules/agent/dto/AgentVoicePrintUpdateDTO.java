package xiaozhi.modules.agent.dto;

import lombok.Data;

/**
 * UbahAgen AIdto
 *
 * @author zjy
 */
@Data
public class AgentVoicePrintUpdateDTO {
    /**
 * Agen AIid
     */
    private String id;
    /**
 * AudioBerkasid
     */
    private String audioId;
    /**
 * 
     */
    private String sourceName;
    /**
 * Deskripsi
     */
    private String introduce;
}
