package xiaozhi.modules.agent.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

/**
 * Agen AI
 *
 * @author Goody
 * @version 1.0, 2025/4/30
 * @since 1.0.0
 */
@Data
@Builder
@AllArgsConstructor
@NoArgsConstructor
@TableName(value = "ai_agent_chat_history")
public class AgentChatHistoryEntity {
    /**
 * ID
     */
    @TableId(type = IdType.AUTO)
    private Long id;

    /**
 * MACAlamat
     */
    @TableField(value = "mac_address")
    private String macAddress;

    /**
 * Agen AIid
     */
    @TableField(value = "agent_id")
    private String agentId;

    /**
 * ID
     */
    @TableField(value = "session_id")
    private String sessionId;

    /**
 * PesanTipe: 1-Pengguna, 2-Agen AI
     */
    @TableField(value = "chat_type")
    private Byte chatType;

    /**
 * 
     */
    @TableField(value = "content")
    private String content;

    /**
 * Audiobase64Data
     */
    @TableField(value = "audio_id")
    private String audioId;

    /**
 * BuatWaktu
     */
    @TableField(value = "created_at")
    private Date createdAt;

    /**
 * PerbaruiWaktu
     */
    @TableField(value = "updated_at")
    private Date updatedAt;
}
