package xiaozhi.modules.agent.service;

import java.util.List;
import java.util.Map;

import com.baomidou.mybatisplus.extension.repository.IRepository;

import xiaozhi.common.page.PageData;
import xiaozhi.modules.agent.dto.AgentChatHistoryDTO;
import xiaozhi.modules.agent.dto.AgentChatSessionDTO;
import xiaozhi.modules.agent.entity.AgentChatHistoryEntity;
import xiaozhi.modules.agent.vo.AgentChatHistoryUserVO;

/**
 * Agen AIProsesservice
 *
 * @author Goody
 * @version 1.0, 2025/4/30
 * @since 1.0.0
 */
public interface AgentChatHistoryService extends IRepository<AgentChatHistoryEntity> {

    /**
 * Agen AIIDAmbilDaftar
     *
 * @param params CariParameter, agentId, page, limit
 * @return Daftar
     */
    PageData<AgentChatSessionDTO> getSessionListByAgentId(Map<String, Object> params);

    /**
 * IDAmbilDaftar
     *
 * @param agentId Agen AIID
 * @param sessionId ID
 * @return Daftar
     */
    List<AgentChatHistoryDTO> getChatHistoryBySessionId(String agentId, String sessionId);

    /**
 * IDAmbilAgen AIID
     *
 * @param sessionId ID
 * @return Agen AIID
     */
    String getAgentIdBySessionId(String sessionId);

    /**
 * Agen AIIDHapus
     *
 * @param agentId Agen AIID
 * @param deleteAudio HapusAudio
 * @param deleteText HapusTeks
     */
    void deleteByAgentId(String agentId, Boolean deleteAudio, Boolean deleteText);

    /**
 * Agen AIIDAmbil50PenggunaData(AudioData)
     *
 * @param agentId Agen AIid
 * @return Daftar(Pengguna)
     */
    List<AgentChatHistoryUserVO> getRecentlyFiftyByAgentId(String agentId);

    /**
 * AudioDataIDAmbil
     *
 * @param audioId Audioid
 * @return 
     */
    String getContentByAudioId(String audioId);

    /**
 * AudioIDAmbilAgen AIID
     *
 * @param audioId AudioID
 * @return Agen AIID
     */
    String getAgentIdByAudioId(String audioId);


    /**
 * CariAudioidAgen AI
     *
 * @param audioId Audioid
 * @param agentId Audioid
 * @return T: F: 
     */
    boolean isAudioOwnedByAgent(String audioId,String agentId);
}
