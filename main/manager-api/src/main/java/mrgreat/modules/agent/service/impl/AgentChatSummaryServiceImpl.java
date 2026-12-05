package mrgreat.modules.agent.service.impl;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import org.apache.commons.lang3.StringUtils;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;

import lombok.RequiredArgsConstructor;
import mrgreat.common.constant.Constant;
import mrgreat.modules.agent.dto.AgentChatHistoryDTO;
import mrgreat.modules.agent.dto.AgentChatSummaryDTO;
import mrgreat.modules.agent.dto.AgentMemoryDTO;
import mrgreat.modules.agent.dto.AgentUpdateDTO;
import mrgreat.modules.agent.entity.AgentChatHistoryEntity;
import mrgreat.modules.agent.service.AgentChatHistoryService;
import mrgreat.modules.agent.service.AgentChatSummaryService;
import mrgreat.modules.agent.service.AgentChatTitleService;
import mrgreat.modules.agent.service.AgentService;
import mrgreat.modules.agent.vo.AgentInfoVO;
import mrgreat.modules.device.entity.DeviceEntity;
import mrgreat.modules.device.service.DeviceService;
import mrgreat.modules.llm.service.LLMService;
import mrgreat.modules.model.entity.ModelConfigEntity;
import mrgreat.modules.model.service.ModelConfigService;

/**
 * Agen AI
 * Pythonmem_local_short.py
 */
@Service
@RequiredArgsConstructor
public class AgentChatSummaryServiceImpl implements AgentChatSummaryService {

    private static final Logger log = LoggerFactory.getLogger(AgentChatSummaryServiceImpl.class);

    private final AgentChatHistoryService agentChatHistoryService;
    private final AgentService agentService;
    private final AgentChatTitleService agentChatTitleService;
    private final DeviceService deviceService;
    private final LLMService llmService;
    private final ModelConfigService modelConfigService;

 // 
 private static final int MAX_SUMMARY_LENGTH = 1800; // 
    private static final Pattern JSON_PATTERN = Pattern.compile("\\{.*?\\}", Pattern.DOTALL);
 private static final Pattern DEVICE_CONTROL_PATTERN = Pattern.compile("Perangkat|Perangkat|Perangkat|PerangkatStatus",
            Pattern.CASE_INSENSITIVE);
 private static final Pattern WEATHER_PATTERN = Pattern.compile("||||", Pattern.CASE_INSENSITIVE);
 private static final Pattern DATE_PATTERN = Pattern.compile("|Waktu|||", Pattern.CASE_INSENSITIVE);

    private AgentChatSummaryDTO generateChatSummary(String sessionId) {
        try {
 System.out.println(" " + sessionId + " ");

 // 1. sessionIdAmbil
            List<AgentChatHistoryDTO> chatHistory = getChatHistoryBySessionId(sessionId);
            if (chatHistory == null || chatHistory.isEmpty()) {
 return new AgentChatSummaryDTO(sessionId, "");
            }

 // 2. AmbilAgen AI
            String agentId = getAgentIdFromSession(sessionId, chatHistory);
            if (StringUtils.isBlank(agentId)) {
 return new AgentChatSummaryDTO(sessionId, "AmbilAgen AI");
            }

 // 3. 
            List<String> meaningfulMessages = extractMeaningfulMessages(chatHistory);
            if (meaningfulMessages.isEmpty()) {
 return new AgentChatSummaryDTO(sessionId, "");
            }

 // 4. (generateSummaryFromMessages)
            String summary = generateSummaryFromMessages(meaningfulMessages, agentId);

 log.info("Berhasil {} , : {} ", sessionId, summary.length());
            return new AgentChatSummaryDTO(sessionId, agentId, summary);

        } catch (Exception e) {
 log.error(" {} Kesalahan: {}", sessionId, e.getMessage());
 return new AgentChatSummaryDTO(sessionId, "Kesalahan: " + e.getMessage());
        }
    }

