package xiaozhi.modules.agent.dto;

import java.time.LocalDateTime;

import lombok.Data;

/**
 * Agen AIDaftarDTO
 */
@Data
public class AgentChatSessionDTO {
    /**
 * ID
     */
    private String sessionId;

    /**
 * Waktu(Waktu, )
     */
    private Long createdAtTimestamp;

    /**
 * Waktu(Waktu, )
     *
 * @deprecated Klien, {@link #createdAtTimestamp}. 
 * web / App Hapus. 
     */
    @Deprecated
    private LocalDateTime createdAt;

    /**
 * 
     */
    private Integer chatCount;

    /**
 * 
     */
    private String title;
}
