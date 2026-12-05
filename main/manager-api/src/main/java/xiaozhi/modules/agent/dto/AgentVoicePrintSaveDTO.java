package xiaozhi.modules.agent.dto;

import lombok.Data;

/**
 * SimpanAgen AIdto
 *
 * @author zjy
 */
@Data
public class AgentVoicePrintSaveDTO {
    /**
 * Agen AIid
     */
    private String agentId;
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
