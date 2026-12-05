package mrgreat.modules.agent.vo;

import lombok.Data;

import java.util.Date;

/**
 * Agen AIDaftarVO
 */
@Data
public class AgentVoicePrintVO {

    /**
 * id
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
    /**
 * BuatWaktu
     */
    private Date createDate;
}
