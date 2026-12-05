package mrgreat.modules.agent.service;

/**
 * Agen AI
 */
public interface AgentChatSummaryService {

    /**
 * IDSimpanAgen AI
     * 
 * @param sessionId ID
 * @return SimpanHasil
     */
    boolean generateAndSaveChatSummary(String sessionId);

    /**
 * IDSimpan
     *
 * @param sessionId ID
 * @return Berhasil
     */
    boolean generateAndSaveChatTitle(String sessionId);
}