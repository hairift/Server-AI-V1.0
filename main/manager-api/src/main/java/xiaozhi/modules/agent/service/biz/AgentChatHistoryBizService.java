package xiaozhi.modules.agent.service.biz;

import xiaozhi.modules.agent.dto.AgentChatHistoryReportDTO;

/**
 * Agen AI
 *
 * @author Goody
 * @version 1.0, 2025/4/30
 * @since 1.0.0
 */
public interface AgentChatHistoryBizService {

    /**
 * 
     *
 * @param agentChatHistoryReportDTO 
 * : PerangkatMACAlamat, BerkasTipe, 
 * @return UnggahHasil, trueBerhasil, falseGagal
     */
    Boolean report(AgentChatHistoryReportDTO agentChatHistoryReportDTO);
}
