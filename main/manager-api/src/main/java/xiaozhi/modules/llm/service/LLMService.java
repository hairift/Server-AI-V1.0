package xiaozhi.modules.llm.service;

/**
 * LLM
 * LLM
 */
public interface LLMService {

    /**
 * 
     * 
 * @param conversation 
 * @param promptTemplate Template
 * @return Hasil
     */
    String generateSummary(String conversation, String promptTemplate);

    /**
 * (Default)
     * 
 * @param conversation 
 * @return Hasil
     */
    String generateSummary(String conversation);

    /**
 * (ID)
     * 
 * @param conversation 
 * @param modelId ID
 * @return Hasil
     */
    String generateSummaryWithModel(String conversation, String modelId);

    /**
 * (IDTemplate)
     * 
 * @param conversation 
 * @param promptTemplate Template
 * @param modelId ID
 * @return Hasil
     */
    String generateSummary(String conversation, String promptTemplate, String modelId);

    /**
 * ()
     * 
 * @param conversation 
 * @param historyMemory 
 * @param promptTemplate Template
 * @param modelId ID
 * @return Hasil
     */
    String generateSummaryWithHistory(String conversation, String historyMemory, String promptTemplate, String modelId);

    /**
 * 
     * 
 * @return 
     */
    boolean isAvailable();

    /**
 * 
     * 
 * @param modelId ID
 * @return 
     */
    boolean isAvailable(String modelId);

    /**
 * 
     * 
 * @param conversation 
 * @param modelId ID
 * @return (15)
     */
    String generateTitle(String conversation, String modelId);
}