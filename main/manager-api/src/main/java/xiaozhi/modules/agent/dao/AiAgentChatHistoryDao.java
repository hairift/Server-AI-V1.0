package xiaozhi.modules.agent.dao;

import java.util.List;

import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;
import com.baomidou.mybatisplus.core.metadata.IPage;

import xiaozhi.modules.agent.dto.AgentChatSessionDTO;
import xiaozhi.modules.agent.entity.AgentChatHistoryEntity;

/**
 * {@link AgentChatHistoryEntity} Agen AIDao
 *
 * @author Goody
 * @version 1.0, 2025/4/30
 * @since 1.0.0
 */
@Mapper
public interface AiAgentChatHistoryDao extends BaseMapper<AgentChatHistoryEntity> {

    /**
 * CariAgen AIDaftar( session_id )
     */
    IPage<AgentChatSessionDTO> selectSessionPage(@Param("page") IPage<AgentChatSessionDTO> page,
            @Param("agentId") String agentId);

    /**
 * Agen AIIDHapus
     *
 * @param agentId Agen AIID
     */
    void deleteHistoryByAgentId(String agentId);

    /**
 * Agen AIIDHapusAudioID
     *
 * @param agentId Agen AIID
     */
    void deleteAudioIdByAgentId(String agentId);

    /**
 * Agen AIIDAmbilAudioIDDaftar
     *
 * @param agentId Agen AIID
 * @return AudioIDDaftar
     */
    List<String> getAudioIdsByAgentId(String agentId);

    /**
 * HapusAudio
     *
 * @param audioIds AudioIDDaftar
     */
    void deleteAudioByIds(@Param("audioIds") List<String> audioIds);
}