    @Override
    public boolean generateAndSaveChatSummary(String sessionId) {
        try {
            DeviceEntity device = getDeviceBySessionId(sessionId);
            if (device == null) {
 log.info(" {} Perangkat", sessionId);
                return false;
            }

            String agentId = device.getAgentId();
            String memModelId = agentService.getAgentById(agentId).getMemModelId();

            if (memModelId == null || memModelId.equals(Constant.MEMORY_MEM_REPORT_ONLY)) {
 log.info(" {} , ", sessionId);
                return true;
            }

            boolean shouldSummarizeMemory = !memModelId.equals(Constant.MEMORY_NO_MEM)
                    && !memModelId.equals(Constant.MEMORY_MEM0AI)
                    && !memModelId.equals(Constant.MEMORY_POWERMEM);

            if (shouldSummarizeMemory) {
                AgentChatSummaryDTO summaryDTO = generateChatSummary(sessionId);
                if (summaryDTO.isSuccess()) {
                    agentService.updateAgentById(agentId, new AgentUpdateDTO() {
                        {
                            setSummaryMemory(summaryDTO.getSummary());
                        }
                    }, false);
 log.info("BerhasilSimpan {} Agen AI {}", sessionId, agentId);
                } else {
 log.info("Gagal: {}", summaryDTO.getErrorMessage());
                }
            } else {
 log.info(" {} {} , ", sessionId, memModelId);
            }

            return true;

        } catch (Exception e) {
 log.error("Simpan {} Kesalahan: {}", sessionId, e.getMessage());
            return false;
        }
    }

    @Override
    public boolean generateAndSaveChatTitle(String sessionId) {
        try {
 // AmbilagentId
            String agentId = findAgentIdBySessionId(sessionId);
            if (StringUtils.isBlank(agentId)) {
 log.warn(" {} AmbilAgen AI, ", sessionId);
                return false;
            }

            List<AgentChatHistoryDTO> chatHistory = getChatHistoryBySessionId(sessionId);
            if (chatHistory == null || chatHistory.isEmpty()) {
                return false;
            }

            List<String> meaningfulMessages = extractMeaningfulMessages(chatHistory);
            if (meaningfulMessages.isEmpty()) {
                return false;
            }

            StringBuilder conversation = new StringBuilder();
            for (int i = 0; i < meaningfulMessages.size(); i++) {
 conversation.append("Pesan").append(i + 1).append(": ").append(meaningfulMessages.get(i)).append("\n");
            }

            String slmModelId = getSlmModelId(agentId);
            String title = llmService.generateTitle(conversation.toString(), slmModelId);

            if (StringUtils.isNotBlank(title)) {
                agentChatTitleService.saveOrUpdateTitle(sessionId, title);
 log.info("BerhasilSimpan {} : {}", sessionId, title);
                return true;
            }
            return false;
        } catch (Exception e) {
 log.error(" {} Kesalahan: {}", sessionId, e.getMessage());
            return false;
        }
    }

    private String getSlmModelId(String agentId) {
        try {
            if (StringUtils.isBlank(agentId)) {
                return null;
            }

            AgentInfoVO agentInfo = agentService.getAgentById(agentId);
            if (agentInfo == null) {
                return null;
            }

            String slmModelId = agentInfo.getSlmModelId();
            if (StringUtils.isNotBlank(slmModelId)) {
 log.info(" {} SLM: {}", agentId, slmModelId);
                return slmModelId;
            }

            ModelConfigEntity defaultLlmConfig = getDefaultLLMConfig();
            if (defaultLlmConfig != null) {
 log.info(" {} DefaultLLM: {}", agentId, defaultLlmConfig.getId());
                return defaultLlmConfig.getId();
            }

            String llmModelId = agentInfo.getLlmModelId();
 log.info(" {} LLM(): {}", agentId, llmModelId);
            return llmModelId;
        } catch (Exception e) {
 log.error("AmbilAgen AIslmIDGagal, agentId: {}, Kesalahan: {}", agentId, e.getMessage());
            return null;
        }
    }

    private ModelConfigEntity getDefaultLLMConfig() {
        try {
            List<ModelConfigEntity> llmConfigs = modelConfigService.getEnabledModelsByType("LLM");
            if (llmConfigs == null || llmConfigs.isEmpty()) {
                return null;
            }

            for (ModelConfigEntity config : llmConfigs) {
                if (config.getIsDefault() != null && config.getIsDefault() == 1) {
                    return config;
                }
            }

            return llmConfigs.get(0);
        } catch (Exception e) {
 log.error("AmbilDefaultLLMKonfigurasiGagal: {}", e.getMessage());
            return null;
        }
    }

    /**
 * IDAmbil
     */
    private List<AgentChatHistoryDTO> getChatHistoryBySessionId(String sessionId) {
        try {
 // sessionIdAmbil
 // agentId, agentId
            String agentId = findAgentIdBySessionId(sessionId);
            if (StringUtils.isBlank(agentId)) {
                return null;
            }
            return agentChatHistoryService.getChatHistoryBySessionId(agentId, sessionId);
        } catch (Exception e) {
 log.error("Ambil {} Gagal: {}", sessionId, e.getMessage());
            return null;
        }
    }

    /**
 * IDAgen AIID
     */
    private String findAgentIdBySessionId(String sessionId) {
        try {
 // CariAmbilagentId
            QueryWrapper<AgentChatHistoryEntity> wrapper = new QueryWrapper<>();
            wrapper.select("agent_id")
                    .eq("session_id", sessionId)
                    .last("LIMIT 1");

            AgentChatHistoryEntity entity = agentChatHistoryService.getOne(wrapper);
            return entity != null ? entity.getAgentId() : null;
        } catch (Exception e) {
 log.error("ID {} Agen AIIDGagal: {}", sessionId, e.getMessage());
            return null;
        }
    }

    /**
 * AmbilAgen AIID
     */
    private String getAgentIdFromSession(String sessionId, List<AgentChatHistoryDTO> chatHistory) {
 // DataCariAgen AIID
        return findAgentIdBySessionId(sessionId);
    }

    /**
 * (PenggunaPesan, AI)
     */
    private List<String> extractMeaningfulMessages(List<AgentChatHistoryDTO> chatHistory) {
        List<String> meaningfulMessages = new ArrayList<>();

        for (AgentChatHistoryDTO message : chatHistory) {
 // ProsesPenggunaPesan(chatType = 1)
            if (message.getChatType() != null && message.getChatType() == 1) {
                String content = extractContentFromMessage(message);
                if (isMeaningfulMessage(content)) {
                    meaningfulMessages.add(content);
                }
            }
        }

        return meaningfulMessages;
    }

    /**
 * Pesan(ProsesJSONFormat)
     */
    private String extractContentFromMessage(AgentChatHistoryDTO message) {
        String content = message.getContent();
        if (StringUtils.isBlank(content)) {
            return "";
        }

 // ProsesJSONFormat(ChatHistoryDialog.vue)
        Matcher matcher = JSON_PATTERN.matcher(content);
        if (matcher.find()) {
            String jsonContent = matcher.group();
 // Proses: JSONTeks
            return extractTextFromJson(jsonContent);
        }

        return content;
    }

    /**
 * JSONTeks
     */
    private String extractTextFromJson(String jsonContent) {
 // Proses: "content"
        Pattern contentPattern = Pattern.compile("\"content\"\s*:\s*\"([^\"]*)\"");
        Matcher matcher = contentPattern.matcher(jsonContent);
        if (matcher.find()) {
            return matcher.group(1);
        }
        return jsonContent;
    }

    /**
 * Pesan
     */
    private boolean isMeaningfulMessage(String content) {
        if (StringUtils.isBlank(content)) {
            return false;
        }

 // Perangkat
        if (DEVICE_CONTROL_PATTERN.matcher(content).find()) {
            return false;
        }

 // 
        if (WEATHER_PATTERN.matcher(content).find() || DATE_PATTERN.matcher(content).find()) {
            return false;
        }

 // Pesan
        return content.length() >= 5;
    }

    /**
 * Pesan
     */
    private String generateSummaryFromMessages(List<String> messages, String agentId) {
        if (messages.isEmpty()) {
 return ", . ";
        }

 // 
        StringBuilder conversation = new StringBuilder();
        for (int i = 0; i < messages.size(); i++) {
 conversation.append("Pesan").append(i + 1).append(": ").append(messages.get(i)).append("\n");
        }

        try {
 // AmbilAgen AI
            String historyMemory = getCurrentAgentMemory(agentId);

 // LLM, agentIdAmbilKonfigurasi Model
            String summary = callJavaLLMForSummaryWithHistory(conversation.toString(), historyMemory, agentId);

 // : 
            if (summary.length() > MAX_SUMMARY_LENGTH) {
                summary = summary.substring(0, MAX_SUMMARY_LENGTH) + "...";
            }

            return summary;
        } catch (Exception e) {
 log.error("JavaLLMGagal: {}", e.getMessage());
 throw new RuntimeException("LLM, ");
        }
    }

    /**
 * AmbilAgen AI
     */
    private String getCurrentAgentMemory(String agentId) {
        try {
            if (StringUtils.isBlank(agentId)) {
                return null;
            }

 // AmbilAgen AI
            AgentInfoVO agentInfo = agentService.getAgentById(agentId);
            if (agentInfo == null) {
                return null;
            }

 // Agen AI
            return agentInfo.getSummaryMemory();
        } catch (Exception e) {
 log.error("AmbilAgen AIGagal, agentId: {}, Kesalahan: {}", agentId, e.getMessage());
            return null;
        }
    }

    /**
 * JavaLLM()
     */
    private String callJavaLLMForSummaryWithHistory(String conversation, String historyMemory, String agentId) {
        try {
            String modelId = getSlmModelId(agentId);

            if (StringUtils.isBlank(modelId)) {
 log.info("SLM, DefaultLLM");
                return llmService.generateSummaryWithHistory(conversation, historyMemory, null, null);
            }

            String summary = llmService.generateSummaryWithHistory(conversation, historyMemory, null, modelId);

 if (StringUtils.isNotBlank(summary) && !summary.equals("") && !summary.equals("Gagal")) {
                return summary;
            }

 throw new RuntimeException("JavaLLMPengecualian: " + summary);

        } catch (Exception e) {
 log.error("JavaLLMPengecualian, agentId: {}, Kesalahan: {}", agentId, e.getMessage());
            throw e;
        }
    }

    /**
 * JavaLLM
     */
    private String callJavaLLMForSummary(String conversation, String agentId) {
        try {
            String modelId = getSlmModelId(agentId);

            if (StringUtils.isBlank(modelId)) {
 log.info("SLM, DefaultLLM");
                return llmService.generateSummary(conversation);
            }

            String summary = llmService.generateSummaryWithModel(conversation, modelId);

 if (StringUtils.isNotBlank(summary) && !summary.equals("") && !summary.equals("Gagal")) {
                return summary;
            }

 throw new RuntimeException("JavaLLMPengecualian: " + summary);

        } catch (Exception e) {
 log.error("JavaLLMPengecualian, agentId: {}, Kesalahan: {}", agentId, e.getMessage());
            throw e;
        }
    }

    /**
 * AmbilLLMID
     */
    private String getMemorySummaryModelId(String agentId) {
        try {
            if (StringUtils.isBlank(agentId)) {
                return null;
            }

 // AmbilAgen AI
            AgentInfoVO agentInfo = agentService.getAgentById(agentId);
            if (agentInfo == null) {
                return null;
            }

 // AmbilAgen AIID
            String memModelId = agentInfo.getMemModelId();
            if (StringUtils.isBlank(memModelId)) {
                return null;
            }

 // AmbilKonfigurasi Model
            ModelConfigEntity memModelConfig = modelConfigService.getModelByIdFromCache(memModelId);
            if (memModelConfig == null || memModelConfig.getConfigJson() == null) {
                return null;
            }

 // Konfigurasi ModelLLMID
            Map<String, Object> configMap = memModelConfig.getConfigJson();
            String llmModelId = (String) configMap.get("llm");

            if (StringUtils.isBlank(llmModelId)) {
 // KonfigurasiLLM, Agen AIDefaultLLM
                return agentInfo.getLlmModelId();
            }

            return llmModelId;
        } catch (Exception e) {
 log.error("AmbilLLMIDGagal, agentId: {}, Kesalahan: {}", agentId, e.getMessage());
            return null;
        }
    }

    /**
 * IDAmbilPerangkat
     */
    private DeviceEntity getDeviceBySessionId(String sessionId) {
        try {
 // CariAmbilmacAddress
            QueryWrapper<AgentChatHistoryEntity> wrapper = new QueryWrapper<>();
            wrapper.select("mac_address")
                    .eq("session_id", sessionId)
                    .last("LIMIT 1");

            AgentChatHistoryEntity entity = agentChatHistoryService.getOne(wrapper);
            if (entity != null && StringUtils.isNotBlank(entity.getMacAddress())) {
                return deviceService.getDeviceByMacAddress(entity.getMacAddress());
            }
            return null;
        } catch (Exception e) {
 log.error("ID {} PerangkatGagal: {}", sessionId, e.getMessage());
            return null;
        }
    }
}
